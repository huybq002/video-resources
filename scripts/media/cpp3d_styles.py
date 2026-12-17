#!/usr/bin/env python3
"""Pinned lookup of the petergpt/cpp-3d-styles recipe library (MIT).

Only the read-only helpers are wrapped: find / show / extract. This never compiles or runs the C++
studies; building and rendering an extracted study is a separate, reviewed step (see
tiktok/references/cpp-3d-styles-study-2026-12-17.md). Upstream is cloned under .cache/cpp-3d-styles.

  python3 scripts/media/cpp3d_styles.py install
  python3 scripts/media/cpp3d_styles.py find "isometric cutaway"
  python3 scripts/media/cpp3d_styles.py show 527
  python3 scripts/media/cpp3d_styles.py extract 527 outputs/<id>/study-527
"""
import subprocess, sys, pathlib

REPO = 'https://github.com/petergpt/cpp-3d-styles.git'
SHA = '839fc738a85513fc7bd14fb36076029e3d6ac89f'
ROOT = pathlib.Path(__file__).resolve().parents[2]
DEST = ROOT / '.cache' / 'cpp-3d-styles'


def install():
    if (DEST / 'styles.py').exists():
        head = subprocess.run(['git', '-C', str(DEST), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        if head == SHA:
            return DEST
        raise SystemExit('cache at %s is not pinned commit %s; delete it and rerun' % (head, SHA))
    DEST.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['git', 'init', '-q', str(DEST)], check=True)
    subprocess.run(['git', '-C', str(DEST), 'fetch', '-q', '--depth', '1', REPO, SHA], check=True)
    subprocess.run(['git', '-C', str(DEST), 'checkout', '-q', 'FETCH_HEAD'], check=True)
    return DEST


def main(argv):
    if not argv or argv[0] not in ('install', 'find', 'show', 'extract'):
        print(__doc__)
        return 2
    d = install()
    if argv[0] == 'install':
        print('ok', d, SHA)
        return 0
    # -I: do not import modules from the untrusted checkout's directory implicitly beyond the script itself
    return subprocess.run([sys.executable, str(d / 'styles.py')] + argv, cwd=str(d)).returncode


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
