# Divisor sums for up to 128 integers below 2^62.
# The batch is screened against itself first: one product of all
# inputs, one gcd per number, so a prime shared by two inputs is
# split out before any rho work. Then a primorial gcd strips the
# small primes, seven fixed bases settle primality deterministically
# below 2^64, perfect squares shortcut prime powers, and Brent's
# rho variant (batched gcd) splits whatever is left.
import os
import sys
from math import gcd, isqrt

_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
           53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_PRIMORIAL = 1
for _p in _PRIMES:
    _PRIMORIAL *= _p
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64."""
    if n < 2:
        return False
    for p in _PRIMES:
        if n % p == 0:
            return n == p
        if p * p > n:
            return True
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        if a % n == 0:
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


def brent(n):
    """One nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    seed = 1
    while True:
        y = seed * 1234567 % n
        c = seed * 7654321 % n + 1
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        seed += 1


def factor(n, out):
    """Add the prime factorisation of n into dict out."""
    if n == 1:
        return
    while gcd(n, _PRIMORIAL) > 1:
        for p in _PRIMES:
            while n % p == 0:
                out[p] = out.get(p, 0) + 1
                n //= p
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
    d = brent(n)
    factor(d, out)
    factor(n // d, out)


def solve(numbers):
    answers = []
    product = 1
    for x in numbers:
        product *= x
    cache = {}
    for x in numbers:
        if x in cache:
            answers.append(cache[x])
            continue
        factors = {}
        rest = x
        if len(numbers) > 1:
            g = gcd(x, product // x)
            if 1 < g < x:
                factor(g, factors)
                rest = x // g
        factor(rest, factors)
        total = 1
        for p, e in factors.items():
            total *= (pow(p, e + 1) - 1) // (p - 1)
        cache[x] = total
        answers.append(total)
    return answers


def main():
    if os.path.isdir("/input"):
        for name in sorted(os.listdir("/input")):
            if not name.endswith(".in"):
                continue
            with open(os.path.join("/input", name), "rb") as fh:
                data = fh.read().split()
            numbers = [int(tok) for tok in data[1:]] if data else []
            out = "\n".join(str(v) for v in solve(numbers))
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                fh.write(out + ("\n" if out else ""))
    else:
        data = sys.stdin.buffer.read().split()
        numbers = [int(tok) for tok in data[1:]] if data else []
        sys.stdout.write("\n".join(str(v) for v in solve(numbers)) + "\n")


if __name__ == "__main__":
    main()
