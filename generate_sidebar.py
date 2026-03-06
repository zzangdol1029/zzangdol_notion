"""Generate _sidebar.md from the pages/ directory structure."""
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
PAGES_DIR = os.path.join(BASE, 'pages')
OUTPUT = os.path.join(BASE, '_sidebar.md')

CATEGORY_LABELS = {
    'ai-learning': 'AI 학습',
    'bbp': 'BBP',
    'competency-eval': '역량평가',
    'graduate-school': '대학원',
    'procurement-api-project': '조달청 API 프로젝트',
    'proposals': '제안작업',
}

SKIP_FILES = {'INDEX.md', 'index.md'}
SKIP_DIRS = {'.git', '__pycache__', 'node_modules', '.automation', '.templates', 'assets'}


def name_to_title(filename):
    name = filename
    if name.endswith('.md'):
        name = name[:-3]
    name = name.replace('-', ' ').replace('_', ' ')
    name = re.sub(r'\s+', ' ', name).strip()
    if name:
        name = name[0].upper() + name[1:]
    return name


def build_tree(directory, rel_prefix='pages'):
    entries = []
    try:
        items = sorted(os.listdir(directory))
    except PermissionError:
        return entries

    dirs = []
    files = []
    for item in items:
        full = os.path.join(directory, item)
        if os.path.isdir(full) and item not in SKIP_DIRS:
            dirs.append(item)
        elif os.path.isfile(full) and item.endswith('.md') and item not in SKIP_FILES:
            files.append(item)

    for f in files:
        rel_path = f'{rel_prefix}/{f}'
        title = name_to_title(f)
        entries.append(('file', title, rel_path))

    for d in dirs:
        sub_prefix = f'{rel_prefix}/{d}'
        label = CATEGORY_LABELS.get(d, name_to_title(d))
        children = build_tree(os.path.join(directory, d), sub_prefix)
        entries.append(('dir', label, sub_prefix, children))

    return entries


def render(entries, indent=0):
    lines = []
    prefix = '  ' * indent

    for entry in entries:
        if entry[0] == 'file':
            _, title, path = entry
            lines.append(f'{prefix}- [{title}]({path})')
        elif entry[0] == 'dir':
            _, label, path, children = entry
            if not children:
                continue
            index_md = f'{path}/INDEX.md'
            index_path = os.path.join(BASE, index_md.replace('/', os.sep))
            if os.path.isfile(index_path):
                lines.append(f'{prefix}- **[{label}]({index_md})**')
            else:
                lines.append(f'{prefix}- **{label}**')
            lines.extend(render(children, indent + 1))

    return lines


def main():
    lines = []
    lines.append('- **대시보드**')
    lines.append('  - [홈](/)')

    root_files = []
    root_dirs = []
    try:
        items = sorted(os.listdir(PAGES_DIR))
    except FileNotFoundError:
        print(f'Error: {PAGES_DIR} not found')
        return

    for item in items:
        full = os.path.join(PAGES_DIR, item)
        if os.path.isdir(full) and item not in SKIP_DIRS:
            root_dirs.append(item)
        elif os.path.isfile(full) and item.endswith('.md') and item not in SKIP_FILES:
            root_files.append(item)

    if root_files:
        lines.append('')
        lines.append('- **문서**')
        for f in root_files:
            title = name_to_title(f)
            lines.append(f'  - [{title}](pages/{f})')

    for d in root_dirs:
        label = CATEGORY_LABELS.get(d, name_to_title(d))
        children = build_tree(os.path.join(PAGES_DIR, d), f'pages/{d}')
        if not children:
            continue
        lines.append('')
        index_md = f'pages/{d}/INDEX.md'
        index_path = os.path.join(BASE, index_md.replace('/', os.sep))
        if os.path.isfile(index_path):
            lines.append(f'- **[{label}](pages/{d}/INDEX.md)**')
        else:
            lines.append(f'- **{label}**')
        lines.extend(render(children, 1))

    content = '\n'.join(lines) + '\n'
    with open(OUTPUT, 'w', encoding='utf-8') as f:
        f.write(content)

    total = content.count('[')
    print(f'Generated _sidebar.md with {total} links')


if __name__ == '__main__':
    main()
