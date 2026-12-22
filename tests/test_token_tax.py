import subprocess
import sys

import pytest

from token_tax.chart import render_chart
from token_tax.cli import main
from token_tax.core import analyse, count_tokens, estimate_cost
from token_tax.samples import SAMPLES


def test_english_count_is_real_and_stable():
    # Known tiktoken o200k_base count for this exact string.
    text = "All human beings are born free and equal in dignity and rights."
    assert count_tokens(text, "o200k_base") == 13


def test_both_tokenizers_count():
    for name in ("o200k_base", "cl100k_base"):
        assert count_tokens("hello world", name) > 0


def test_unknown_tokenizer_raises():
    with pytest.raises(ValueError):
        count_tokens("hello", "nope")


def test_sample_ratios_and_costs():
    rows = analyse(SAMPLES, tokenizer="o200k_base", price_per_million=2.50)
    assert len(rows) == len(SAMPLES) == 10
    english = rows[0]
    assert english.code == "en"
    assert english.ratio_vs_english == pytest.approx(1.0)
    for row in rows:
        assert row.tokens > 0
        assert row.ratio_vs_english == pytest.approx(
            row.tokens / english.tokens
        )
        assert row.cost_usd == pytest.approx(row.tokens * 2.50 / 1_000_000)
        assert row.tokens_per_word == pytest.approx(row.tokens / row.words)


def test_indic_samples_cost_more_than_english():
    rows = {r.code: r for r in analyse(SAMPLES)}
    for code in ("hi", "ta", "te", "bn", "or", "kn", "ml", "mr"):
        assert rows[code].tokens > rows["en"].tokens, code


def test_estimate_cost_maths():
    assert estimate_cost(1_000_000, 2.50) == pytest.approx(2.50)
    assert estimate_cost(0, 2.50) == 0.0


def test_chart_is_single_file_html():
    rows = analyse(SAMPLES)
    html = render_chart(rows)
    assert html.startswith("<!DOCTYPE html>")
    assert "http://" not in html and "https://" not in html
    for row in rows:
        assert row.language in html


def test_cli_sample_mode(capsys):
    assert main(["sample"]) == 0
    out = capsys.readouterr().out
    assert "English" in out and "Odia" in out and "vs English" in out


def test_cli_count_mode(capsys):
    assert main(["count", "hello world", "--language", "English"]) == 0
    out = capsys.readouterr().out
    assert "Tokens:" in out


def test_cli_chart_file(tmp_path):
    target = tmp_path / "chart.html"
    assert main(["sample", "--chart", str(target)]) == 0
    assert "The Indic token tax" in target.read_text(encoding="utf-8")


def test_module_entrypoint_runs():
    result = subprocess.run(
        [sys.executable, "-m", "token_tax.cli", "sample"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "Tokenizer: o200k_base" in result.stdout
