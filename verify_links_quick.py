import os
import re
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.abspath(__file__))

LINK_RE = re.compile(r'!?\\[[^\\]]*\\]\\(([^)]+)\\)')


def is_external(url: str) -> bool:
    return url.startswith(('http://', 'https://', 'mailto:')) or url.startswith('#')


def main() -> None:
    md_files = []
    for base, _, files in os.walk(ROOT):
        for name in files:
            if name.lower().endswith('.md'):
                md_files.append(os.path.join(base, name))

    total_internal = 0
    broken = []

    for path in md_files:
        rel_dir = os.path.dirname(os.path.relpath(path, ROOT))
        try:
            with open(path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
        except UnicodeDecodeError:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()

        for lineno, line in enumerate(lines, 1):
            for url in LINK_RE.findall(line):
                if is_external(url):
                    continue
                total_internal += 1
                target = url.split('#', 1)[0]
                target = unquote(target)
                fs_path = os.path.normpath(os.path.join(ROOT, rel_dir, target))
                if not os.path.exists(fs_path):
                    broken.append((path, lineno, url))

    print('=== Quick Link Check ===')
    print(f'Total internal links: {total_internal}')
    print(f'Broken: {len(broken)}')
    if broken:
        print('--- Sample broken (up to 20) ---')
        for p, ln, u in broken[:20]:
            print(f'[{os.path.relpath(p, ROOT)}:{ln}] -> {u}')


if __name__ == '__main__':
    main()

