"""Install AI Quit locally or prepare its two-file upload. No network calls."""
import argparse
from pathlib import Path
import sys
from zipfile import ZipFile, ZIP_DEFLATED

NAME = "ai-quit"
HERE = Path(__file__).resolve().parent
FILES = ("SKILL.md", "agents/openai.yaml")


def main():
    parser = argparse.ArgumentParser(description="AI 离职申请 · 本地安装或打包")
    parser.add_argument("--pack", action="store_true", help="只生成 ai-quit.zip，不安装")
    args = parser.parse_args()
    content = {name: (HERE / NAME / name).read_bytes() for name in FILES}
    if args.pack:
        outfile = Path.cwd() / (NAME + ".zip")
        with ZipFile(outfile, "x", compression=ZIP_DEFLATED) as archive:
            for name, data in content.items():
                archive.writestr(NAME + "/" + name, data)
        print("已生成", outfile)
        return

    target = Path.home() / ".agents" / "skills" / NAME
    target.mkdir(parents=True, exist_ok=False)
    # Create the policy before the entry point so the skill is never exposed without it.
    for name in reversed(FILES):
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as out:
            out.write(content[name])
    print("已安装到", target)
    print("在想玩的对话里先 /fork，在新分支 /rename AI 离职申请，再发 $ai-quit 开写。")


if __name__ == "__main__":
    try:
        main()
    except FileExistsError as error:
        sys.exit("目标已存在，没有覆盖。请先核对并备份：" + str(error.filename))
    except OSError as error:
        sys.exit("操作未完成，请检查文件与权限：" + str(error))
