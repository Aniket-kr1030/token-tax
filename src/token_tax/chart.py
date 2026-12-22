"""Single-file HTML bar chart. Inline CSS only, no external assets,
sized for a clean screenshot."""

import html


def render_chart(rows, tokenizer="o200k_base", price_per_million=2.50):
    if not rows:
        raise ValueError("cannot render a chart with no rows")
    ordered = sorted(rows, key=lambda r: r.tokens)
    max_tokens = max(r.tokens for r in ordered) or 1
    bars = []
    for row in ordered:
        width = max(2.0, 100.0 * row.tokens / max_tokens)
        css_class = "bar english" if row.code == "en" else "bar"
        bars.append(
            '<div class="row">'
            '<div class="label">%s</div>'
            '<div class="track"><div class="%s" style="width:%.1f%%"></div></div>'
            '<div class="value">%d tokens &middot; %.2fx</div>'
            "</div>"
            % (
                html.escape(row.language),
                css_class,
                width,
                row.tokens,
                row.ratio_vs_english,
            )
        )
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The Indic token tax</title>
<style>
  body { margin: 0; background: #0f1115; color: #f2f4f8;
         font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }
  .card { max-width: 880px; margin: 40px auto; padding: 40px 44px;
          background: #171a21; border-radius: 16px; }
  h1 { font-size: 30px; margin: 0 0 6px; }
  .sub { color: #a7b0c0; font-size: 15px; margin: 0 0 28px; line-height: 1.5; }
  .row { display: flex; align-items: center; gap: 14px; margin: 10px 0; }
  .label { width: 170px; text-align: right; font-size: 15px; }
  .track { flex: 1; background: #232833; border-radius: 6px; height: 26px; }
  .bar { height: 26px; border-radius: 6px; background: #f59e0b; }
  .bar.english { background: #38bdf8; }
  .value { width: 150px; font-size: 14px; color: #cfd6e4;
           font-variant-numeric: tabular-nums; }
  .foot { color: #7c8698; font-size: 13px; margin-top: 28px; line-height: 1.6; }
</style>
</head>
<body>
<div class="card">
  <h1>The Indic token tax</h1>
  <p class="sub">Same sentence, ten languages. Article 1 of the Universal
  Declaration of Human Rights, counted with the %s tokenizer.
  More tokens means more cost and less room in the context window.</p>
  %s
  <p class="foot">Day 1 of bullying GPUs into doing useful work.
  Counts measured with token-tax. Cost estimates use $%.2f per 1M tokens.
  Tokenizers differ by model, so treat this as a comparison, not a bill.</p>
</div>
</body>
</html>
""" % (
        html.escape(tokenizer),
        "\n  ".join(bars),
        price_per_million,
    )
