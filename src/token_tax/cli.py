"""Command line interface.

Examples:
  token-tax sample
  token-tax sample --tokenizer cl100k_base --price 5.00
  token-tax sample --chart chart.html
  token-tax count "your text here" --language Hindi
  echo "your text" | token-tax count -
"""

import argparse
import math
import sys

from .chart import render_chart
from .core import TOKENIZERS, analyse, count_tokens, estimate_cost, word_count
from .samples import SAMPLES, SAMPLE_SOURCE


def _print_table(rows, tokenizer, price):
    header = ("Language", "Words", "Tokens", "Tok/word", "vs English", "Est. cost")
    lines = [
        "%-20s %6s %7s %9s %11s %11s" % header,
        "-" * 72,
    ]
    for row in rows:
        lines.append(
            "%-20s %6d %7d %9.2f %10.2fx %11s"
            % (
                row.language,
                row.words,
                row.tokens,
                row.tokens_per_word,
                row.ratio_vs_english,
                "$%.6f" % row.cost_usd,
            )
        )
    lines.append("")
    lines.append(
        "Tokenizer: %s. Cost estimate at $%.2f per 1M tokens, "
        "for this sample text only." % (tokenizer, price)
    )
    print("\n".join(lines))


def cmd_sample(args):
    rows = analyse(SAMPLES, tokenizer=args.tokenizer, price_per_million=args.price)
    print("Same meaning, ten languages.")
    print(SAMPLE_SOURCE)
    print()
    if args.chart:
        try:
            with open(args.chart, "w", encoding="utf-8") as fh:
                fh.write(render_chart(rows, args.tokenizer, args.price))
        except OSError as exc:
            print(
                "Could not write chart to %s: %s" % (args.chart, exc.strerror or exc),
                file=sys.stderr,
            )
            return 2
    _print_table(rows, args.tokenizer, args.price)
    if args.chart:
        print("\nChart written to %s" % args.chart)
    return 0


def cmd_count(args):
    if args.text == "-":
        text = sys.stdin.read().strip()
    else:
        text = args.text
    if not text.strip():
        print("No text given.", file=sys.stderr)
        return 2
    tokens = count_tokens(text, args.tokenizer)
    words = word_count(text)
    label = args.language or "text"
    print("Language: %s" % label)
    print("Tokenizer: %s" % args.tokenizer)
    print("Words: %d" % words)
    print("Tokens: %d" % tokens)
    if words:
        print("Tokens per word: %.2f" % (tokens / words))
    print(
        "Estimated cost at $%.2f per 1M tokens: $%.6f"
        % (args.price, estimate_cost(tokens, args.price))
    )
    return 0


def _price(value):
    try:
        price = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("price must be a number")
    if not math.isfinite(price) or price < 0:
        raise argparse.ArgumentTypeError(
            "price must be a finite number, zero or more"
        )
    return price


def build_parser():
    parser = argparse.ArgumentParser(
        prog="token-tax",
        description="Measure how many more tokens Indian languages cost "
        "than English on real tokenizers.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p):
        p.add_argument(
            "--tokenizer",
            default="o200k_base",
            choices=sorted(TOKENIZERS),
            help="tokenizer to count with (default: o200k_base)",
        )
        p.add_argument(
            "--price",
            type=_price,
            default=2.50,
            help="price in USD per 1M tokens for cost estimates "
            "(default: 2.50)",
        )

    sample = sub.add_parser(
        "sample", help="compare the built-in UDHR Article 1 samples"
    )
    common(sample)
    sample.add_argument(
        "--chart",
        metavar="FILE",
        help="also write a single-file HTML bar chart to FILE",
    )
    sample.set_defaults(func=cmd_sample)

    count = sub.add_parser("count", help="count tokens in your own text")
    count.add_argument("text", help="text to count, or - to read from stdin")
    count.add_argument(
        "--language", default=None, help="label for the language, for display"
    )
    common(count)
    count.set_defaults(func=cmd_count)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
