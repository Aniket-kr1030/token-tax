import csv
import io
import json
import sys
import types

import pytest

from token_tax.chart import render_chart
from token_tax.cli import main
from token_tax.core import analyse, compare_tokenizers, register_hf_tokenizer
from token_tax.samples import SAMPLES

NEW = {  # measured o200k_base / cl100k_base on the UDHR samples
    "pa": (102, 358), "gu": (59, 276), "ur": (51, 150), "as": (58, 210),
}


def test_new_languages_measured():
    for tokenizer, idx in (("o200k_base", 0), ("cl100k_base", 1)):
        rows = {r.code: r for r in analyse(SAMPLES, tokenizer=tokenizer)}
        for code, counts in NEW.items():
            assert rows[code].tokens == counts[idx]
    rows = {r.code: r for r in analyse(SAMPLES)}
    assert rows["pa"].ratio_vs_english == pytest.approx(3.09, abs=0.005)
    assert rows["ur"].ratio_vs_english == pytest.approx(1.55, abs=0.005)


def test_sample_json(capsys):
    assert main(["sample", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["tokenizer"] == "o200k_base"
    assert len(data["rows"]) == 14
    odia = next(r for r in data["rows"] if r["code"] == "or")
    assert odia["tokens"] == 168


def test_sample_csv(capsys):
    assert main(["sample", "--csv"]) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert len(rows) == 14
    assert rows[0]["language"] == "English"
    assert int(next(r for r in rows if r["code"] == "pa")["tokens"]) == 102


def test_count_json_and_csv(capsys):
    assert main(["count", "hello world", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["tokens"] > 0 and data["words"] == 2
    assert main(["count", "hello world", "--csv"]) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert int(rows[0]["tokens"]) == data["tokens"]


def test_json_csv_mutually_exclusive():
    with pytest.raises(SystemExit):
        main(["sample", "--json", "--csv"])


def test_compare_text(capsys):
    results = compare_tokenizers("नमस्ते दुनिया")
    assert [r["tokenizer"] for r in results][:2] == [
        "o200k_base", "cl100k_base"]
    assert all(r["tokens"] > 0 for r in results)
    assert main(["compare", "नमस्ते दुनिया"]) == 0
    out = capsys.readouterr().out
    assert "o200k_base" in out and "cl100k_base" in out


def test_compare_sample_json(capsys):
    assert main(["compare", "--sample", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert set(data["tokenizers"]) >= {"o200k_base", "cl100k_base"}
    assert len(data["tokenizers"]["o200k_base"]) == 14


def test_compare_needs_text():
    with pytest.raises(SystemExit):
        main(["compare"])


def test_register_hf_tokenizer_with_fake_transformers(monkeypatch):
    fake = types.ModuleType("transformers")

    class FakeTok:
        @staticmethod
        def from_pretrained(model):
            assert model == "fake/model"
            return FakeTok()

        def encode(self, text, add_special_tokens=True):
            # Special tokens (BOS/EOS) must not inflate the count.
            assert add_special_tokens is False
            return text.split()

    fake.AutoTokenizer = FakeTok
    monkeypatch.setitem(sys.modules, "transformers", fake)
    from token_tax.core import TOKENIZERS, count_tokens
    try:
        name = register_hf_tokenizer("fake/model")
        assert name == "fake/model"
        assert count_tokens("one two three", tokenizer=name) == 3
    finally:
        TOKENIZERS.pop("fake/model", None)


def test_chart_sort_controls_and_labels():
    rows = analyse(SAMPLES)
    html = render_chart(rows)
    assert "14 languages" in html
    assert 'id="sort-asc"' in html and 'id="copy-table"' in html
    assert 'data-tokens="168"' in html
    assert "5.09x" in html
    assert "http://" not in html and "https://" not in html
