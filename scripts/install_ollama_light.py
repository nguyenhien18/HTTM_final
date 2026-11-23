"""Fetch CPU/Vulkan files from the official ZIP using verified HTTP ranges."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

import httpx

URL = 'https://github.com/ollama/ollama/releases/download/v0.40.16/ollama-windows-amd64.zip'
SIZE = 1618244995


class RemoteZip(io.RawIOBase):
    def __init__(self):
        self.position = 0
        self.url = URL
        self.client = httpx.Client(follow_redirects=True, timeout=120, trust_env=False)

    def seekable(self):
        return True

    def seek(self, offset, whence=0):
        self.position = offset if whence == 0 else self.position + offset if whence == 1 else SIZE + offset
        return self.position

    def tell(self):
        return self.position

    def read(self, size=-1):
        size = min(SIZE - self.position, size if size >= 0 else SIZE - self.position)
        if size <= 0:
            return b''
        expected = f'bytes {self.position}-{self.position + size - 1}/{SIZE}'
        with self.client.stream('GET', self.url, headers={'Range': f'bytes={self.position}-{self.position + size - 1}'}) as response:
            if response.status_code != 206 or response.headers.get('content-range') != expected:
                raise RuntimeError('Official server did not honor the requested archive range.')
            self.url = str(response.url)
            data = response.read()
        if len(data) != size:
            raise RuntimeError('Incomplete archive range; rerun installation.')
        self.position += len(data)
        return data


def install_light(destination):
    destination = Path(destination).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    remote = RemoteZip()
    manifest = []
    try:
        with zipfile.ZipFile(remote) as zipped:
            for item in zipped.infolist():
                if item.is_dir() or '/cuda_' in item.filename:
                    continue
                target = (destination / item.filename).resolve()
                if not target.is_relative_to(destination):
                    raise RuntimeError('Unsafe archive path')
                target.parent.mkdir(parents=True, exist_ok=True)
                data = zipped.read(item)  # ZipFile checks the official archive CRC.
                target.write_bytes(data)
                manifest.append({'file': item.filename, 'sha256': hashlib.sha256(data).hexdigest()})
                print('Installed', item.filename, flush=True)
    finally:
        remote.client.close()
    (destination / 'portable_manifest.json').write_text(json.dumps({'source': URL, 'version': '0.40.16',
        'backends': ['cpu', 'vulkan'], 'files': manifest}, indent=2), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('destination', type=Path)
    install_light(parser.parse_args().destination)
