"""CLI: demo | guide <file.json> | grafico [path] | serve | --version."""
import argparse
import json
import sys

from .core import PORT, VERSION, demo, grafico_svg, guide
from .server import serve

LABELS = {
    "en": {"score": "Readiness", "seedlings": "Seedlings (estimate)",
           "steps": "Trail steps", "risks": "Risk alerts"},
    "pt": {"score": "Prontidão", "seedlings": "Mudas (estimativa)",
           "steps": "Passos da trilha", "risks": "Alertas de risco"},
    "es": {"score": "Preparación", "seedlings": "Plantones (estimación)",
           "steps": "Pasos del sendero", "risks": "Alertas de riesgo"},
}


def _summary(result, lang):
    lab = LABELS[lang]
    print(f"{lab['score']}: {result['readiness_score']}/100")
    print(f"{lab['seedlings']}: {result['seedlings_estimate']} "
          f"({result['density_per_ha']}/ha, "
          f"{result['spacing_m']['row']}x{result['spacing_m']['plant']} m)")
    print(f"{lab['steps']}: {len(result['trail'])} "
          f"({result['total_effort_days']} days)")
    print(f"{lab['risks']}: " + ", ".join(
        f"{r['id']} [{r['level']}]" for r in result["risks"]))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ara1006", description="Forest Guide")
    parser.add_argument("--version", action="store_true")
    sub = parser.add_subparsers(dest="cmd")
    for name in ("demo", "guide"):
        p = sub.add_parser(name)
        if name == "guide":
            p.add_argument("file")
        p.add_argument("--lang", choices=("en", "pt", "es"), default="en")
        p.add_argument("--json", action="store_true")
    p = sub.add_parser("grafico")
    p.add_argument("path", nargs="?", default="assets/grafico.svg")
    p = sub.add_parser("serve")
    p.add_argument("--port", type=int, default=PORT)
    args = parser.parse_args(argv)

    if args.version:
        print(f"ara1006 {VERSION}")
        return 0
    try:
        if args.cmd == "demo":
            d = demo()
            if args.json:
                print(json.dumps(d, ensure_ascii=False, indent=2))
            else:
                _summary(d["result"], args.lang)
        elif args.cmd == "guide":
            with open(args.file, encoding="utf-8") as fh:
                result = guide(json.load(fh))
            if args.json:
                print(json.dumps(result, ensure_ascii=False, indent=2))
            else:
                _summary(result, args.lang)
        elif args.cmd == "grafico":
            with open(args.path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(grafico_svg())
            print(args.path)
        elif args.cmd == "serve":
            serve(args.port)
        else:
            parser.print_help()
            return 2
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
