# Changelog

All notable changes to token-tax. Versions follow semantic versioning
loosely while the project is young: minor bumps add features.

## 0.3.1

Review-iteration fixes, no count changes:

- `budget --context 0` and other bad input now give a clean error,
  not a traceback. Added `--version`.
- Stdin counting no longer strips your text: `count -` matches
  passing the same text as an argument.
- Hugging Face counts exclude special tokens (BOS/EOS), so they are
  comparable with the built-in tokenizers.
- `files` skips hidden, venv and __pycache__ directories when
  counting a project folder.
- Built-in tokenizer names cannot be overwritten by registration;
  duplicate sample codes and negative inputs are rejected.
- Demo labels aggregate tokens with the article count, since Odia
  and romanised Hindi cover one article and the rest cover two.
- Ruff config and typing on the public API; requires-python now
  matches the tested range (3.10+).

## 0.3.0

- Multi-article benchmark: UDHR Article 2 added as a second parallel
  sample set (12 of 14 languages; Odia and romanised Hindi have no
  parallel Article 2 text in the source and are labelled as such).
  New `token-tax benchmark` reports per-article and aggregate ratios.
- Web demo: `docs/index.html`, a single static page with tokenizer and
  language pickers and a context-window budget estimate. Works offline
  and on GitHub Pages, no external assets.
- File input: `token-tax files <file-or-dir>...` counts text files and
  directories recursively, with per-file rows, totals, `--ext` filter,
  and JSON/CSV output. Non-UTF-8 files are reported as skipped.
- Budget calculator: `token-tax budget --language Odia --context
  128000` estimates how much text fits a context window versus English,
  from the measured benchmark ratio. Labelled an estimate.
- Packaging: PyPI-ready metadata, keywords, classifiers, project URLs,
  this changelog, a contributing guide, and issue templates.

## 0.2.0

- Four more languages (Punjabi, Gujarati, Urdu, Assamese), 14 total.
- JSON and CSV output on sample, count, and compare.
- Compare mode across tokenizers, Hugging Face tokenizer support as an
  optional extra, chart sort and copy-as-Markdown controls.
- README badges, why-this-matters numbers, FAQ, roadmap.

## 0.1.0

- First release. UDHR Article 1 in ten languages, o200k_base and
  cl100k_base counts, ratio and cost estimates, single-file HTML chart.
