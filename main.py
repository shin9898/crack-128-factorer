"""Factor up to 128 integers (2 <= X < 2^62) into primes, pure Python.

Grader layout: reads the single file /input/<id>.in and writes /output/<id>.out.
Local use: python3 -P -s main.py <input> [<output>] (output defaults to stdout).

Pipeline per number:
  1. trial division by the primes below TRIAL_LIMIT,
  2. deterministic Miller-Rabin (7 bases, exact for every n < 2^64),
  3. Pollard's rho with Brent's cycle search and batched gcds for what is left.
Everything is deterministic (fixed rho constants), so two runs write the same bytes.
"""

import os
import sys
from math import gcd, isqrt

TRIAL_LIMIT = 1000


def _small_primes(limit):
    sieve = bytearray([1]) * limit
    sieve[0] = sieve[1] = 0
    for i in range(2, isqrt(limit - 1) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(range(i * i, limit, i)))
    return [i for i in range(limit) if sieve[i]]


SMALL_PRIMES = _small_primes(TRIAL_LIMIT)
# After trial division every cofactor below TRIAL_LIMIT^2 is prime.
TRIAL_SQ = TRIAL_LIMIT * TRIAL_LIMIT

# Jim Sinclair's base set: deterministic for every n < 2^64.
MR_BASES_64 = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
# Smaller proven sets for smaller n (fewer modular exponentiations).
MR_BASES_SMALL = (
    (2047, (2,)),
    (1373653, (2, 3)),
    (25326001, (2, 3, 5)),
    (3215031751, (2, 3, 5, 7)),
    (2152302898747, (2, 3, 5, 7, 11)),
    (3474749660383, (2, 3, 5, 7, 11, 13)),
    (341550071728321, (2, 3, 5, 7, 11, 13, 17)),
)


def is_prime(n):
    """Deterministic primality for odd n > TRIAL_LIMIT with no factor below it."""
    if n < TRIAL_SQ:
        return True
    d = n - 1
    s = 0
    while not d & 1:
        d >>= 1
        s += 1
    bases = MR_BASES_64
    for bound, small in MR_BASES_SMALL:
        if n < bound:
            bases = small
            break
    nm1 = n - 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def brent(n):
    """Return a non-trivial factor of the odd composite n (not a prime power of a small prime)."""
    c = 1
    while True:
        y = 2
        x = y
        g = 1
        r = 1
        q = 1
        m = 128
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            # The batch overshot: replay it one step at a time.
            while True:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
                if g > 1:
                    break
        if g != n:
            return g
        c += 1


def factor_big(n, out):
    """Append the prime factors of n (no factor below TRIAL_LIMIT) to out."""
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor_big(r, out)
        factor_big(r, out)
        return
    d = brent(n)
    factor_big(d, out)
    factor_big(n // d, out)


def factorize(n):
    out = []
    for p in SMALL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            n //= p
            out.append(p)
            while n % p == 0:
                n //= p
                out.append(p)
    if n > 1:
        if n < TRIAL_SQ:
            out.append(n)
        else:
            big = []
            factor_big(n, big)
            big.sort()
            out.extend(big)
    return out


def solve(text):
    data = text.split()
    count = int(data[0])
    cache = {}
    lines = []
    for tok in data[1 : 1 + count]:
        line = cache.get(tok)
        if line is None:
            line = " ".join(map(str, factorize(int(tok))))
            cache[tok] = line
        lines.append(line)
    return "\n".join(lines) + "\n"


def main():
    args = sys.argv[1:]
    if args:
        with open(args[0]) as f:
            result = solve(f.read())
        if len(args) > 1:
            with open(args[1], "w") as f:
                f.write(result)
        else:
            sys.stdout.write(result)
        return
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    os.makedirs("/output", exist_ok=True)
    for name in names:
        with open(os.path.join("/input", name)) as f:
            result = solve(f.read())
        with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
            f.write(result)


if __name__ == "__main__":
    main()
