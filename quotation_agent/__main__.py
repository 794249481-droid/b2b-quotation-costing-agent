import argparse
import json
from pathlib import Path

from .core import calculate_quote, render_csv, render_json, render_markdown


def main():
    parser = argparse.ArgumentParser(description="Calculate a transparent B2B quotation")
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--format", choices=["md", "json", "csv"], default="md")
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    result = calculate_quote(data)
    rendered = render_markdown(result) if args.format == "md" else render_json(result) if args.format == "json" else render_csv(result)
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered)


if __name__ == "__main__":
    main()

