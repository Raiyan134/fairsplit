# FairSplit

Split a bill so that not a single cent is lost or invented.

Divide 100 by 3 and round, and you get 33.33 three times: 99.99. FairSplit gives 33.34, 33.33, 33.33.

## The idea: promises first

1. The shares always add up to exactly the total.
2. No two shares differ by more than one cent.
3. No share is negative.

The tests check these for every total from 0 to 2000 cents, split among 1 to 50 people.
This is testing, not mathematical proof.

## Use it

Needs Python 3.9 or newer. No packages to install.

    python fairsplit.py 100 3

## Test it

    python -m unittest -v
