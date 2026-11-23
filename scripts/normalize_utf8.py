"""Make pathlib text I/O portable on Windows without changing formatting."""
import ast
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    changed = []
    for folder in ['app', 'scripts', 'tests']:
        for path in (root / folder).glob('*.py'):
            source = path.read_text(encoding='utf-8')
            offsets = [0]
            for line in source.splitlines(keepends=True):
                offsets.append(offsets[-1] + len(line.encode('utf-8')))
            edits = []
            for node in ast.walk(ast.parse(source)):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                        and node.func.attr in ['read_text', 'write_text']
                        and not any(k.arg == 'encoding' for k in node.keywords)):
                    end = offsets[node.end_lineno - 1] + node.end_col_offset - 1
                    edits.append((end, (', ' if node.args or node.keywords else '') + "encoding='utf-8'"))
            if edits:
                data = source.encode('utf-8')
                for offset, text in sorted(edits, reverse=True):
                    data = data[:offset] + text.encode() + data[offset:]
                path.write_bytes(data)
                changed.append(str(path.relative_to(root)))
    print('Updated explicit UTF-8:', ', '.join(changed) or 'already explicit')


if __name__ == '__main__':
    main()
