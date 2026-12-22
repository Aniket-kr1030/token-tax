"""Single-file HTML bar chart. Inline CSS only, no external assets,
sized for a clean screenshot."""

import html
import json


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
            '<div class="row" data-tokens="%d" data-language="%s">'
            '<div class="label">%s</div>'
            '<div class="track"><div class="%s" style="width:%.1f%%"></div></div>'
            '<div class="value">%d tokens &middot; %.2fx</div>'
            "</div>"
            % (
                row.tokens,
                html.escape(row.language, quote=True),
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
  .controls { margin: 0 0 18px; display: flex; gap: 8px; flex-wrap: wrap; }
  .controls button { background: #232833; color: #cfd6e4; border: 1px solid #333b4d;
    border-radius: 999px; padding: 6px 14px; font-size: 13px; cursor: pointer; }
  .controls button:hover { background: #2b3242; }
</style>
</head>
<body>
<div class="card">
  <h1>The Indic token tax</h1>
  <p class="sub">Same sentence, %d languages. Article 1 of the Universal
  Declaration of Human Rights, counted with the %s tokenizer.
  More tokens means more cost and less room in the context window.</p>
  <div class="controls">
    <button type="button" id="sort-asc">Fewest tokens first</button>
    <button type="button" id="sort-desc">Most tokens first</button>
    <button type="button" id="sort-alpha">A to Z</button>
    <button type="button" id="copy-table">Copy as Markdown table</button>
  </div>
  <div id="rows">
  %s
  </div>
  <p class="foot">Day 1 of bullying GPUs into doing useful work.
  Counts measured with token-tax. Cost estimates use $%.2f per 1M tokens.
  Tokenizers differ by model, so treat this as a comparison, not a bill.</p>
</div>
<script>
(function () {
  var box = document.getElementById("rows");
  function sortRows(key, dir) {
    var rows = Array.prototype.slice.call(box.children);
    rows.sort(function (a, b) {
      var x = a.getAttribute(key), y = b.getAttribute(key);
      if (key === "data-tokens") { x = +x; y = +y; }
      return (x < y ? -1 : x > y ? 1 : 0) * dir;
    });
    rows.forEach(function (r) { box.appendChild(r); });
  }
  document.getElementById("sort-asc").onclick =
    function () { sortRows("data-tokens", 1); };
  document.getElementById("sort-desc").onclick =
    function () { sortRows("data-tokens", -1); };
  document.getElementById("sort-alpha").onclick =
    function () { sortRows("data-language", 1); };
  document.getElementById("copy-table").onclick = function () {
    var lines = ["| Language | Tokens | vs English |", "| --- | ---: | ---: |"];
    Array.prototype.forEach.call(box.children, function (r) {
      var v = r.querySelector(".value").textContent;
      lines.push("| " + r.getAttribute("data-language") + " | " +
        r.getAttribute("data-tokens") + " | " + v.split("\u00b7")[1].trim() + " |");
    });
    var btn = this;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(lines.join("\n")).then(
        function () { btn.textContent = "Copied"; },
        function () { btn.textContent = "Copy failed"; });
    } else {
      btn.textContent = "Copy not available";
    }
  };
})();
</script>
</body>
</html>
""" % (
        len(rows),
        html.escape(tokenizer),
        "\n  ".join(bars),
        price_per_million,
    )


def render_demo(data):
    """Static interactive demo page. data maps tokenizer name to a list
    of benchmark result dicts (see core.benchmark). Single file, inline
    CSS and JS, no external assets, works offline and on GitHub Pages.
    Visitors pick a tokenizer and a language to highlight."""
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>token-tax: the Indic token tax, measured</title>
<style>
  body { margin: 0; background: #0f1115; color: #f2f4f8;
         font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }
  .card { max-width: 920px; margin: 32px auto; padding: 36px 40px;
          background: #171a21; border-radius: 16px; }
  h1 { font-size: 30px; margin: 0 0 6px; }
  .sub { color: #a7b0c0; font-size: 15px; line-height: 1.55; }
  .controls { display: flex; gap: 10px; flex-wrap: wrap; margin: 20px 0; }
  select { background: #232833; color: #f2f4f8; border: 1px solid #333b4d;
           border-radius: 8px; padding: 8px 12px; font-size: 14px; }
  .row { display: flex; align-items: center; gap: 14px; margin: 9px 0;
         opacity: .45; }
  .row.on { opacity: 1; }
  .label { width: 175px; text-align: right; font-size: 15px; }
  .track { flex: 1; background: #232833; border-radius: 6px; height: 26px; }
  .bar { height: 26px; border-radius: 6px; background: #f59e0b;
         transition: width .35s ease; }
  .bar.english { background: #38bdf8; }
  .value { width: 170px; font-size: 14px; color: #cfd6e4;
           font-variant-numeric: tabular-nums; }
  .headline { font-size: 19px; margin: 18px 0 4px; }
  .headline b { color: #f59e0b; }
  .foot { color: #7c8698; font-size: 13px; margin-top: 26px; line-height: 1.65; }
  a { color: #38bdf8; }
</style>
</head>
<body>
<div class="card">
  <h1>The Indic token tax</h1>
  <p class="sub">Same meaning, fourteen languages. UDHR Articles 1 and 2
  counted with real tokenizers. Pick a tokenizer, then your language.
  Odia and romanised Hindi have Article 1 only in the source text, so
  their aggregate is Article 1 alone.</p>
  <div class="controls">
    <label>Tokenizer <select id="tokenizer"></select></label>
    <label>Language <select id="language"></select></label>
    <label>Context window
      <select id="context">
        <option value="32000">32k</option>
        <option value="128000" selected>128k</option>
        <option value="200000">200k</option>
        <option value="1000000">1M</option>
      </select>
    </label>
  </div>
  <p class="headline" id="headline"></p>
  <p class="sub" id="budget"></p>
  <div id="rows"></div>
  <p class="foot">Day 1 of bullying GPUs into doing useful work. Counts
  measured with <a href="https://github.com/Aniket-kr1030/token-tax">token-tax</a>,
  open source. Tokenizer counts are not model quality. Budget figures are
  estimates from the measured ratio.</p>
</div>
<script>
var DATA = __PAYLOAD__;
var tokSel = document.getElementById("tokenizer");
var langSel = document.getElementById("language");
var ctxSel = document.getElementById("context");
Object.keys(DATA).forEach(function (name) {
  var o = document.createElement("option");
  o.value = name; o.textContent = name; tokSel.appendChild(o);
});
function languages() {
  return DATA[tokSel.value].slice().sort(function (a, b) {
    return a.aggregate_ratio_vs_english - b.aggregate_ratio_vs_english;
  });
}
function fillLanguages(keep) {
  langSel.innerHTML = "";
  languages().forEach(function (r) {
    var o = document.createElement("option");
    o.value = r.code; o.textContent = r.language; langSel.appendChild(o);
  });
  langSel.value = keep && DATA[tokSel.value].some(function (r) {
    return r.code === keep;
  }) ? keep : "or";
}
function render() {
  var rows = languages();
  var max = Math.max.apply(null, rows.map(function (r) {
    return r.aggregate_ratio_vs_english;
  }));
  var picked = rows.filter(function (r) {
    return r.code === langSel.value;
  })[0];
  document.getElementById("headline").innerHTML =
    picked.language + " pays <b>" +
    picked.aggregate_ratio_vs_english.toFixed(2) +
    "x</b> the English token count on " + tokSel.value + ".";
  var ctx = +ctxSel.value;
  var englishWords = Math.round(ctx * 30 / 33);
  var langWords = Math.round(englishWords /
    picked.aggregate_ratio_vs_english);
  document.getElementById("budget").textContent =
    "Estimate: a " + ctx.toLocaleString() + " token window holds about " +
    englishWords.toLocaleString() + " English words, or about " +
    langWords.toLocaleString() + " " + picked.language + " words.";
  var box = document.getElementById("rows");
  box.innerHTML = "";
  rows.forEach(function (r) {
    var div = document.createElement("div");
    div.className = "row" + (r.code === picked.code ||
      r.code === "en" ? " on" : "");
    var width = Math.max(2, 100 * r.aggregate_ratio_vs_english / max);
    div.innerHTML = '<div class="label"></div>' +
      '<div class="track"><div class="bar' +
      (r.code === "en" ? " english" : "") +
      '" style="width:' + width + '%"></div></div>' +
      '<div class="value">' + r.aggregate_tokens + " tokens \\u00b7 " +
      r.aggregate_ratio_vs_english.toFixed(2) + "x</div>";
    div.querySelector(".label").textContent = r.language;
    box.appendChild(div);
  });
}
tokSel.onchange = function () { fillLanguages(langSel.value); render(); };
langSel.onchange = render;
ctxSel.onchange = render;
fillLanguages("or");
render();
</script>
</body>
</html>
""".replace("__PAYLOAD__", payload)
