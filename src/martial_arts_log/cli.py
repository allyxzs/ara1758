import argparse, json, sys
from .core import analyze, chart_svg, demo_input
from .server import serve

def show(r):
    print("ARA 1758 Martial Arts Training Log | " + " | ".join(f"{m['k']}={m['v']}" for m in r["metrics"]))
    for i, row in enumerate(r["rows"], 1):
        print(f"{i:2d}. {row['k']:<28} {row['v']}")
    for note in r["notes"]:
        print("note:", note)

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1758 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1758")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "log", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_input())); return 0
    if a.cmd == "log":
        if not a.arg:
            print("usage: ara1758 log exemplo/training.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            show(analyze(json.load(f)))
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
