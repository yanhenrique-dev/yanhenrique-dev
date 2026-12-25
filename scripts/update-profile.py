import json
import os
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

OWNER = 'yanhenrique-dev'
ROOT = Path(__file__).resolve().parents[1]

# repo on GitHub -> (regex, replacement) pairs per file
UPDATES = {
    'OpenScrcpy': [
        ('README.md', r'\*\*\d+(?:\.\d+)+\*\* is the current release\.', '**{v}** is the current release.'),
        ('assets/openscrcpy-light.svg', r'v\d+(?:\.\d+)+, Rust \+ GPUI', 'v{v}, Rust + GPUI'),
        ('assets/openscrcpy-dark.svg', r'v\d+(?:\.\d+)+, Rust \+ GPUI', 'v{v}, Rust + GPUI'),
    ],
    'whatsplus-releases': [
        ('README.md', r'with \*\*[^*]+\*\* as the current build\.', 'with **{v}** as the current build.'),
        ('assets/whatsplus-light.svg', r'v\d+(?:\.\d+)+, private source', 'v{v}, private source'),
        ('assets/whatsplus-dark.svg', r'v\d+(?:\.\d+)+, private source', 'v{v}, private source'),
    ],
    'KernelCode': [
        ('README.md', r'\*\*\d+(?:\.\d+)+\*\* is out\.', '**{v}** is out.'),
        ('assets/kernelcode-light.svg', r'v\d+(?:\.\d+)+, Tauri 2', 'v{v}, Tauri 2'),
        ('assets/kernelcode-dark.svg', r'v\d+(?:\.\d+)+, Tauri 2', 'v{v}, Tauri 2'),
    ],
    'RepoDeck': [
        ('README.md', r'\*\*\d+(?:\.\d+)+\*\* is the latest RepoDeck release\.', '**{v}** is the latest RepoDeck release.'),
        ('assets/repodeck-light.svg', r'v\d+(?:\.\d+)+, Rust \+ GPUI Kit', 'v{v}, Rust + GPUI Kit'),
        ('assets/repodeck-dark.svg', r'v\d+(?:\.\d+)+, Rust \+ GPUI Kit', 'v{v}, Rust + GPUI Kit'),
    ],
    'kde-plasma-loading': [
        ('assets/kde-plasma-loading-light.svg', r'v\d+(?:\.\d+)+, QML, Plasma 6', 'v{v}, QML, Plasma 6'),
        ('assets/kde-plasma-loading-dark.svg', r'v\d+(?:\.\d+)+, QML, Plasma 6', 'v{v}, QML, Plasma 6'),
    ],
}


def latest_version(repo):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-version-updater'}
    token = os.environ.get('GH_TOKEN')
    if token:
        headers['Authorization'] = 'Bearer ' + token
    url = f'https://api.github.com/repos/{OWNER}/{repo}/releases/latest'
    try:
        with urlopen(Request(url, headers=headers), timeout=60) as response:
            tag = json.load(response)['tag_name'].strip()
    except HTTPError as error:
        if error.code == 404:
            print(f'skipping {repo}: no published release')
            return None
        raise
    match = re.search(r'\d+(?:\.\d+)+', tag)
    if not match:
        print(f'skipping {repo}: tag {tag!r} has no version number')
        return None
    return match.group(0)


def main():
    versions = {}
    for repo in UPDATES:
        version = latest_version(repo)
        if version:
            versions[repo] = version
            print(f'{repo}: latest is {version}')

    files = {}
    for repo, version in versions.items():
        for rel_path, pattern, template in UPDATES[repo]:
            path = ROOT / rel_path
            text = files.get(rel_path)
            if text is None:
                text = path.read_text(encoding='utf-8')
            new_text, count = re.subn(pattern, template.format(v=version), text)
            if count != 1:
                raise SystemExit(f'{rel_path}: expected 1 match for {pattern!r}, found {count}')
            if new_text != text:
                print(f'updated {rel_path}: {repo} -> {version}')
            files[rel_path] = new_text

    for rel_path, new_text in files.items():
        path = ROOT / rel_path
        if path.read_text(encoding='utf-8') != new_text:
            path.write_text(new_text, encoding='utf-8')

    if not versions:
        raise SystemExit('No versions could be resolved; keeping files unchanged.')


if __name__ == '__main__':
    main()
