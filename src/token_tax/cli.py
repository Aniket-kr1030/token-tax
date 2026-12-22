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
  token-tax benchmark
  token-tax files notes.md docs/
  token-tax budget --language Odia --context 128000
"""

import argparse
import csv
import io
import json
import math
import os
import sys
from dataclasses import asdict

from .chart import render_chart
from .core import (
    TOKENIZERS,
    analyse,
    benchmark,
    budget,
    compare_tokenizers,
    count_directory,
    count_text_file,
    count_tokens,
    estimate_cost,
    register_hf_tokenizer,
    word_count,
)
from .samples import ARTICLE2_SOURCE, SAMPLE_SETS, SAMPLE_SOURCE, SAMPLES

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
    if args.text != "-":
        return args.text
    text = sys.stdin.read()
    # Drop only the single trailing newline a pipe or echo adds, so
    # stdin counts match passing the same text as an argument.
    if text.endswith("\r\n"):
        text = text[:-2]
    elif text.endswith("\n"):
        text = text[:-1]
    return text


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


def cmd_benchmark(args):
    results = benchmark(SAMPLE_SETS, tokenizer=args.tokenizer,
                        price_per_million=args.price)
    if args.json:
        print(json.dumps(
            {"tokenizer": args.tokenizer,
             "price_per_million_usd": args.price,
             "sources": {"article1": SAMPLE_SOURCE,
                         "article2": ARTICLE2_SOURCE},
             "rows": results},
            ensure_ascii=False, indent=2))
        return 0
    if args.csv:
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["language", "code", "script", "article1_tokens",
                         "article1_ratio", "article2_tokens",
                         "article2_ratio", "aggregate_tokens",
                         "aggregate_ratio", "sets_present"])
        for r in results:
            a1, a2 = r["sets"].get("article1"), r["sets"].get("article2")
            writer.writerow([
                r["language"], r["code"], r["script"],
                a1["tokens"] if a1 else "", 
                ("%.4f" % a1["ratio_vs_english"]) if a1 else "",
                a2["tokens"] if a2 else "",
                ("%.4f" % a2["ratio_vs_english"]) if a2 else "",
                r["aggregate_tokens"],
                "%.4f" % r["aggregate_ratio_vs_english"],
                r["sets_present"]])
        print(buf.getvalue().rstrip("\n"))
        return 0
    print("UDHR Articles 1 and 2, same meaning in every row.")
    print("Odia and romanised Hindi have Article 1 only in the source,")
    print("so their aggregate is Article 1 alone. Malayalam Article 2 is")
    print("marked unaligned in the source. See README for sources.")
    print()
    print("%-20s %14s %14s %14s" % ("Language", "Article 1", "Article 2",
                                    "Aggregate"))
    print("-" * 66)
    for r in sorted(results, key=lambda r: r["aggregate_ratio_vs_english"]):
        cells = []
        for name in ("article1", "article2"):
            cell = r["sets"].get(name)
            cells.append("%d (%.2fx)" % (cell["tokens"],
                                         cell["ratio_vs_english"])
                         if cell else "n/a")
        print("%-20s %14s %14s %14s" % (
            r["language"], cells[0], cells[1],
            "%d (%.2fx)" % (r["aggregate_tokens"],
                            r["aggregate_ratio_vs_english"])))
    print("\nTokenizer: %s. Aggregate ratio sums tokens over the "
          "articles present, against English over the same articles."
          % args.tokenizer)
    return 0


def cmd_files(args):

    rows = []
    skipped = []
    for target in args.paths:
        try:
            if os.path.isdir(target):
                result = count_directory(target, args.tokenizer, args.price,
                                         extensions=args.ext)
                rows.extend(result["files"])
                skipped.extend(result["skipped"])
            elif os.path.isfile(target):
                rows.append(count_text_file(target, args.tokenizer,
                                            args.price))
            else:
                print("No such file or directory: %s" % target,
                      file=sys.stderr)
                return 2
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            print("Could not count %s: %s" % (target, exc), file=sys.stderr)
            return 2
    totals = {
        "total_files": len(rows),
        "total_words": sum(r["words"] for r in rows),
        "total_tokens": sum(r["tokens"] for r in rows),
        "total_estimated_cost_usd": sum(r["estimated_cost_usd"]
                                        for r in rows),
    }
    if args.json:
        print(json.dumps(
            {"tokenizer": args.tokenizer,
             "price_per_million_usd": args.price,
             "files": rows, "skipped": skipped, **totals},
            ensure_ascii=False, indent=2))
        return 0
    if args.csv:
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["path", "characters", "words", "tokens",
                         "tokens_per_word", "estimated_cost_usd"])
        for r in rows:
            writer.writerow([r["path"], r["characters"], r["words"],
                             r["tokens"], "%.4f" % r["tokens_per_word"],
                             "%.6f" % r["estimated_cost_usd"]])
        print(buf.getvalue().rstrip("\n"))
        return 0
    for r in rows:
        print("%8d tokens  %8d words  %s"
              % (r["tokens"], r["words"], r["path"]))
    for item in skipped:
        print("skipped (not UTF-8 text): %s" % item["path"],
              file=sys.stderr)
    print("-" * 60)
    print("%d files, %d words, %d tokens. Estimated cost at $%.2f "
          "per 1M tokens: $%.6f"
          % (totals["total_files"], totals["total_words"],
             totals["total_tokens"], args.price,
             totals["total_estimated_cost_usd"]))
    return 0


def cmd_budget(args):
    results = benchmark(SAMPLE_SETS, tokenizer=args.tokenizer,
                        price_per_million=args.price)
    match = next((r for r in results
                  if r["language"].lower() == args.language.lower()
                  or r["code"].lower() == args.language.lower()), None)
    if match is None:
        print("Unknown language %r. Available: %s"
              % (args.language,
                 ", ".join(r["language"] for r in results)),
              file=sys.stderr)
        return 2
    ratio = match["aggregate_ratio_vs_english"]
    result = budget(args.context, ratio)
    result.update({"language": match["language"], "code": match["code"],
                   "tokenizer": args.tokenizer,
                   "based_on_sets": match["sets_present"],
                   "estimate": True})
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    print("Estimate only, from the measured UDHR benchmark ratio.")
    print("Language: %s (%.2fx English on %s, %d article%s)"
          % (match["language"], ratio, args.tokenizer,
             match["sets_present"],
             "" if match["sets_present"] == 1 else "s"))
    print("Context window: %d tokens" % args.context)
    print("English text that fits: about %s words"
          % format(round(result["approx_english_words"]), ","))
    print("%s text that fits: about %s words"
          % (match["language"],
             format(round(result["approx_language_words"]), ",")))
    print("That is about %.0f%% of the English room, or %s "
          "English-equivalent tokens."
          % (100 * result["share_of_english_room"],
             format(round(result["english_equivalent_tokens"]), ",")))
    return 0


def _price(value):
    try:
        price = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("price must be a number") from None
    if not math.isfinite(price) or price < 0:
        raise argparse.ArgumentTypeError(
            "price must be a finite number, zero or more")
    return price


def _positive_int(value):
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a whole number") from None
    if number <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def build_parser():
    parser = argparse.ArgumentParser(
        prog="token-tax",
        description="Measure how many more tokens Indian languages cost "
        "than English on real tokenizers.")
    from . import __version__

    parser.add_argument("--version", action="version",
                        version="token-tax %s" % __version__)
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

    bench = sub.add_parser(
        "benchmark",
        help="UDHR Articles 1 and 2 ratios, per article and aggregate")
    common(bench)
    formats(bench)
    bench.set_defaults(func=cmd_benchmark)

    files = sub.add_parser(
        "files", help="count tokens in text files and directories")
    files.add_argument("paths", nargs="+",
                       help="files and/or directories to count")
    files.add_argument("--ext", action="append", default=None,
                       metavar="EXT",
                       help="only count files with this extension in "
                       "directories, repeatable, e.g. --ext .md")
    common(files)
    formats(files)
    files.set_defaults(func=cmd_files)

    bud = sub.add_parser(
        "budget",
        help="estimate how much text fits a context window by language")
    bud.add_argument("--language", required=True,
                     help="language name or code, e.g. Odia or or")
    bud.add_argument("--context", type=_positive_int, default=128000,
                     help="context window in tokens (default: 128000)")
    common(bud)
    bud.add_argument("--json", action="store_true",
                     help="print machine-readable JSON")
    bud.set_defaults(func=cmd_budget)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "hf_model", None):
        try:
            name = register_hf_tokenizer(args.hf_model)
        except Exception as exc:  # any loader failure is a user error here
            print("Could not load Hugging Face tokenizer %s: %s"
                  % (args.hf_model, exc), file=sys.stderr)
            return 2
        if args.command in ("sample", "count", "benchmark", "files", "budget"):
            args.tokenizer = name
    if args.command == "compare" and not args.sample and args.text is None:
        parser.error("compare needs text, or --sample")
    try:
        return args.func(args)
    except ValueError as exc:
        print("Error: %s" % exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
