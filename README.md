Day 1 of bullying GPUs into doing useful work.

# token-tax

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
in ten languages, counted with o200k_base (the GPT-4o family tokenizer):

| Language | Words | Tokens | Tokens/word | vs English |
| --- | ---: | ---: | ---: | ---: |
| English | 30 | 33 | 1.10 | 1.00x |
| Hindi | 33 | 54 | 1.64 | 1.64x |
| Hindi (romanised) | 33 | 65 | 1.97 | 1.97x |
| Bengali | 26 | 56 | 2.15 | 1.70x |
| Kannada | 18 | 57 | 3.17 | 1.73x |
| Marathi | 26 | 64 | 2.46 | 1.94x |
| Malayalam | 12 | 73 | 6.08 | 2.21x |
| Telugu | 13 | 75 | 5.77 | 2.27x |
| Tamil | 21 | 76 | 3.62 | 2.30x |
| Odia | 26 | 168 | 6.46 | 5.09x |

Odia pays 5.09x. Tamil and Telugu pay more than double. Even romanised
Hindi, the way most people actually type, costs about twice the English.

The older cl100k_base tokenizer (GPT-4 and GPT-3.5) is far worse: Odia
12.88x, Tamil 10.00x, Hindi 5.45x on the same text. Newer tokenizers help,
but the tax is still there.

Sample source: Article 1 of the Universal Declaration of Human Rights,
standard UDHR translations (Unicode UDHR project and the Omniglot
collection). Romanised Hindi is a plain transliteration made for this
project, since there is no official UDHR romanisation. Small spelling
variants exist between sources for Kannada and Malayalam.

## Quickstart

```bash
pip install -e .
token-tax sample
token-tax sample --tokenizer cl100k_base --price 5.00
token-tax sample --chart chart.html
token-tax count "आपका पाठ यहाँ" --language Hindi
echo "your text" | token-tax count -
```

`sample` prints tokens, tokens per word, the ratio against English, and
an estimated cost. `--price` sets the price in USD per 1M tokens used for
the estimate (default 2.50). `--chart` writes a single HTML file with a
bar chart you can screenshot and share. It has no external assets.

## How it works

Counts come from OpenAI's tiktoken library: o200k_base and cl100k_base.
Every number is a real tokenizer run on the exact text shown. Nothing is
estimated except the cost column, which is tokens times your price.

To add another tokenizer, for example a Hugging Face one:

```python
from token_tax.core import register_tokenizer
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained("your/model")
register_tokenizer("your-model", lambda text: len(tok.encode(text)))
```

That needs `pip install transformers` and a model download, so it is not
bundled. Open-weight and Indic-first tokenizers are exactly what this
tool should compare next.

## Limitations

- A tokenizer count is not model quality. Fewer tokens does not mean
  better answers, and more tokens does not mean worse ones.
- One short formal text is a small sample. Ratios move with domain,
  spelling, and how much English is mixed in. Run your own text with
  `token-tax count`.
- Translations are never perfectly equal in length. The UDHR text keeps
  the meaning fixed, which is the fairest simple comparison we have.
- Prices change. The cost column is an estimate at the price you pass in.

## Contributing

Useful contributions: more languages with a cited parallel text, more
tokenizers (especially open and Indic-first ones), and corrections to the
sample translations with a source. Keep counts reproducible: if a number
is in the README, a command here should produce it.

## License

MIT. See LICENSE.
