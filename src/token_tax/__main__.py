"""Allow `python -m token_tax` as well as the token-tax command."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
