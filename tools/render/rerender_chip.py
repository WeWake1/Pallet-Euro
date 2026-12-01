"""Re-render everything a page shows with EPAL-family pallets, after the blocks became pressed wood chips and the EPAL
control staple was added (decisions #139-#140, 2026-12-01). Runs the steps one after another (one Blender at a time) and
logs to tools/render/out/rerender_chip.log. Meant to be started detached, so it survives the Claude session:

  PowerShell: Start-Process python -ArgumentList 'tools/render/rerender_chip.py' -WindowStyle Hidden
  or simply:  python tools/render/rerender_chip.py

Each step is skipped when its marker file exists (tools/render/out/rerender_chip/<step>.done), so a stopped queue can be
started again and carries on. Delete the folder to run everything again.
"""
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "tools", "render", "out")
MARK = os.path.join(OUT, "rerender_chip")
LOG = os.path.join(OUT, "rerender_chip.log")
PY = sys.executable

EPAL_FAMILY = ["euro-pallet-1200x800", "euro-industrial-pallet-1200x1000", "euro-industrial-pallet-1000x1200",
               "cp1-type-pallet-1000x1200", "cp2-type-pallet-800x1200", "cp3-type-pallet-1140x1140",
               "cp4-type-pallet-1100x1300", "cp5-type-pallet-760x1140", "cp6-type-pallet-1200x1000",
               "cp7-type-pallet-1300x1100", "cp8-type-pallet-1140x1140", "cp9-type-pallet-1140x1140",
               "pallet-collar-1200x800"]          # the collar stands on an EPAL 1

STEPS = [
    # quick ones first, so the pages update soon
    ("catalogue", [PY, "tools/render/render_all.py", *EPAL_FAMILY, "--glb"]),
    ("stills", [PY, "tools/render/run.py", "cats", "r9", "worlds", "inner-photo", "r8-container"]),
    ("hero-fit", [PY, "tools/render/run.py", "r11-fit"]),
    ("container", [PY, "tools/render/run.py", "container"]),
    ("anatomy", [PY, "tools/render/run.py", "anatomy"]),
    ("anatomy-trace", [PY, "tools/render/trace_ids.py", "tools/render/out/anatomy-ids", "public/dev/inner/anatomy/outlines.json"]),
    ("mark", [PY, "tools/render/run.py", "mark2"]),
    ("industries", [PY, "tools/render/run.py", "r10-industries"]),
]


def log(msg):
    line = time.strftime("%H:%M:%S ") + msg
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line, flush=True)


def main():
    os.makedirs(MARK, exist_ok=True)
    log("queue start")
    for name, cmd in STEPS:
        done = os.path.join(MARK, name + ".done")
        if os.path.exists(done):
            log(f"skip {name} (done before)")
            continue
        log(f"start {name}: {' '.join(cmd[1:])}")
        t0 = time.time()
        with open(LOG, "a", encoding="utf-8") as f:
            p = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT)
        if p.returncode:
            log(f"FAILED {name} (exit {p.returncode}) after {time.time() - t0:.0f} s; queue stopped")
            sys.exit(p.returncode)
        open(done, "w").close()
        log(f"done {name} in {time.time() - t0:.0f} s")
    log("queue finished")


if __name__ == "__main__":
    main()
