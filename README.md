# 128 Big Numbers Divisor Sum

Entry for the make.fun bounty [128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063).

`main.py` (Python 3.13, standard library only) reads the one `.in` file in
`/input` (or `$MAKEFUN_INPUT_DIR`), where line 1 is N (1-128) and the next N
lines are integers X with 2 <= X <= 2^62 - 1, and writes sigma(X), the sum of
all positive divisors of each X, one exact integer per line to the matching
`.out` file in `/output` (or `$MAKEFUN_OUTPUT_DIR`). With no input file it
reads standard input and writes standard output, for local testing.

Method: trial division by the primes below 1000, a deterministic
Miller-Rabin test valid for all numbers below 2^64, a perfect-square
shortcut, and Pollard's rho with Brent's cycle search (batched gcd,
deterministic constants, restarting with the next constant when a cycle
closes without a factor) for what is left. Sigma is the product over prime
powers of 1 + p + ... + p^e, in exact Python integers.
