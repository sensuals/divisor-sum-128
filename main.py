from os import environ, listdir
from math import gcd


def is_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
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


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g < n:
            return g
        c += 1


def factor(n, found):
    if n == 1:
        return
    if is_prime(n):
        found[n] = found.get(n, 0) + 1
        return
    d = rho(n)
    factor(d, found)
    factor(n // d, found)


def sigma(n):
    found = {}
    factor(n, found)
    total = 1
    for p, e in found.items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


source = environ.get("MAKEFUN_INPUT_DIR", "/input")
target = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(source)[0]
with open(source + "/" + name) as handle:
    numbers = [int(word) for word in handle.read().split()]
answers = [str(sigma(n)) for n in numbers[1:]]
with open(target + "/" + name[:-2] + "out", "w") as handle:
    handle.write("\n".join(answers) + "\n")
