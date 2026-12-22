"""Edge cases and claim checks: every number the README prints, every
input shape a user might paste, and clean failures instead of tracebacks.
"""

import io
import math
import subprocess
import sys

import pytest
import tiktoken

from token_tax.chart import render_chart
from token_tax.cli import main
from token_tax.core import (
    TOKENIZERS,
    analyse,
    count_tokens,
    estimate_cost,
    register_tokenizer,
)
from token_tax.samples import SAMPLES

# The exact table printed in README.md (o200k_base).
README_TABLE = {
    "en": (30, 33),
    "hi": (33, 54),
    "hi-Latn": (33, 65),
    "bn": (26, 56),
    "kn": (18, 57),
    "mr": (26, 64),
    "ml": (12, 73),
    "te": (13, 75),
    "ta": (21, 76),
    "or": (26, 168),
}

# cl100k_base token counts on the same text (README quotes the ratios).
CL100K_TOKENS = {
    "en": 33, "hi": 180, "hi-Latn": 69, "ta": 330, "te": 280,
    "bn": 213, "or": 425, "kn": 289, "ml": 322, "mr": 192,
}


def test_sample_has_all_fourteen_languages():
    codes = [s["code"] for s in SAMPLES]
    assert codes == ["en", "hi", "hi-Latn", "ta", "te", "bn", "or",
                     "kn", "ml", "mr", "pa", "gu", "ur", "as"]
    for sample in SAMPLES:
        assert sample["text"].strip()
        assert sample["language"] and sample["script"]


def test_readme_table_matches_measured_output():
    rows = {r.code: r for r in analyse(SAMPLES, tokenizer="o200k_base")}
    for code, (words, tokens) in README_TABLE.items():
        assert rows[code].words == words, code
        assert rows[code].tokens == tokens, code
        assert rows[code].tokens_per_word == pytest.approx(tokens / words, abs=0.005)
    # Headline ratios quoted in README and posts.
    assert rows["or"].ratio_vs_english == pytest.approx(5.09, abs=0.005)
    assert rows["ta"].ratio_vs_english == pytest.approx(2.30, abs=0.005)
    assert rows["hi"].ratio_vs_english == pytest.approx(1.64, abs=0.005)
    assert rows["hi-Latn"].ratio_vs_english == pytest.approx(1.97, abs=0.005)


def test_odia_is_highest_and_english_is_base():
    rows = analyse(SAMPLES)
    assert max(rows, key=lambda r: r.tokens).code == "or"
    assert min(rows, key=lambda r: r.tokens).code == "en"
    assert all(r.ratio_vs_english >= 1.0 for r in rows)


def test_cl100k_counts_and_ratios():
    rows = {r.code: r for r in analyse(SAMPLES, tokenizer="cl100k_base")}
    for code, tokens in CL100K_TOKENS.items():
        assert rows[code].tokens == tokens, code
    # README: Odia 12.88x, Tamil 10.00x, Hindi 5.45x on cl100k_base.
    assert rows["or"].ratio_vs_english == pytest.approx(12.88, abs=0.005)
    assert rows["ta"].ratio_vs_english == pytest.approx(10.00, abs=0.005)
    assert rows["hi"].ratio_vs_english == pytest.approx(5.45, abs=0.005)
    # The older tokenizer is worse for every Indic sample.
    o200k = {r.code: r for r in analyse(SAMPLES, tokenizer="o200k_base")}
    for code in ("hi", "ta", "te", "bn", "or", "kn", "ml", "mr"):
        assert rows[code].tokens > o200k[code].tokens, code


def test_counts_match_tiktoken_directly():
    # Independent check: bypass token_tax entirely.
    for name in ("o200k_base", "cl100k_base"):
        enc = tiktoken.get_encoding(name)
        for sample in SAMPLES:
            expected = len(enc.encode(sample["text"], disallowed_special=()))
            assert count_tokens(sample["text"], name) == expected


COUNT_CASES = [
    "Hello world, this is a plain English sentence.",
    "नमस्ते दुनिया, आप कैसे हैं?",
    "வணக்கம் உலகம், நீங்கள் எப்படி இருக்கிறீர்கள்?",
    "Namaste duniya, aap kaise hain?",
    "Bhai kal meeting hai, please report bhej dena ASAP",
    "Namaste 🙏🇮🇳🔥",
    "Order 12345 total Rs 1,299.50 on 22/12/2026",
    "See https://github.com/Aniket-kr1030/token-tax for details",
    "def add(a, b):\n    return a + b  # sum",
    "hello world. " * 2000,  # 26k chars, well past 10k
    "<|endoftext|>",  # special-token spelling must be counted, not crash
]


@pytest.mark.parametrize("text", COUNT_CASES)
def test_count_arbitrary_text(text):
    for name in ("o200k_base", "cl100k_base"):
        enc = tiktoken.get_encoding(name)
        expected = len(enc.encode(text, disallowed_special=()))
        assert count_tokens(text, name) == expected
        assert expected > 0


@pytest.mark.parametrize("text", COUNT_CASES)
def test_cli_count_arbitrary_text(text, capsys):
    assert main(["count", text]) == 0
    out = capsys.readouterr().out
    assert "Tokens: %d" % count_tokens(text) in out
    assert "Traceback" not in out


def test_cli_count_stdin(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdin", io.StringIO("नमस्ते दुनिया\n"))
    assert main(["count", "-", "--language", "Hindi"]) == 0
    out = capsys.readouterr().out
    assert "Language: Hindi" in out
    assert "Tokens: 5" in out


@pytest.mark.parametrize("text", ["", "   ", "\n\t "])
def test_cli_count_empty_or_whitespace(text, capsys):
    assert main(["count", text]) == 2
    captured = capsys.readouterr()
    assert "No text given." in captured.err
    assert "Traceback" not in captured.err


def test_cli_count_empty_stdin(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdin", io.StringIO(""))
    assert main(["count", "-"]) == 2
    assert "No text given." in capsys.readouterr().err


def test_cost_maths_default_custom_zero():
    assert estimate_cost(33, 2.50) == pytest.approx(33 * 2.50 / 1_000_000)
    assert estimate_cost(1_000_000, 5.00) == pytest.approx(5.00)
    assert estimate_cost(168, 0) == 0.0
    rows = analyse(SAMPLES, price_per_million=0)
    assert all(r.cost_usd == 0.0 for r in rows)
    rows = analyse(SAMPLES, price_per_million=10.0)
    english = rows[0]
    for row in rows:
        # Cost ratio must equal token ratio: same price for everyone.
        assert row.cost_usd / english.cost_usd == pytest.approx(
            row.ratio_vs_english
        )


@pytest.mark.parametrize("bad_price", [-1.0, math.nan, math.inf, -math.inf])
def test_bad_price_rejected_in_core(bad_price):
    with pytest.raises(ValueError):
        estimate_cost(100, bad_price)
    with pytest.raises(ValueError):
        analyse(SAMPLES, price_per_million=bad_price)


@pytest.mark.parametrize("bad_price", ["-5", "nan", "inf", "abc"])
def test_bad_price_rejected_in_cli(bad_price, capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["count", "hello", "--price", bad_price])
    assert excinfo.value.code == 2
    assert "Traceback" not in capsys.readouterr().err


def test_cli_zero_price(capsys):
    assert main(["count", "hello world", "--price", "0"]) == 0
    assert "$0.000000" in capsys.readouterr().out


def test_chart_values_and_no_external_assets():
    rows = analyse(SAMPLES)
    html = render_chart(rows)
    assert "http://" not in html and "https://" not in html
    # Inline sort/copy script is fine; nothing may load from outside.
    assert "<link" not in html and "src=" not in html
    for row in rows:
        assert row.language in html
        assert "%d tokens" % row.tokens in html
        assert "%.2fx" % row.ratio_vs_english in html
    assert "168 tokens" in html and "5.09x" in html
    assert "Day 1 of bullying GPUs into doing useful work." in html


def test_chart_empty_rows_rejected():
    with pytest.raises(ValueError):
        render_chart([])


def test_cli_chart_bad_path_fails_cleanly(capsys):
    assert main(["sample", "--chart", "/no-such-dir-xyz/chart.html"]) == 2
    captured = capsys.readouterr()
    assert "Could not write chart" in captured.err
    assert "Traceback" not in captured.err


def test_cli_help(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--help"])
    assert excinfo.value.code == 0
    out = capsys.readouterr().out
    assert "sample" in out and "count" in out


@pytest.mark.parametrize(
    "argv",
    [[], ["count"], ["bogus"], ["count", "hello", "--tokenizer", "nope"]],
)
def test_cli_bad_args_exit_2(argv, capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(argv)
    assert excinfo.value.code == 2
    assert "Traceback" not in capsys.readouterr().err


def test_analyse_requires_english_base():
    with pytest.raises(ValueError):
        analyse([s for s in SAMPLES if s["code"] != "en"])
    with pytest.raises(ValueError):
        analyse([])


def test_register_custom_tokenizer():
    register_tokenizer("chars-for-test", len)
    try:
        assert count_tokens("hello", "chars-for-test") == 5
    finally:
        del TOKENIZERS["chars-for-test"]


def test_module_entrypoint_python_m_token_tax():
    result = subprocess.run(
        [sys.executable, "-m", "token_tax", "count", "hello world"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "Tokens:" in result.stdout
