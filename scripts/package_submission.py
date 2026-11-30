"""Build a source-and-artifact ZIP, excluding environments and live session data."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {'.venv', 'node_modules', '__pycache__', '.pytest_cache', '.git', 'submission', 'tmp', '.runtime-v2', '.ipynb_checkpoints'}


def source_files():
    for path in sorted(ROOT.rglob('*')):
        relative = path.relative_to(ROOT)
        if (not path.is_file() or any(part in EXCLUDED for part in relative.parts)
                or path.name == '.env' or path.name == 'knowledge.sqlite'
                or path.suffix == '.pyc' or path.name.endswith(('-wal', '-shm', '-journal'))):
            continue
        public_test_logs = {'compile.log','pytest.log','dom.log','frontend_build.log','syntax_bundle.log','chat_metrics.log',
                            'development_eval.log','retrieval.log','system_audit.log'}
        if path.suffix == '.log' and not (relative.as_posix().startswith('results/v3/') and path.name in public_test_logs):
            continue
        yield path, relative.as_posix()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='Verify packaged source hashes before running the app')
    args = parser.parse_args()
    manifest = ROOT / 'MANIFEST_SHA256.json'
    if args.check:
        recorded = json.loads(manifest.read_text(encoding='utf-8'))
        bad = [name for name, digest in recorded.items() if not (ROOT / name).is_file()
               or hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest]
        if bad:
            raise SystemExit('Files differ from package manifest: ' + ', '.join(bad))
        print(f'Checked {len(recorded)} files: hashes match.')
        return
    payload = {name: path.read_bytes() for path, name in source_files() if name != manifest.name}
    hashes = {name: hashlib.sha256(data).hexdigest() for name, data in payload.items()}
    manifest.write_text(json.dumps(hashes, ensure_ascii=False, indent=2), encoding='utf-8')
    payload[manifest.name] = manifest.read_bytes()
    output = ROOT / 'submission' / 'DiaLearn_MAS_NguyenVanHien_v3.1_React.zip'
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
        for name, data in payload.items():
            archive.writestr(f'DiaLearn_MAS/{name}', data)
    with ZipFile(output) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(payload)
    print(output)
    print('SHA256:', hashlib.sha256(output.read_bytes()).hexdigest())
    print('Files:', len(payload), '| Bytes:', output.stat().st_size)


if __name__ == '__main__':
    main()
