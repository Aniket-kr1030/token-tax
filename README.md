Day 1 of bullying GPUs into doing useful work.

# token-tax

[![CI](https://github.com/Aniket-kr1030/token-tax/actions/workflows/ci.yml/badge.svg)](https://github.com/Aniket-kr1030/token-tax/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)

The same sentence costs more in an Indian language than in English. Not
because the meaning is longer. Because the tokenizer was built mostly on
English text, so it chops Indian scripts into many small pieces. More
tokens means a bigger API bill and less room in the context window.

token-tax measures that gap with real tokenizers, so you can see the
number for your language instead of guessing.

## The problem

Reported measurements on OpenAI's o200k_base tokenizer put Hindi at about
1.35x the English token count for the same content, Tamil at about 1.62x,
and Odia at about 4.69x. Those figures come from other people's tests on
their own text. Below are our own measurements on a fixed parallel text,
so you can reproduce them.

## Measured here

Article 1 of the Universal Declaration of Human Rights, the same meaning
in fourteen languages, counted with o200k_base (the GPT-4o family
tokenizer), sorted by tokens:

| Language | Words | Tokens | Tokens/word | vs English |
| --- | ---: | ---: | ---: | ---: |
| English | 30 | 33 | 1.10 | 1.00x |
| Urdu | 33 | 51 | 1.55 | 1.55x |
| Hindi | 33 | 54 | 1.64 | 1.64x |
| Bengali | 26 | 56 | 2.15 | 1.70x |
| Kannada | 18 | 57 | 3.17 | 1.73x |
| Assamese | 21 | 58 | 2.76 | 1.76x |
| Gujarati | 25 | 59 | 2.36 | 1.79x |
| Marathi | 26 | 64 | 2.46 | 1.94x |
| Hindi (romanised) | 33 | 65 | 1.97 | 1.97x |
| Malayalam | 12 | 73 | 6.08 | 2.21x |
| Telugu | 13 | 75 | 5.77 | 2.27x |
| Tamil | 21 | 76 | 3.62 | 2.30x |
| Punjabi | 47 | 102 | 2.17 | 3.09x |
| Odia | 26 | 168 | 6.46 | 5.09x |

Odia pays 5.09x. Punjabi pays 3.09x. Tamil and Telugu pay more than
double. Even romanised Hindi, the way most people actually type, costs
about twice the English.

The older cl100k_base tokenizer (GPT-4 and GPT-3.5) is far worse: Odia
12.88x, Punjabi 10.85x, Tamil 10.00x, Hindi 5.45x on the same text.
Newer tokenizers help, but the tax is still there. Run
`token-tax compare --sample` to see both side by side.

Sample source: Article 1 of the Universal Declaration of Human Rights,
standard UDHR translations (Unicode UDHR project and the Omniglot
collection). Romanised Hindi is a plain transliteration made for this
project, since there is no official UDHR romanisation. Small spelling
variants exist between sources for Kannada and Malayalam. Gujarati
spelling is normalised where the source drops a conjunct stroke, and
the Assamese text follows Omniglot as printed.

## Why this matters

Take the Odia ratio at face value. Content that costs 1M tokens in
English costs about 5.09M tokens in Odia. At $2.50 per 1M tokens that
is $12.73 instead of $2.50, for the same meaning.

Context is the quieter cost. A 128k token window holds about 3,879
copies of the English sample, but only about 762 copies of the Odia
one. Same window, one fifth of the room to think, remember, and answer.

That is why tokenizer choice is a pricing decision for non-English
users, whether labs admit it or not. Measuring it in the open is the
first step to fixing it.

## Quickstart

```bash
pip install -e .
token-tax sample
token-tax sample --tokenizer cl100k_base --price 5.00
token-tax sample --chart chart.html
token-tax sample --json
token-tax sample --csv > sample.csv
token-tax count "आपका पाठ यहाँ" --language Hindi
echo "your text" | token-tax count -
token-tax count "your text" --json
token-tax compare "आपका पाठ यहाँ"
token-tax compare --sample
```

`sample` prints tokens, tokens per word, the ratio against English, and
an estimated cost. `--price` sets the price in USD per 1M tokens used for
the estimate (default 2.50). `--chart` writes a single HTML file with a
bar chart you can screenshot and share, with sort buttons and a copy
button for the Markdown table. It has no external assets. `--json` and
`--csv` print machine-readable output for scripts and spreadsheets.
`compare` counts the same text with every tokenizer side by side, and
`compare --sample` does that for all fourteen sample languages.

## How it works

Counts come from OpenAI's tiktoken library: o200k_base and cl100k_base.
Every number is a real tokenizer run on the exact text shown. Nothing is
estimated except the cost column, which is tokens times your price.

To count with a Hugging Face tokenizer instead, install the optional
extra and name the model:

```bash
pip install -e ".[hf]"
token-tax sample --hf-model Qwen/Qwen2.5-7B
token-tax compare --sample --hf-model Qwen/Qwen2.5-7B
```

That downloads the model's tokenizer files on first use, so it is not
bundled. In Python, the same thing is one call:

```python
from token_tax.core import register_hf_tokenizer, count_tokens

register_hf_tokenizer("Qwen/Qwen2.5-7B")
print(count_tokens("आपका पाठ यहाँ", tokenizer="Qwen/Qwen2.5-7B"))
```

Or register any counter of your own:

```python
from token_tax.core import register_tokenizer

register_tokenizer("my-tokenizer", lambda text: len(text.split()))
```

Open-weight and Indic-first tokenizers are exactly what this tool should
compare next.

## FAQ

**Why is romanised Hindi worse than Devanagari Hindi?**
Because the tokenizer learned English spelling patterns, not Hinglish
ones. Romanised Hindi here costs 1.97x against Devanagari's 1.64x.
Native script support is only half the problem, since romanised text is
how most people actually type.

**Does fewer tokens mean a better model?**
No. A tokenizer count is not model quality. Fewer tokens means cheaper
and more context room. Whether the answers are good is a separate
question this tool does not answer.

**Why UDHR Article 1?**
It is the same meaning, professionally translated, in hundreds of
languages. That keeps the comparison honest. It is formal text though,
so also run your own words with `token-tax count`.

**Can I add my language or tokenizer?**
Yes. Languages need a cited parallel text. Tokenizers need a real
counter function. See Contributing.

## Limitations

- A tokenizer count is not model quality. Fewer tokens does not mean
  better answers, and more tokens does not mean worse ones.
- One short formal text is a small sample. Ratios move with domain,
  spelling, and how much English is mixed in. Run your own text with
  `token-tax count`.
- Translations are never perfectly equal in length. The UDHR text keeps
  the meaning fixed, which is the fairest simple comparison we have.
- Prices change. The cost column is an estimate at the price you pass in.

## Roadmap

- More open and Indic-first tokenizers compared out of the box.
- More languages with cited parallel text, including romanised variants.
- A larger parallel corpus option, so ratios rest on more than one
  paragraph.
- Per-script breakdown of where tokens get spent.

## Contributing

Useful contributions: more languages with a cited parallel text, more
tokenizers (especially open and Indic-first ones), and corrections to the
sample translations with a source. Keep counts reproducible: if a number
is in the README, a command here should produce it.

## License

MIT. See LICENSE.
