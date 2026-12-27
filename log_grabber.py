#!/usr/bin/env python3
"""
log_grabber.py — LogGrabber (SudarshanTechLabs)

Captures filtered device logs to a timestamped file, ready to attach to a GH/Linear issue.
Android via adb logcat; iOS via simctl spawn log. Stdlib only.

Usage:
  python3 log_grabber.py android [--filter "MyTag|Exception"] [--seconds 20] [--clear]
  python3 log_grabber.py ios [--filter "myapp"] [--seconds 20]
  python3 log_grabber.py --about

Android dumps the existing logcat buffer (keeps a crash reproduced earlier).
--clear wipes the buffer first, then streams new lines for --seconds.
"""
import sys
import shutil
import argparse
import subprocess
import threading
from pathlib import Path
from datetime import datetime

OUT = Path.home() / "Documents" / "Logs"
ABOUT = ("\n  LogGrabber v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. MIT License.\n  sunny.sudarshan@gmail.com\n")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="LogGrabber — filtered device logs → file")
    ap.add_argument("platform", choices=["android", "ios"])
    ap.add_argument("--filter", default="", help="regex to keep (grep -E)")
    ap.add_argument("--seconds", type=int, default=20)
    ap.add_argument("--clear", action="store_true",
                    help="android: clear the buffer, then stream new lines (old behaviour)")
    a = ap.parse_args()

    # compile before starting adb/simctl, so a bad regex can't leave the log stream running
    import re
    try:
        pat = re.compile(a.filter) if a.filter else None
    except re.error as e:
        ap.error(f"invalid --filter regex: {e}")

    tool = "adb" if a.platform == "android" else "xcrun"
    if not shutil.which(tool):
        sys.exit(f"  ✗ {tool} not found on PATH")

    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / f"{a.platform}-{datetime.now().strftime('%Y%m%d-%H%M%S')}.log"

    # device logs can hold invalid UTF-8; replace it instead of crashing mid-capture
    txt = {"encoding": "utf-8", "errors": "replace"}
    if a.platform == "android":
        if a.clear:
            try:  # clear; adb waits forever for a device, so bound it
                subprocess.run(["adb", "logcat", "-c"], check=False, timeout=a.seconds)
            except subprocess.TimeoutExpired:
                sys.exit(f"  ✗ adb logcat -c got no device within {a.seconds}s")
            proc = subprocess.Popen(["adb", "logcat"], stdout=subprocess.PIPE, **txt)
        else:
            proc = subprocess.Popen(["adb", "logcat", "-d"], stdout=subprocess.PIPE, **txt)
    else:
        proc = subprocess.Popen(
            ["xcrun", "simctl", "spawn", "booted", "log", "stream", "--style", "compact"],
            stdout=subprocess.PIPE, **txt)

    print(f"  capturing {a.platform} logs for {a.seconds}s → {dest.name}")
    import time
    end = time.time() + a.seconds
    # readline() blocks on a silent stream; killing the child at the deadline unblocks it with EOF
    timer = threading.Timer(a.seconds, proc.terminate)
    timer.start()
    n = seen = 0
    with dest.open("w", encoding="utf-8") as f:
        try:
            while time.time() < end:
                line = proc.stdout.readline()
                if not line:
                    break
                seen += 1
                if pat and not pat.search(line):
                    continue
                f.write(line); n += 1
        finally:
            timer.cancel()
            proc.terminate()
    if not seen:
        dest.unlink()
        what = "an Android device connected" if a.platform == "android" else "a simulator booted"
        sys.exit(f"  ✗ no log lines received. Is {what}?")
    print(f"  ✓ {n} lines → {dest}")


if __name__ == "__main__":
    main()
