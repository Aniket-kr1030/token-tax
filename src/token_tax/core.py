"""Core counting, ratio and cost maths.

Every token count comes from a real tokenizer run. The built-in
tokenizers are OpenAI's tiktoken encodings (o200k_base, used by the
GPT-4o family, and cl100k_base, used by GPT-4 / GPT-3.5). To add a
Hugging Face tokenizer, install `transformers` and register a counter
with register_tokenizer(); see README.
"""

import math
import os
from collections.abc import Callable, Iterable
from dataclasses import dataclass

import tiktoken

_ENCODINGS = {}


def _tiktoken_counter(name):
    def count(text):
        if name not in _ENCODINGS:
            _ENCODINGS[name] = tiktoken.get_encoding(name)
        # Count special-token spellings as ordinary text: user input
        # like "<|endoftext|>" should be measured, not crash.
        return len(_ENCODINGS[name].encode(text, disallowed_special=()))

    return count


TOKENIZERS = {
    "o200k_base": _tiktoken_counter("o200k_base"),
    "cl100k_base": _tiktoken_counter("cl100k_base"),
}
_BUILTIN_TOKENIZERS = frozenset(TOKENIZERS)


def register_tokenizer(name: str, counter: Callable[[str], int]) -> None:
    """Register a custom counter: a function text -> int token count.

    Built-in tokenizer names cannot be overwritten, so a stray
    registration can never silently change published counts.
    Re-registering your own custom name replaces it.
    """
    if not isinstance(name, str) or not name.strip():
        raise ValueError("tokenizer name must be a non-empty string")
    if not callable(counter):
        raise ValueError("counter must be callable: text -> int")
    if name in _BUILTIN_TOKENIZERS:
        raise ValueError("cannot overwrite built-in tokenizer %r" % name)
    TOKENIZERS[name] = counter


def count_tokens(text: str, tokenizer: str = "o200k_base") -> int:
    if tokenizer not in TOKENIZERS:
        raise ValueError(
            "unknown tokenizer %r; available: %s"
            % (tokenizer, ", ".join(sorted(TOKENIZERS)))
        )
    if not isinstance(text, str):
        raise TypeError("text must be a string, got %s" % type(text).__name__)
    tokens = TOKENIZERS[tokenizer](text)
    if isinstance(tokens, bool) or not isinstance(tokens, int) or tokens < 0:
        raise ValueError(
            "tokenizer %r returned an invalid count: %r" % (tokenizer, tokens))
    return tokens


def word_count(text: str) -> int:
    return len(text.split())


@dataclass
class Row:
    language: str
    code: str
    script: str
    words: int
    tokens: int
    tokens_per_word: float
    ratio_vs_english: float
    cost_usd: float


def analyse(samples, tokenizer: str = "o200k_base",
            price_per_million: float = 2.50):
    """samples: list of dicts with language/code/script/text.

    Returns a list of Row, in input order. Ratio is tokens divided by
    the English sample's tokens. Cost is an estimate at the given
    price per 1M tokens for this one sample text.
    """
    _check_price(price_per_million)
    codes = [s.get("code") for s in samples]
    if len(set(codes)) != len(codes):
        raise ValueError("samples must not repeat a language code")
    for sample in samples:
        missing = [k for k in ("language", "code", "script", "text")
                   if k not in sample]
        if missing:
            raise ValueError(
                "sample %r is missing keys: %s"
                % (sample.get("code", "?"), ", ".join(missing)))
    english = next((s for s in samples if s["code"] == "en"), None)
    if english is None:
        raise ValueError("samples must include English (code 'en') as the base")
    base_tokens = count_tokens(english["text"], tokenizer)
    if base_tokens == 0:
        raise ValueError("English base sample must not be empty")
    rows = []
    for sample in samples:
        tokens = count_tokens(sample["text"], tokenizer)
        words = word_count(sample["text"])
        rows.append(
            Row(
                language=sample["language"],
                code=sample["code"],
                script=sample["script"],
                words=words,
                tokens=tokens,
                tokens_per_word=tokens / words if words else 0.0,
                ratio_vs_english=tokens / base_tokens,
                cost_usd=tokens * price_per_million / 1_000_000,
            )
        )
    return rows


def _check_price(price_per_million):
    if not math.isfinite(price_per_million) or price_per_million < 0:
        raise ValueError(
            "price per 1M tokens must be a finite number, zero or more"
        )


def estimate_cost(tokens: float, price_per_million: float) -> float:
    _check_price(price_per_million)
    if not math.isfinite(tokens) or tokens < 0:
        raise ValueError("tokens must be a finite number, zero or more")
    return tokens * price_per_million / 1_000_000


def register_hf_tokenizer(model: str, name: str | None = None) -> str:
    """Register a Hugging Face tokenizer by model id, lazily.

    Needs the optional `transformers` package (pip install
    "token-tax[hf]") and downloads that model's tokenizer files on
    first use. Counts are real runs of that tokenizer.

    Example:
        register_hf_tokenizer("Qwen/Qwen2.5-7B")
        count_tokens("आपका पाठ", tokenizer="Qwen/Qwen2.5-7B")
    """
    try:
        from transformers import AutoTokenizer
    except ImportError as exc:
        raise ImportError(
            "Hugging Face support needs transformers: "
            'pip install "token-tax[hf]"'
        ) from exc
    tok = AutoTokenizer.from_pretrained(model)
    register_tokenizer(
        name or model,
        lambda text: len(tok.encode(text, add_special_tokens=False)))
    return name or model


def compare_tokenizers(text: str, tokenizers: Iterable[str] | None = None):
    """Count the same text with several tokenizers side by side.

    Returns a list of dicts: tokenizer, tokens. Defaults to every
    registered tokenizer, built-ins first.
    """
    names = list(tokenizers) if tokenizers else list(TOKENIZERS)
    return [
        {"tokenizer": name, "tokens": count_tokens(text, name)}
        for name in names
    ]


def benchmark(sample_sets, tokenizer: str = "o200k_base",
              price_per_million: float = 2.50):
    """Analyse several parallel sample sets and aggregate the ratios.

    sample_sets: dict of set name -> list of sample dicts, each set
    including English (code 'en'). Returns a list of dicts, one per
    language seen in any set, with per-set tokens and ratio (None where
    the language is missing from a set), plus aggregate tokens and
    ratio summed over the sets where the language appears. The
    aggregate English base is summed over those same sets, so a
    language missing from one set is never compared against a base
    that includes it.
    """
    if not sample_sets:
        raise ValueError("benchmark needs at least one sample set")
    per_set = {}
    languages = {}
    for name, samples in sample_sets.items():
        rows = analyse(samples, tokenizer=tokenizer,
                       price_per_million=price_per_million)
        per_set[name] = {row.code: row for row in rows}
        for row in rows:
            languages.setdefault(row.code, row)
    results = []
    for code, first in languages.items():
        sets = {}
        total_tokens = 0
        base_tokens = 0
        for name in sample_sets:
            row = per_set[name].get(code)
            if row is None:
                sets[name] = None
                continue
            sets[name] = {"tokens": row.tokens, "words": row.words,
                          "ratio_vs_english": row.ratio_vs_english}
            total_tokens += row.tokens
            base_tokens += per_set[name]["en"].tokens
        results.append({
            "language": first.language,
            "code": code,
            "script": first.script,
            "sets": sets,
            "aggregate_tokens": total_tokens,
            "aggregate_english_tokens": base_tokens,
            "aggregate_ratio_vs_english": total_tokens / base_tokens,
            "sets_present": sum(1 for v in sets.values() if v is not None),
        })
    return results


def count_text_file(path, tokenizer="o200k_base", price_per_million=2.50):
    """Count tokens in one UTF-8 text file. Raises OSError on read
    problems and UnicodeDecodeError on non-UTF-8 content."""
    _check_price(price_per_million)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    tokens = count_tokens(text, tokenizer)
    words = word_count(text)
    return {
        "path": str(path),
        "characters": len(text),
        "words": words,
        "tokens": tokens,
        "tokens_per_word": tokens / words if words else 0.0,
        "estimated_cost_usd": estimate_cost(tokens, price_per_million),
    }


def count_directory(path, tokenizer="o200k_base", price_per_million=2.50,
                    extensions=None):
    """Count tokens for every text file under a directory, recursively.

    extensions: optional iterable like [".md", ".txt"] to filter by
    suffix. Files that are not valid UTF-8 are reported in "skipped"
    with the reason, never silently dropped. Returns a dict with
    per-file rows, totals, and skipped files.
    """
    if not os.path.isdir(path):
        raise ValueError("not a directory: %s" % path)
    wanted = None
    if extensions:
        wanted = {e.lower() if e.startswith(".") else "." + e.lower()
                  for e in extensions}
    files = []
    skipped = []
    for root, dirs, names in os.walk(path):
        # Never descend into hidden or virtualenv directories: counting
        # a project folder should not bill you for .venv and .git.
        dirs[:] = sorted(
            d for d in dirs
            if not d.startswith(".") and d not in ("venv", "__pycache__"))
        if os.path.basename(root).startswith(".") and root != str(path):
            continue
        for name in sorted(names):
            full = os.path.join(root, name)
            if wanted and os.path.splitext(name)[1].lower() not in wanted:
                continue
            try:
                files.append(count_text_file(full, tokenizer,
                                             price_per_million))
            except (OSError, UnicodeDecodeError) as exc:
                skipped.append({"path": full, "reason": str(exc)})
    return {
        "directory": str(path),
        "files": files,
        "skipped": skipped,
        "total_files": len(files),
        "total_words": sum(f["words"] for f in files),
        "total_tokens": sum(f["tokens"] for f in files),
        "total_estimated_cost_usd": sum(
            f["estimated_cost_usd"] for f in files),
    }


def budget(context_tokens, ratio_vs_english, english_words_per_token=0.91):
    """Estimate how much text fits in a context window at a given
    token-tax ratio. This is an estimate from a measured ratio, not a
    measurement of your text.

    english_words_per_token defaults to the Article 1 sample value
    (30 words / 33 tokens). Returns equivalent English tokens, and
    approximate word counts for English and for the taxed language.
    """
    if not math.isfinite(context_tokens) or context_tokens <= 0:
        raise ValueError("context window must be a positive number")
    if not math.isfinite(ratio_vs_english) or ratio_vs_english <= 0:
        raise ValueError("ratio must be a positive number")
    if (not math.isfinite(english_words_per_token)
            or english_words_per_token <= 0):
        raise ValueError("english_words_per_token must be positive")
    english_equivalent = context_tokens / ratio_vs_english
    return {
        "context_tokens": context_tokens,
        "ratio_vs_english": ratio_vs_english,
        "english_equivalent_tokens": english_equivalent,
        "approx_english_words": context_tokens * english_words_per_token,
        "approx_language_words": english_equivalent
        * english_words_per_token,
        "share_of_english_room": 1.0 / ratio_vs_english,
    }
