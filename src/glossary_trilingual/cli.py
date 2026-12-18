
import json, sys
from .core import analyze, chart, demo
from .server import serve

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    lang, rest, i = "en", [], 0
    while i < len(argv):
        if argv[i] == "--lang" and i + 1 < len(argv):
            lang = argv[i + 1]; i += 2
        else:
            rest.append(argv[i]); i += 1
    if lang not in ("en", "pt", "es"):
        print("--lang en|pt|es", file=sys.stderr); return 2
    cmd = rest[0] if rest else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1698 1.0.0")
        elif cmd == "demo":
            print(json.dumps(demo(), ensure_ascii=False, indent=2))
        elif cmd == "lookup":
            path = rest[1] if len(rest) > 1 else "exemplo/terms.json"
            with open(path, encoding="utf-8") as f:
                print(json.dumps(analyze(json.load(f)), ensure_ascii=False, indent=2))
        elif cmd == "grafico":
            if len(rest) > 1:
                with open(rest[1], "w", encoding="utf-8") as f: f.write(chart())
            else:
                sys.stdout.write(chart())
        elif cmd == "serve":
            serve()
        else:
            print("usage: ara1698 [demo|lookup <file>|grafico [path]|serve|--version] [--lang en|pt|es]", file=sys.stderr); return 2
    except Exception as e:
        print("error:", e, file=sys.stderr); return 1
    return 0
