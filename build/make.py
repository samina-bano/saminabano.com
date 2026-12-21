"""Builds the website into a folder:  python build/make.py --out _site

It reads the lists, stories, figures and chart from the editor, lays them out with the fixed words and pictures kept here,
and writes ordinary files. If the editor cannot be read, or a whole section is empty there, it stops and writes nothing.
"""
import argparse, datetime, json, os, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import common, editor, page, split


def say(text):
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f: f.write(text + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="_site", help="the folder to write the website into")
    ap.add_argument("--content", help="a saved copy of the editor's content, to build without reading the editor")
    a = ap.parse_args()
    try:
        content = json.loads(pathlib.Path(a.content).read_text(encoding="utf-8")) if a.content else editor.fetch()
        lists, notes = editor.adapt(content)
        if common.SOURCE is None: common.SOURCE = editor.picture
        split.build(page.build(lists), a.out, lists["MOMENTS"])
    except SystemExit as stop:
        say(f"### Nothing was published\n\n{stop}"); raise SystemExit(1)
    built = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (pathlib.Path(a.out) / "build.json").write_text(json.dumps({"content": editor.stamp(content), "built": built, "commit": os.environ.get("GITHUB_SHA", "")}) + "\n", encoding="utf-8")
    count = lambda n, one, many=None: f"{n} {one if n == 1 else (many or one + 's')}"
    say("### The website was built from the editor\n\n" + ", ".join([
        count(len(lists["PAINT"]), "painting"), count(len(lists["ORDER"]), "moment") + " in My story", count(len(lists["LIB"]), "library entry", "library entries"),
        count(len(lists["PRESS"]), "press entry", "press entries"), count(len(lists["AWARDS"]), "fellowship or award", "fellowships and awards"),
        count(len(lists["MEMB"]), "committee or mentoring role", "committees and mentoring roles"), count(len(lists["STRIP"]), "first-screen credential"),
        count(len(lists["NUMS"]), "figure"), count(len(lists["TREND"]), "year") + " in the chart"]) + ".")
    if notes: say("\n**Worth a look**\n\n" + "\n".join(f"- {n}" for n in dict.fromkeys(notes)))


if __name__ == "__main__":
    main()
