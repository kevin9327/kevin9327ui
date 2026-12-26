#!/usr/bin/env python3
"""Link this folder into the skill folders of Claude Code and Codex, or remove the links."""
import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"claude": Path.home() / ".claude" / "skills", "codex": Path.home() / ".agents" / "skills"}


def is_link(path):
    return path.is_symlink() or (os.path.lexists(path) and os.path.realpath(path) != os.path.join(os.path.realpath(path.parent), path.name))


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--only", choices=list(TARGETS))
    p.add_argument("--remove", action="store_true")
    a = p.parse_args()
    failed = False
    for name, folder in TARGETS.items():
        if a.only and a.only != name:
            continue
        link = folder / ROOT.name
        if os.path.lexists(link) and not is_link(link):
            print(f"{name}: {link} 는 연결이 아닌 실제 폴더라 건드리지 않았습니다.")
            failed = True
        elif a.remove:
            if os.path.lexists(link):
                os.rmdir(link) if os.name == "nt" else link.unlink()  # removes the link, never what it points to
            print(f"{name}: 연결을 뗐습니다.")
        elif os.path.lexists(link) and os.path.realpath(link) == os.path.realpath(ROOT):
            print(f"{name}: 이미 연결돼 있습니다. {link}")
        elif os.path.lexists(link):
            print(f"{name}: {link} 가 다른 곳({os.path.realpath(link)})을 가리킵니다. --remove 후 다시 실행하세요.")
            failed = True
        else:
            folder.mkdir(parents=True, exist_ok=True)
            if os.name == "nt":  # a junction needs no administrator rights
                subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(ROOT)], check=True, stdout=subprocess.DEVNULL)
            else:
                link.symlink_to(ROOT, target_is_directory=True)
            print(f"{name}: 연결했습니다. {link}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
