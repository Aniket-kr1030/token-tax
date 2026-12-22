# Contributing

Thanks for helping measure the token tax in the open.

## Ground rules

- Every number must be reproducible. If a figure goes in the README, a
  command in this repo should produce it.
- No invented translations. New languages need a cited parallel text
  (UDHR or similar), with the source named in `samples.py`. If a text
  is missing or marked unaligned in the source, say so in the output.
- No fake counts. Tokenizers must be real counters, and estimates must
  be labelled as estimates.
- Plain wording. No em dashes, no marketing language.

## Useful contributions

- More languages with a cited parallel text, including romanised
  variants where a real source exists.
- More tokenizers, especially open and Indic-first ones, via
  `register_tokenizer` or the Hugging Face extra.
- Corrections to sample translations, with a source.
- Demo and chart improvements that keep the single-file, no external
  assets property.

## Development

```bash
pip install -e ".[dev]"
pytest -q
token-tax benchmark
```

Add tests for new behaviour. The suite cross-checks counts against
tiktoken directly, and README tables against measured output, so update
both together when numbers change.

## Reporting issues

Use the issue templates. For a wrong count, include the command, the
tokenizer, and the text or language involved.
