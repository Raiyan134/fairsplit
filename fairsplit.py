"""FairSplit: split a bill so that not a single cent is lost or invented.

Promises:
  1. The shares always add up to exactly the total.
  2. No two shares differ by more than one cent.
  3. No share is negative.
"""
import sys
from decimal import Decimal, InvalidOperation


def split_cents(total: int, people: int) -> list[int]:
    """Split `total` cents among `people`. Requires total >= 0 and people >= 1."""
    if total < 0:
        raise ValueError("total cannot be negative")
    if people < 1:
        raise ValueError("there must be at least one person")
    base, extra = divmod(total, people)
    # The first `extra` people pay one cent more.
    return [base + 1] * extra + [base] * (people - extra)


def to_cents(amount: str) -> int:
    """Turn text such as '100.50' into 10050, without floating point errors."""
    try:
        value = Decimal(amount)
    except InvalidOperation:
        raise ValueError(f"not a number: {amount!r}") from None
    if not value.is_finite() or value.as_tuple().exponent < -2:
        raise ValueError("use an amount with at most 2 decimal places")
    return int(value * 100)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python fairsplit.py TOTAL PEOPLE", file=sys.stderr)
        return 2
    try:
        shares = split_cents(to_cents(argv[0]), int(argv[1]))
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    for number, cents in enumerate(shares, start=1):
        print(f"Person {number}: {cents // 100}.{cents % 100:02d}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
