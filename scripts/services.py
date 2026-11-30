"""Install/start project-scoped portable services; no machine-wide PATH changes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app import settings  # Loads project .env without changing machine-wide settings.
URLS = {
    'neo4j': 'https://dist.neo4j.org/neo4j-community-5.26.0-windows.zip',
    'ollama': 'https://github.com/ollama/ollama/releases/download/v0.40.16/ollama-windows-amd64.zip',
}


def request(url, data=None, timeout=5):
    payload = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=payload, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.load(response)


def unpack(archive, destination):
    destination.mkdir(parents=True, exist_ok=True)
    base = destination.resolve()
    with zipfile.ZipFile(archive) as zipped:
        for item in zipped.infolist():
            if not (base / item.filename).resolve().is_relative_to(base):
                raise ValueError('Unsafe archive path')
        zipped.extractall(base)


def install(runtime, component):
    for name in components(component):
        if name == 'neo4j' and any((runtime / 'neo4j').glob('neo4j-community-*/bin/neo4j.bat')):
            print('Neo4j portable already installed; existing data preserved.')
            continue
        if name == 'ollama':
            if (runtime / 'ollama/portable_manifest.json').exists():
                print('Ollama portable already installed.')
            else:
                from install_ollama_light import install_light
                install_light(runtime / 'ollama')
            continue
        archive = runtime / (name + '.zip')
        if not archive.exists():
            print('Downloading', name, flush=True)
            with urllib.request.urlopen(URLS[name], timeout=120) as response, archive.with_suffix('.part').open('wb') as stream:
                shutil.copyfileobj(response, stream)
            archive.with_suffix('.part').replace(archive)
        print('Extracting', name, flush=True)
        unpack(archive, runtime / name)
        with archive.open('rb') as stream:
            digest = hashlib.file_digest(stream, 'sha256').hexdigest()
        (runtime / (name + '-download.json')).write_text(json.dumps({'url': URLS[name], 'sha256': digest}), encoding='utf-8')


def components(component):
    return ['neo4j', 'ollama'] if component == 'all' else [component]


def start(runtime, component, java_home):
    env = os.environ.copy()
    pids_path = runtime / 'processes.json'
    pids = json.loads(pids_path.read_text()) if pids_path.exists() else {}
    for name in components(component):
        if name == 'neo4j':
            try:
                request('http://127.0.0.1:7474')
                print('Neo4j already listening at http://127.0.0.1:7474')
                continue
            except Exception:
                pass
            homes = list((runtime / 'neo4j').glob('neo4j-community-*'))
            if not homes:
                raise RuntimeError('Run services.py install --component neo4j first.')
            home = homes[0]
            if not java_home:
                candidates = list(Path(r'C:\Program Files\Java').glob('jdk-21*'))
                java_home = str(candidates[0]) if candidates else os.getenv('JAVA_HOME', '')
            if not (Path(java_home) / 'bin/java.exe').exists():
                raise RuntimeError('Set --java-home to Java 21 for Neo4j 5.26.')
            env['JAVA_HOME'] = java_home
            conf = home / 'conf/neo4j.conf'
            values = {'server.default_listen_address': '127.0.0.1',
                      'server.default_advertised_address': '127.0.0.1',
                      'server.bolt.listen_address': '127.0.0.1:7687',
                      'server.http.listen_address': '127.0.0.1:7474',
                      'server.memory.heap.initial_size': '256m',
                      'server.memory.heap.max_size': '512m',
                      'server.memory.pagecache.size': '128m'}
            lines = [line for line in conf.read_text(encoding='utf-8').splitlines()
                     if line.split('=', 1)[0].strip() not in values]
            conf.write_text('\n'.join(lines + [key + '=' + value for key, value in values.items()]) + '\n', encoding='utf-8')
            marker = runtime / 'neo4j-password-initialized'
            if not marker.exists() and not (home / 'data/databases/system').exists():
                result = subprocess.run(['cmd', '/d', '/c', str(home / 'bin/neo4j-admin.bat'), 'dbms', 'set-initial-password', os.getenv('NEO4J_PASSWORD', 'demo-local-2026')],
                                        env=env, cwd=home, capture_output=True, text=True, timeout=60, creationflags=subprocess.CREATE_NO_WINDOW)
                if result.returncode:
                    raise RuntimeError(result.stderr or result.stdout)
                marker.write_text('initialized', encoding='utf-8')
            command = ['cmd', '/d', '/c', str(home / 'bin/neo4j.bat'), 'console']
        else:
            try:
                request('http://127.0.0.1:11434/api/tags')
                print('Ollama already listening at http://127.0.0.1:11434')
                continue
            except Exception:
                pass
            binary = runtime / 'ollama/ollama.exe'
            if not binary.exists():
                raise RuntimeError('Run services.py install --component ollama first.')
            env['OLLAMA_HOST'] = '127.0.0.1:11434'
            env['OLLAMA_MODELS'] = str(runtime / 'models')
            command = [str(binary), 'serve']
        stdout = (runtime / (name + '.stdout.log')).open('ab')
        stderr = (runtime / (name + '.stderr.log')).open('ab')
        try:
            process = subprocess.Popen(command, env=env, cwd=runtime, stdout=stdout, stderr=stderr,
                                       creationflags=subprocess.CREATE_NO_WINDOW)
        finally:
            stdout.close()
            stderr.close()
        pids[name] = {'pid': process.pid, 'command': command}
        print(name, 'started, PID', process.pid, flush=True)
    pids_path.write_text(json.dumps(pids, indent=2), encoding='utf-8')


def pull_models():
    for model in [os.getenv('OLLAMA_CHAT_MODEL', 'qwen2.5:3b'), os.getenv('OLLAMA_EMBED_MODEL', 'bge-m3')]:
        req = urllib.request.Request('http://127.0.0.1:11434/api/pull',
                                     data=json.dumps({'model': model, 'stream': True}).encode(),
                                     headers={'Content-Type': 'application/json'})
        last = None
        with urllib.request.urlopen(req, timeout=180) as response:
            for line in response:
                row = json.loads(line)
                if row.get('error'):
                    raise RuntimeError(row['error'])
                progress = int(row.get('completed', 0) * 100 / max(row.get('total', 1), 1)) // 10 * 10
                status = (row.get('status'), progress)
                if status != last:
                    print(model, *status, flush=True)
                    last = status


def stop(runtime, component):
    """Stop only recorded, command-verified project processes and their children."""
    if os.name != 'nt':
        raise RuntimeError('Portable service stop is for Windows; use docker compose down for Docker.')
    path = runtime / 'processes.json'
    pids = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
    quoted_runtime = str(runtime).replace("'", "''")
    for name in components(component):
        record = pids.get(name)
        if not record:
            print(name, 'has no recorded project process; nothing stopped.')
            continue
        pid = int(record['pid'])
        # One PowerShell scope checks process identity before stopping anything.
        command = f"""$ErrorActionPreference='Stop'
$taskRoot='{quoted_runtime}'
$taskProcess=Get-CimInstance Win32_Process -Filter 'ProcessId = {pid}'
if ($null -eq $taskProcess) {{ exit 0 }}
if (-not $taskProcess.CommandLine -or $taskProcess.CommandLine.IndexOf($taskRoot,[StringComparison]::OrdinalIgnoreCase) -lt 0 -or $taskProcess.CommandLine.IndexOf('{name}',[StringComparison]::OrdinalIgnoreCase) -lt 0) {{ Write-Error 'Recorded PID no longer belongs to this project; refused to stop it.'; exit 3 }}
function Stop-ExistingProjectProcess([int]$taskId) {{
  try {{ Stop-Process -Id $taskId -Force -Confirm:$false -ErrorAction Stop }}
  catch {{ if (Get-Process -Id $taskId -ErrorAction SilentlyContinue) {{ throw }} }}
}}
function Stop-ProjectChildren([int]$parentTaskId) {{
  foreach ($childTask in @(Get-CimInstance Win32_Process -Filter ('ParentProcessId = ' + $parentTaskId))) {{
    if ($childTask.CommandLine -and $childTask.CommandLine.IndexOf($taskRoot,[StringComparison]::OrdinalIgnoreCase) -ge 0) {{
      Stop-ProjectChildren $childTask.ProcessId
      Stop-ExistingProjectProcess $childTask.ProcessId
    }}
  }}
}}
Stop-ProjectChildren {pid}
Stop-ExistingProjectProcess {pid}
"""
        result = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', command],
                                capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW, timeout=30)
        if result.returncode:
            raise RuntimeError(result.stderr.strip() or 'Could not stop project service.')
        pids.pop(name, None)
        print(name, 'recorded project process stopped or already exited.')
    path.write_text(json.dumps(pids, indent=2), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['install', 'start', 'stop', 'models', 'status', 'wait'])
    parser.add_argument('--component', choices=['all', 'neo4j', 'ollama'], default='all')
    parser.add_argument('--runtime-root', type=Path, default=ROOT / '.runtime-v2')
    parser.add_argument('--java-home', default='')
    parser.add_argument('--skip-model-check', action='store_true')
    args = parser.parse_args()
    runtime = args.runtime_root.resolve()
    runtime.mkdir(parents=True, exist_ok=True)
    if args.action == 'install':
        install(runtime, args.component)
    elif args.action == 'start':
        start(runtime, args.component, args.java_home)
    elif args.action == 'stop':
        stop(runtime, args.component)
    elif args.action == 'models':
        pull_models()
    elif args.action == 'wait':
        for _ in range(45):
            try:
                request('http://127.0.0.1:7474')
                tags = request('http://127.0.0.1:11434/api/tags')
                names = {row['name'] for row in tags.get('models', [])}
                required = [settings.CHAT_MODEL, settings.EMBED_MODEL]
                if not args.skip_model_check and any(m not in names and m + ':latest' not in names for m in required):
                    raise RuntimeError('Models missing. Run setup_full.bat or scripts/services.py models.')
                print('Services ready.')
                break
            except RuntimeError:
                raise
            except Exception:
                time.sleep(1)
        else:
            raise RuntimeError('Services did not become ready; inspect .runtime-v2 logs.')
    else:
        for url in ['http://127.0.0.1:7474', 'http://127.0.0.1:11434/api/tags']:
            try:
                print(url, json.dumps(request(url), ensure_ascii=False))
            except Exception as exc:
                print(url, type(exc).__name__)


if __name__ == '__main__':
    main()
