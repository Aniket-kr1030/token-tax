"""Regression tests from the v0.3.1 review iterations."""
import io
import sys

import pytest

from token_tax.cli import main
from token_tax.core import (
    TOKENIZERS,
    analyse,
    budget,
    count_directory,
    count_tokens,
    estimate_cost,
    register_tokenizer,
)


def test_budget_zero_context_is_clean_error(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["budget", "--language", "Odia", "--context", "0"])
    assert exc.value.code == 2
    assert "Traceback" not in capsys.readouterr().err


def test_stdin_counts_match_argument(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdin", io.StringIO("  hello world  \n"))
    assert main(["count", "-", "--json"]) == 0
    import json
    assert json.loads(capsys.readouterr().out)["tokens"] == 4


def test_analyse_rejects_duplicate_codes():
    samples = [
        {"code": "en", "language": "English", "script": "Latin",
         "text": "hello"},
        {"code": "en", "language": "Again", "script": "Latin",
         "text": "hello there"},
    ]
    with pytest.raises(ValueError, match="repeat"):
        analyse(samples)


def test_analyse_missing_keys_named():
    with pytest.raises(ValueError, match="missing keys"):
        analyse([{"code": "en", "text": "hello"}])


def test_register_tokenizer_protects_builtins():
    with pytest.raises(ValueError, match="built-in"):
        register_tokenizer("o200k_base", lambda text: 0)
    with pytest.raises(ValueError):
        register_tokenizer("bad", "not callable")
    register_tokenizer("neg-for-test", lambda text: -1)
    try:
        with pytest.raises(ValueError, match="invalid count"):
            count_tokens("hi", tokenizer="neg-for-test")
    finally:
        TOKENIZERS.pop("neg-for-test", None)


def test_negative_inputs_rejected():
    with pytest.raises(ValueError):
        estimate_cost(-5, 2.50)
    with pytest.raises(ValueError):
        budget(128000, 1.5, english_words_per_token=0)
    with pytest.raises(TypeError):
        count_tokens(None)


def test_count_directory_skips_hidden_and_venv(tmp_path):
    (tmp_path / "notes.md").write_text("hello world", encoding="utf-8")
    for name in (".venv", ".git", "venv", "__pycache__"):
        folder = tmp_path / name
        folder.mkdir()
        (folder / "junk.txt").write_text("junk " * 100, encoding="utf-8")
    result = count_directory(str(tmp_path))
    assert result["total_files"] == 1
    assert result["files"][0]["path"].endswith("notes.md")


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "token-tax" in capsys.readouterr().out
