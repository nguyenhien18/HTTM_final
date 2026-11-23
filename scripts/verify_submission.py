"""Reproduce functional checks without retraining or requiring Docker."""
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'results'


def smoke():
    import httpx
    with socket.socket() as connection:
        connection.bind(('127.0.0.1', 0))
        port = connection.getsockname()[1]
    process = subprocess.Popen([sys.executable, '-m', 'uvicorn', 'app.main:app',
                                '--host', '127.0.0.1', '--port', str(port)], cwd=ROOT,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        with httpx.Client(base_url=f'http://127.0.0.1:{port}', timeout=5, trust_env=False) as client:
            for _ in range(100):
                try:
                    health = client.get('/api/health')
                    if health.status_code == 200:
                        break
                except httpx.TransportError:
                    pass
                if process.poll() is not None:
                    raise RuntimeError('Smoke server exited during startup.')
                time.sleep(.1)
            else:
                raise RuntimeError('Smoke server did not start within 10 seconds.')
            assert client.get('/').status_code == 200
            assert client.get('/static/conversation.js').status_code == 200
            result = client.post('/api/sessions', json={'kind': 'survey'}).json()
            session_id = result['session_id']
            sample = client.get('/api/examples/classifier').json()[0]
            steps = []
            while result['status'] != 'complete':
                field = result['pending_field']
                value = sample['features'][field]
                answer = str(int(value)) if field == 'age' else (
                    ('nam' if value else 'nữ') if field == 'gender' else ('có' if value else 'không'))
                response = client.post(f'/api/sessions/{session_id}/messages',
                                       json={'turn': result['turn'] + 1, 'message': answer})
                response.raise_for_status()
                result = response.json()
                steps.append(field)
                assert len(steps) <= 8
            assert result['knowledge']['sources']
            assert client.delete(f'/api/sessions/{session_id}').status_code == 204
            expired = client.post(f'/api/sessions/{session_id}/messages', json={'turn': result['turn'] + 1, 'message': 'có'})
            assert expired.status_code == 404
            output = {'health': health.json(), 'public_example_test_id': sample['test_id'],
                      'asked_fields': steps, 'prediction': result['prediction'],
                      'delete_verified': True, 'transport': 'real loopback HTTP'}
            (RESULTS / 'runtime_smoke.json').write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding='utf-8')
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)


def main():
    RESULTS.mkdir(exist_ok=True)
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    # Use the documented default backend for reproducibility on a fresh machine.
    env['GRAPH_BACKEND'] = 'sqlite'
    env['LLM_PROVIDER'] = 'off'
    checks = []

    def run(name, command):
        started = time.perf_counter()
        result = subprocess.run(command, cwd=ROOT, env=env, encoding='utf-8', errors='replace',
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180)
        checks.append({'name': name, 'status': 'passed' if result.returncode == 0 else 'failed',
                       'returncode': result.returncode, 'seconds': round(time.perf_counter() - started, 3),
                       'output': result.stdout[-12000:]})
        print(name, checks[-1]['status'], flush=True)
        return result.returncode == 0

    run('python_compile', [sys.executable, '-m', 'compileall', '-q', 'app', 'scripts', 'tests'])
    run('pytest', [sys.executable, '-m', 'pytest', 'tests', '-q', '--tb=short', '--junitxml=results/tests.xml'])
    run('retrieval_and_integration', [sys.executable, 'scripts/evaluate.py'])
    run('system_ablation', [sys.executable, 'scripts/evaluate_system.py'])
    node = shutil.which('node')
    if node:
        for filename in ['app.js', 'conversation.js', 'intake_compare.js', 'inspector.js']:
            run(f'javascript_syntax_{filename}', [node, '--check', f'app/static/{filename}'])
        if (ROOT / 'node_modules/jsdom/package.json').exists() or os.environ.get('NODE_PATH'):
            run('interface_dom', [node, '--test', 'tests/interface.test.cjs'])
        else:
            checks.append({'name': 'interface_dom', 'status': 'skipped', 'reason': 'Optional: npm ci --ignore-scripts'})
    else:
        checks.append({'name': 'interface_dom', 'status': 'skipped', 'reason': 'Optional Node.js is not installed'})
    previous_backend = os.environ.get('GRAPH_BACKEND')
    previous_llm = os.environ.get('LLM_PROVIDER')
    os.environ['GRAPH_BACKEND'] = 'sqlite'
    os.environ['LLM_PROVIDER'] = 'off'
    try:
        smoke()
        checks.append({'name': 'real_http_smoke', 'status': 'passed'})
    except Exception as error:
        checks.append({'name': 'real_http_smoke', 'status': 'failed', 'error': str(error)})
    finally:
        if previous_backend is None:
            os.environ.pop('GRAPH_BACKEND', None)
        else:
            os.environ['GRAPH_BACKEND'] = previous_backend
        if previous_llm is None:
            os.environ.pop('LLM_PROVIDER', None)
        else:
            os.environ['LLM_PROVIDER'] = previous_llm
    report = {'version': '2.3.0', 'checked_at': datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),
              'python': platform.python_version(), 'platform': platform.platform(), 'backend': 'sqlite',
              'checks': checks, 'passed': all(c['status'] != 'failed' for c in checks),
              'not_verified': ['Visual browser layout is outside these automated checks.',
                               'For actual Neo4j/Ollama checks see results/live_verification_v2.json and scripts/verify_live.py.'],
              'historical_only': ['results/browser_verification.json', 'results/neo4j_verification.json', 'results/retrieval_neo4j.json']}
    (RESULTS / 'verification_current.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
