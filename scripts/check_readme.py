"""Compile every Lean block in the main README, in reading order."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--toolchain", help="Override the workspace or pinned Lean version")
    parser.add_argument("--readme", type=Path, default=ROOT / "README.md")
    args = parser.parse_args()
    blocks = re.findall(r"^```lean\n(.*?)^```\s*$", args.readme.read_text(), re.M | re.S)
    if not blocks:
        raise SystemExit("No Lean examples found; refusing an empty check.")
    environment = os.environ.copy()
    bundled_home = ROOT / ".tools/elan"
    if (bundled_home / "bin/lake").is_file():
        lake = str(bundled_home / "bin/lake")
        environment["ELAN_HOME"] = str(bundled_home)
    else:
        lake = shutil.which("lake")
    if not lake:
        raise SystemExit("Run ./workbench setup first, or install Lean through elan.")
    toolchain = args.toolchain
    if not toolchain:
        stamp = ROOT / "lean/.lake/build/workspace-build.json"
        if stamp.is_file():
            toolchain = json.loads(stamp.read_text())["toolchain"]
        else:
            toolchain = (ROOT / "lean/lean-toolchain").read_text().strip()
    command = [lake, "+" + toolchain]
    print(f"Checking {len(blocks)} README Lean blocks with {toolchain}", flush=True)
    subprocess.run(command + ["build", "Historical"], cwd=ROOT / "lean", env=environment, check=True)
    with tempfile.TemporaryDirectory(prefix="comparative-readme-") as temporary:
        source = Path(temporary) / "ReadmeExamples.lean"
        source.write_text("\n\n".join(blocks) + "\n")
        subprocess.run(
            command + ["env", "lean", "-DwarningAsError=true", str(source)],
            cwd=ROOT / "lean", env=environment, check=True,
        )
    print("All README Lean examples passed.")


if __name__ == "__main__":
    main()
