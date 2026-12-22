"""Command line interface.

Examples:
  token-tax sample
  token-tax sample --tokenizer cl100k_base --price 5.00
  token-tax sample --chart chart.html
  token-tax sample --json
  token-tax sample --csv > sample.csv
  token-tax count "your text here" --language Hindi
  echo "your text" | token-tax count -
  token-tax count "your text" --json
  token-tax compare "your text here"
  token-tax compare --sample
"""

import argparse
import csv
import io
import json
import math
import sys
from dataclasses import asdict

from .chart import render_chart
from .core import (
    TOKENIZERS,
    analyse,
    compare_tokenizers,
    count_tokens,
    estimate_cost,
    register_hf_tokenizer,
    word_count,
)
from .samples import SAMPLES, SAMPLE_SOURCE

ROW_FIELDS = [
    "language", "code", "script", "words", "tokens",
    "tokens_per_word", "ratio_vs_english", "cost_usd",
]


def _print_table(rows, tokenizer, price):
    header = ("Language", "Words", "Tokens", "Tok/word", "vs English", "Est. cost")
    lines = ["%-20s %6s %7s %9s %11s %11s" % header, "-" * 72]
    for row in rows:
        lines.append(
            "%-20s %6d %7d %9.2f %10.2fx %11s"
            % (row.language, row.words, row.tokens, row.tokens_per_word,
               row.ratio_vs_english, "$%.6f" % row.cost_usd)
        )
    lines.append("")
    lines.append(
        "Tokenizer: %s. Cost estimate at $%.2f per 1M tokens, "
        "for this sample text only." % (tokenizer, price)
    )
    print("\n".join(lines))


def _rows_json(rows, tokenizer, price):
    return json.dumps(
        {"tokenizer": tokenizer, "price_per_million_usd": price,
         "source": SAMPLE_SOURCE, "rows": [asdict(r) for r in rows]},
        ensure_ascii=False, indent=2)


def _rows_csv(rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=ROW_FIELDS)
    writer.writeheader()
    for row in rows:
        writer.writerow(asdict(row))
    return buf.getvalue().rstrip("\n")


def cmd_sample(args):
    rows = analyse(SAMPLES, tokenizer=args.tokenizer, price_per_million=args.price)
    if args.chart:
        try:
            with open(args.chart, "w", encoding="utf-8") as fh:
                fh.write(render_chart(rows, args.tokenizer, args.price))
        except OSError as exc:
            print("Could not write chart to %s: %s"
                  % (args.chart, exc.strerror or exc), file=sys.stderr)
            return 2
    if args.json:
        print(_rows_json(rows, args.tokenizer, args.price))
    elif args.csv:
        print(_rows_csv(rows))
    else:
        print("Same meaning, %d languages." % len(rows))
        print(SAMPLE_SOURCE)
        print()
        _print_table(rows, args.tokenizer, args.price)
    if args.chart and not (args.json or args.csv):
        print("\nChart written to %s" % args.chart)
    return 0


def _read_text(args):
    return sys.stdin.read().strip() if args.text == "-" else args.text


def cmd_count(args):
    text = _read_text(args)
    if not text.strip():
        print("No text given.", file=sys.stderr)
        return 2
    tokens = count_tokens(text, args.tokenizer)
    words = word_count(text)
    label = args.language or "text"
    cost = estimate_cost(tokens, args.price)
    if args.json:
        print(json.dumps(
            {"language": label, "tokenizer": args.tokenizer, "words": words,
             "tokens": tokens,
             "tokens_per_word": tokens / words if words else 0.0,
             "price_per_million_usd": args.price,
             "estimated_cost_usd": cost},
            ensure_ascii=False, indent=2))
    elif args.csv:
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["language", "tokenizer", "words", "tokens",
                         "tokens_per_word", "price_per_million_usd",
                         "estimated_cost_usd"])
        writer.writerow([label, args.tokenizer, words, tokens,
                         tokens / words if words else 0.0, args.price, cost])
        print(buf.getvalue().rstrip("\n"))
    else:
        print("Language: %s" % label)
        print("Tokenizer: %s" % args.tokenizer)
        print("Words: %d" % words)
        print("Tokens: %d" % tokens)
        if words:
            print("Tokens per word: %.2f" % (tokens / words))
        print("Estimated cost at $%.2f per 1M tokens: $%.6f"
              % (args.price, cost))
    return 0


def cmd_compare(args):
    if args.sample:
        results = {}
        for name in list(TOKENIZERS):
            rows = analyse(SAMPLES, tokenizer=name,
                           price_per_million=args.price)
            results[name] = [asdict(r) for r in rows]
        if args.json:
            print(json.dumps(
                {"price_per_million_usd": args.price, "tokenizers": results},
                ensure_ascii=False, indent=2))
        elif args.csv:
            buf = io.StringIO()
            writer = csv.writer(buf)
            writer.writerow(["tokenizer"] + ROW_FIELDS)
            for name, rows in results.items():
                for row in rows:
                    writer.writerow([name] + [row[f] for f in ROW_FIELDS])
            print(buf.getvalue().rstrip("\n"))
        else:
            names = list(results)
            print("%-20s" % "Language" + "".join("%22s" % n for n in names))
            print("-" * (20 + 22 * len(names)))
            for i, sample in enumerate(SAMPLES):
                cells = "".join(
                    "%22s" % ("%d tok (%.2fx)" % (
                        results[n][i]["tokens"],
                        results[n][i]["ratio_vs_english"]))
                    for n in names)
                print("%-20s%s" % (sample["language"], cells))
            print("\nSame UDHR Article 1 text in every row. "
                  "Ratio is against English on the same tokenizer.")
        return 0
    text = _read_text(args)
    if not text.strip():
        print("No text given.", file=sys.stderr)
        return 2
    results = compare_tokenizers(text)
    words = word_count(text)
    if args.json:
        print(json.dumps({"words": words, "results": results},
                         ensure_ascii=False, indent=2))
    elif args.csv:
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["tokenizer", "tokens"])
        for r in results:
            writer.writerow([r["tokenizer"], r["tokens"]])
        print(buf.getvalue().rstrip("\n"))
    else:
        print("Words: %d" % words)
        for r in results:
            print("%-24s %d tokens" % (r["tokenizer"], r["tokens"]))
    return 0


def _price(value):
    try:
        price = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("price must be a number")
    if not math.isfinite(price) or price < 0:
        raise argparse.ArgumentTypeError(
            "price must be a finite number, zero or more")
    return price


def build_parser():
    parser = argparse.ArgumentParser(
        prog="token-tax",
        description="Measure how many more tokens Indian languages cost "
        "than English on real tokenizers.")
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p):
        p.add_argument("--tokenizer", default="o200k_base",
                       choices=sorted(TOKENIZERS),
                       help="tokenizer to count with (default: o200k_base)")
        p.add_argument("--price", type=_price, default=2.50,
                       help="price in USD per 1M tokens for cost estimates "
                       "(default: 2.50)")
        p.add_argument("--hf-model", default=None, metavar="MODEL",
                       help="register a Hugging Face tokenizer by model id "
                       "and count with it (needs the hf extra)")

    def formats(p):
        group = p.add_mutually_exclusive_group()
        group.add_argument("--json", action="store_true",
                           help="print machine-readable JSON")
        group.add_argument("--csv", action="store_true", help="print CSV")

    sample = sub.add_parser(
        "sample", help="compare the built-in UDHR Article 1 samples")
    common(sample)
    formats(sample)
    sample.add_argument("--chart", metavar="FILE",
                        help="also write a single-file HTML bar chart to FILE")
    sample.set_defaults(func=cmd_sample)

    count = sub.add_parser("count", help="count tokens in your own text")
    count.add_argument("text", help="text to count, or - to read from stdin")
    count.add_argument("--language", default=None,
                       help="label for the language, for display")
    common(count)
    formats(count)
    count.set_defaults(func=cmd_count)

    compare = sub.add_parser(
        "compare",
        help="count the same text with every tokenizer side by side")
    compare.add_argument("text", nargs="?", default=None,
                         help="text to count, or - to read from stdin")
    compare.add_argument("--sample", action="store_true",
                         help="compare the built-in samples across "
                         "tokenizers instead")
    compare.add_argument("--price", type=_price, default=2.50,
                         help="price in USD per 1M tokens (default: 2.50)")
    compare.add_argument("--hf-model", default=None, metavar="MODEL",
                         help="also register a Hugging Face tokenizer")
    formats(compare)
    compare.set_defaults(func=cmd_compare)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "hf_model", None):
        try:
            name = register_hf_tokenizer(args.hf_model)
        except Exception as exc:
            print("Could not load Hugging Face tokenizer %s: %s"
                  % (args.hf_model, exc), file=sys.stderr)
            return 2
        if args.command in ("sample", "count"):
            args.tokenizer = name
    if args.command == "compare" and not args.sample and args.text is None:
        parser.error("compare needs text, or --sample")
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
