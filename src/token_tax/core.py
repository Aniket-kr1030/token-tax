"""Core counting, ratio and cost maths.

Every token count comes from a real tokenizer run. The built-in
tokenizers are OpenAI's tiktoken encodings (o200k_base, used by the
GPT-4o family, and cl100k_base, used by GPT-4 / GPT-3.5). To add a
Hugging Face tokenizer, install `transformers` and register a counter
with register_tokenizer(); see README.
"""

from dataclasses import dataclass

import math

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


def register_tokenizer(name, counter):
    """Register a custom counter: a function text -> int token count."""
    TOKENIZERS[name] = counter


def count_tokens(text, tokenizer="o200k_base"):
    if tokenizer not in TOKENIZERS:
        raise ValueError(
            "unknown tokenizer %r; available: %s"
            % (tokenizer, ", ".join(sorted(TOKENIZERS)))
        )
    return TOKENIZERS[tokenizer](text)


def word_count(text):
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


def analyse(samples, tokenizer="o200k_base", price_per_million=2.50):
    """samples: list of dicts with language/code/script/text.

    Returns a list of Row, in input order. Ratio is tokens divided by
    the English sample's tokens. Cost is an estimate at the given
    price per 1M tokens for this one sample text.
    """
    _check_price(price_per_million)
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


def estimate_cost(tokens, price_per_million):
    _check_price(price_per_million)
    return tokens * price_per_million / 1_000_000
