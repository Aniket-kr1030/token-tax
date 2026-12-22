"""v0.3.0: multi-article benchmark, file input, budget, web demo."""

import json

import pytest
import tiktoken

from token_tax.chart import render_demo
from token_tax.cli import main
from token_tax.core import benchmark, budget, count_directory, count_text_file
from token_tax.samples import SAMPLES, SAMPLES_ARTICLE2, SAMPLE_SETS


def test_article2_subset_is_labelled():
    codes = {s["code"] for s in SAMPLES_ARTICLE2}
    assert len(SAMPLES_ARTICLE2) == 12
    assert "en" in codes
    # No parallel Article 2 in the source for these two.
    assert "or" not in codes
    assert "hi-Latn" not in codes


def test_benchmark_aggregate_matches_direct_counts():
    enc = tiktoken.get_encoding("o200k_base")
    results = {r["code"]: r for r in benchmark(SAMPLE_SETS)}
    assert len(results) == 14
    for code in ("hi", "ta", "pa"):
        expected = sum(
            len(enc.encode(s["text"], disallowed_special=()))
            for samples in (SAMPLES, SAMPLES_ARTICLE2)
            for s in samples if s["code"] == code
        )
        assert results[code]["aggregate_tokens"] == expected
        assert results[code]["sets_present"] == 2
    # Odia: Article 1 only, aggregate is that article alone.
    assert results["or"]["sets"]["article2"] is None
    assert results["or"]["sets_present"] == 1
    assert results["or"]["aggregate_tokens"] == 168
    assert results["or"]["aggregate_ratio_vs_english"] == pytest.approx(
        168 / 33)
    # Aggregate English base matches the articles present.
    assert results["pa"]["aggregate_english_tokens"] == 33 + 102
    assert results["pa"]["aggregate_ratio_vs_english"] == pytest.approx(
        391 / 135)


def test_benchmark_rejects_empty():
    with pytest.raises(ValueError):
        benchmark({})


def test_benchmark_cli(capsys):
    assert main(["benchmark"]) == 0
    out = capsys.readouterr().out
    assert "Aggregate" in out
    assert "Odia" in out and "n/a" in out
    assert main(["benchmark", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["tokenizer"] == "o200k_base"
    assert len(data["rows"]) == 14
    assert main(["benchmark", "--csv"]) == 0
    lines = capsys.readouterr().out.strip().splitlines()
    assert lines[0].startswith("language,code,script")
    assert len(lines) == 15


def test_count_text_file(tmp_path):
    path = tmp_path / "note.md"
    path.write_text("नमस्ते दुनिया, hello world", encoding="utf-8")
    row = count_text_file(str(path))
    enc = tiktoken.get_encoding("o200k_base")
    assert row["tokens"] == len(enc.encode(
        "नमस्ते दुनिया, hello world", disallowed_special=()))
    assert row["words"] == 4


def test_count_directory_skips_binary(tmp_path):
    (tmp_path / "a.txt").write_text("hello world", encoding="utf-8")
    sub = tmp_path / "sub"
    sub.mkdir()
    (sub / "b.md").write_text("नमस्ते", encoding="utf-8")
    (sub / "bin.dat").write_bytes(b"\xff\xfe\x00\x01")
    result = count_directory(str(tmp_path))
    assert result["total_files"] == 2
    assert len(result["skipped"]) == 1
    assert result["total_tokens"] == sum(
        f["tokens"] for f in result["files"])
    only_md = count_directory(str(tmp_path), extensions=[".md"])
    assert only_md["total_files"] == 1
    with pytest.raises(ValueError):
        count_directory(str(tmp_path / "a.txt"))


def test_files_cli(tmp_path, capsys):
    (tmp_path / "a.txt").write_text("hello world", encoding="utf-8")
    assert main(["files", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "1 files" in out
    assert main(["files", str(tmp_path), "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["total_files"] == 1
    assert main(["files", str(tmp_path / "missing.txt")]) == 2


def test_budget_maths_and_errors():
    result = budget(128000, 5.09)
    assert result["english_equivalent_tokens"] == pytest.approx(
        128000 / 5.09)
    assert result["share_of_english_room"] == pytest.approx(1 / 5.09)
    assert result["approx_language_words"] < result["approx_english_words"]
    with pytest.raises(ValueError):
        budget(0, 2.0)
    with pytest.raises(ValueError):
        budget(128000, -1)


def test_budget_cli(capsys):
    assert main(["budget", "--language", "Odia",
                 "--context", "128000"]) == 0
    out = capsys.readouterr().out
    assert "Estimate only" in out
    assert "5.09x" in out
    assert main(["budget", "--language", "pa", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["language"] == "Punjabi"
    assert data["estimate"] is True
    assert main(["budget", "--language", "Klingon"]) == 2


def test_demo_is_single_file_with_real_data():
    data = {t: benchmark(SAMPLE_SETS, tokenizer=t)
            for t in ("o200k_base", "cl100k_base")}
    page = render_demo(data)
    assert "o200k_base" in page and "cl100k_base" in page
    assert '"aggregate_tokens": 391' in page  # Punjabi, o200k aggregate
    assert "Odia" in page
    # No external assets: no script/link/img sources. The only URL is
    # the repo link in the footer.
    assert "<script src" not in page
    assert "<link" not in page
    assert "<img" not in page
    assert page.count("https://") == 1


def test_committed_demo_matches_fresh_render():
    import os

    path = os.path.join(os.path.dirname(__file__), "..", "docs",
                        "index.html")
    with open(path, encoding="utf-8") as fh:
        committed = fh.read()
    data = {t: benchmark(SAMPLE_SETS, tokenizer=t)
            for t in ("o200k_base", "cl100k_base")}
    assert committed == render_demo(data)
