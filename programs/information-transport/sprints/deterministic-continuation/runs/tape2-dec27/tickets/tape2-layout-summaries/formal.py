"""Check the packet lemmas with the parent's pinned toolchain and libraries."""
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean/lean-toolchain").exists())
DRAW = "1fd12d08a5391b3990724462c6104ef0079415a4"


def main():
    checker = HERE.parent / "tape2-layout-draw/formal.py"
    source = subprocess.check_output(
        ["git", "show", DRAW + ":" + str(checker.relative_to(ROOT))], cwd=ROOT)
    if source != checker.read_bytes():
        raise RuntimeError("Parent dependency checker changed")
    # The pinned checker discovers the Lean files beside __file__.
    env = {"__file__": str(HERE / "formal.py"), "__name__": "parent"}
    exec(compile(source, str(checker), "exec"), env)
    env["main"]()


if __name__ == "__main__":
    main()
