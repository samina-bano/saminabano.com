"""Tells whether what is published in the editor differs from what the live site was built from.
The scheduled check runs this, and asks for a new build only when the answer is yes.
"""
import json, os, pathlib, sys, time, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import editor
from settings import DOMAIN


def answer(changed, why):
    print(why)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f: f.write(f"changed={'true' if changed else 'false'}\n")


def main():
    try: now = editor.stamp(editor.fetch())
    except SystemExit as stop: return answer(False, f"The editor could not be read this time. {stop} Trying again at the next check.")
    try:
        ask = urllib.request.Request(f"{DOMAIN}build.json?t={int(time.time())}", headers={"User-Agent": "saminabano.com site builder"})
        with urllib.request.urlopen(ask, timeout=30) as r: live = json.loads(r.read()).get("content")
    except Exception: live = None
    if now == live: answer(False, "The live site already shows what is published in the editor.")
    else: answer(True, "The editor has changes that the live site does not show yet. Asking for a new build.")


if __name__ == "__main__":
    main()
