# -*- coding: utf-8 -*-
"""Check whether this machine can run the deck pipeline, and print what to install.

Usage:
    python scripts/doctor.py

Exit code 0 = everything required is present. 1 = something required is missing.
Optional items (video, Office QA) never fail the run; they only change which steps
the agent should skip.
"""
import importlib.util
import platform
import sys

REQUIRED = [
    ('pptx', 'python-pptx', 'python -m pip install python-pptx'),
    ('PIL', 'Pillow', 'python -m pip install Pillow'),
]
OPTIONAL = [
    ('imageio_ffmpeg', 'imageio-ffmpeg', 'python -m pip install imageio-ffmpeg',
     'only needed to shrink/embed a local video'),
]


def has_module(name):
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


def office_progids():
    """Return installed presentation ProgIDs, without launching anything."""
    if platform.system() != 'Windows':
        return []
    try:
        import winreg
    except ImportError:
        return []
    found = []
    for pid in ('PowerPoint.Application', 'KWPP.Application'):
        try:
            winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, pid).Close()
            found.append(pid)
        except OSError:
            pass
    return found


def main():
    print('ai-ppt environment check')
    print('  python   : %s' % sys.executable)
    print('  version  : %s' % platform.python_version())
    print('  platform : %s' % platform.system())
    print('')

    missing = []
    print('required')
    for mod, pkg, cmd in REQUIRED:
        if has_module(mod):
            print('  [ok]      %s' % pkg)
        else:
            print('  [MISSING] %s   ->  %s' % (pkg, cmd))
            missing.append((pkg, cmd))

    print('')
    print('optional')
    for mod, pkg, cmd, why in OPTIONAL:
        if has_module(mod):
            print('  [ok]      %s' % pkg)
        else:
            print('  [skip]    %s (%s)   ->  %s' % (pkg, why, cmd))

    office = office_progids()
    if office:
        print('  [ok]      presentation COM: %s' % ', '.join(office))
    elif platform.system() == 'Windows':
        print('  [skip]    no PowerPoint/WPS found -> skip export_qa.ps1, '
              'read the page images directly instead')
    else:
        print('  [skip]    export_qa.ps1 is Windows-only -> skip it, '
              'read the page images directly instead')

    print('')
    print('image generation')
    print('  Cannot be detected from here. The agent must confirm it can call a')
    print('  text-to-image tool. If it cannot, stop and ask the user which tool to')
    print('  use; do not invent one.')

    print('')
    if missing:
        print('RESULT: not ready. Install the items above, then re-run this check.')
        for pkg, cmd in missing:
            print('  %s' % cmd)
        return 1
    print('RESULT: ready. Deck assembly and contact sheets will work.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
