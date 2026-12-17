import os
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
# Deterministic Miller-Rabin bases for every n < 2**64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, v in enumerate(sieve) if v]


PRIMES = _primes()


def is_prime(n):
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    bases = (2, 7, 61) if n < 4294967296 else BASES
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n, Pollard-Brent, deterministic."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    fac = {}
    n = x
    for p in PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
        if n == 1:
            break
    if n > 1:
        factor(n, fac)
    total = 1
    for p, e in fac.items():
        term = 1
        s = 1
        for _ in range(e):
            term *= p
            s += term
        total *= s
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    if os.path.isdir(in_dir):
        for f in sorted(os.listdir(in_dir)):
            if f.endswith(".in"):
                name = f
                break
    if name is not None:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        import sys
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    cache = {}
    lines = []
    for x in nums[1:1 + nums[0]]:
        v = cache.get(x)
        if v is None:
            v = cache[x] = sigma(x)
        lines.append(str(v))
    text = "\n".join(lines) + "\n"
    if name is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(text)
    else:
        import sys
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
