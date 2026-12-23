"""Install or package the AI Quit skills locally. No network access."""
import argparse
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
SKILLS = ("ai-quit", "ai-praise", "ai-roast")
FILES = ("SKILL.md", "agents/openai.yaml", "scripts/report.py", "assets/report.html", "assets/pages.html")


def pack(path, name, content):
    # Identical timestamps keep rebuilds free of unrelated binary changes.
    with ZipFile(path, "x") as archive:
        for relative, data in content.items():
            info = ZipInfo(f"{name}/{relative}")
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)


def install(path, content):
    path.mkdir(parents=True, exist_ok=False)
    # The explicit-only policy has to exist before the host sees SKILL.md.
    for relative in reversed(content):
        dest = path / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as out:
            out.write(content[relative])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", action="store_true",
                        help="Create a separate ZIP per skill in the current directory, without installing.")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--all", action="store_true", help="Select all three skills.")
    selection.add_argument("--only", choices=SKILLS, nargs="+", help="Select specific skills (default: ai-quit).")
    args = parser.parse_args()
    names = SKILLS if args.all else tuple(dict.fromkeys(args.only or SKILLS[:1]))
    dest = Path.cwd() if args.pack else Path.home() / ".agents" / "skills"
    targets = {name: dest / (name + ".zip" if args.pack else name) for name in names}

    for path in targets.values():
        if path.exists() or path.is_symlink():
            sys.exit(f"Already exists: {path}. Nothing changed. Use --only to select missing skills.")
    payloads = {name: {f: (ROOT / name / f).read_bytes() for f in FILES} for name in names}
    for name, path in targets.items():
        if args.pack:
            pack(path, name, payloads[name])
            print("Packaged", path)
        else:
            install(path, payloads[name])
            print("Installed", path)
    if not args.pack:
        print(f"Open a chat and send ${names[0]}. Fork first if you want to keep the original clean.")


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        sys.exit(f"Could not finish: {error}")
