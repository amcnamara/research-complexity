"""Build the three published dependencies and check Vertex.lean at trust zero."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "GOAL.md").is_file())
CONV = "cost-of-convolution/runs/convolution-dec31/"
SOURCES = {
    "PortBuckets": ("31e6f84c55f6f7cfd5fabf987014f16ff606865a",
                    "cancellation-boundary/runs/cancellation-boundary-dec29/"
                    "tickets/face-transfer/Buckets.lean"),
    "ExitRows": ("00eb0698031175440f45d71683aa99e186926eb5",
                 CONV + "tickets/cv-translate/ExitRows.lean"),
    "Mixtures": ("5cb26f97436ee5a16be9c8e44627db583e8f5ff2",
                 CONV + "reports/Mixtures.lean"),
}


def run():
    lean = [str(Path.home() / ".elan/bin/lean"), "-j2", "--trust=0", "-DwarningAsError=true"]
    packages = ROOT.parent / "math/.lake/packages"
    with TemporaryDirectory(dir=HERE) as tmp:
        paths = [tmp] + [str(d) for d in packages.glob("*/.lake/build/lib/lean")]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        for name, (sha, path) in SOURCES.items():
            src = Path(tmp) / (name + ".lean")
            src.write_bytes(subprocess.check_output(
                ["git", "show", sha + ":programs/geometric-complexity/sprints/" + path],
                cwd=ROOT))
            subprocess.run(lean + ["--root=" + tmp, "-o", str(src.with_suffix(".olean")),
                                   str(src)], check=True, cwd=ROOT / "lean", env=env)
        subprocess.run(lean + [str(HERE / "Vertex.lean")], check=True, cwd=ROOT / "lean", env=env)


if __name__ == "__main__":
    run()
