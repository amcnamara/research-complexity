"""Check the preview lemmas using the sibling math checkout."""
import json
import os
import pathlib
import subprocess
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean/lean-toolchain").is_file())
PARENT = "2b05000a47210cfb7eb73ad6ca3ec81c5f86c821"
MATH = ROOT.parent / "math"
MANIFEST = json.loads((MATH / "lake-manifest.json").read_text())
MATHLIB = "c44e0c8ee63ca166450922a373c7409c5d26b00b"

def main():
    libs = []
    found = False
    for pkg in MANIFEST["packages"]:
        package = MATH / ".lake/packages" / pkg["name"]
        rev = subprocess.check_output(
            ["git", "-C", str(package), "rev-parse", "HEAD"], text=True
        ).strip()
        if rev != pkg["rev"]:
            raise ValueError(pkg["name"])
        if pkg["name"] == "mathlib":
            if rev != MATHLIB:
                raise ValueError(rev)
            found = True
        libs.append(str(package / ".lake/build/lib/lean"))
    if not found:
        raise ValueError("mathlib missing")
    lean = pathlib.Path.home() / ".elan/bin/lean"
    def pinned(ticket, name):
        source = HERE.parent / ticket / name
        body = subprocess.check_output(
            ["git", "show", f"{PARENT}:{source.relative_to(ROOT)}"], cwd=ROOT
        )
        if body != source.read_bytes():
            raise ValueError(f"parent differs for {name}")
        return source

    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        def run(*args):
            env = dict(os.environ, LEAN_PATH=os.pathsep.join([tmp, *libs]))
            subprocess.run([str(lean), *args], check=True, cwd=ROOT / "lean", env=env)

        run("--version")
        flags = ("-t0", "-j2", "-DwarningAsError=true")
        sign = pinned("tape-reuse-forecast", "Sign.lean")
        cone = pinned("tape-reuse-inside", "Cones.lean")
        run(*flags, cone)
        run(*flags, "-R", sign.parent, "-o", pathlib.Path(tmp) / "Sign.olean", sign)
        for name in ("Diagonal.lean", "Directed.lean", "Likelihood.lean", "Weights.lean"):
            run(*flags, HERE / name)


if __name__ == "__main__":
    main()
