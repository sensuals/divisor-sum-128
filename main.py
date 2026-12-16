import math, os

def solve(n):
    if n < 2:
        return []
    for value in range(2, 38):
        if n % value == 0:
            return [value] + solve(n//value)
    d = n - 1
    total = 0
    while d % 2 == 0:
        d >>= 1
        total += 1
    for c in range(2, 38):
        x = pow(c, d, n)
        if x in (1, n - 1):
            continue
        for start in range(total - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            break
    else:
        return [n]
    data = 1
    while True:
        x = y = 2
        line = 1
        while line == 1:
            x = (x * x + data) % n
            y = (y * y + data) % n
            y = (y * y + data) % n
            line = math.gcd(x - y, n)
        if line < n:
            return solve(line) + solve(n//line)
        data += 1
a = os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))[0]
s = map(int, open(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/' + a).read().split()[1:])
c = []
for x in s:
    t = solve(x)
    c += [str(math.prod(sum(value ** start for start in range(t.count(value) + 1)) for value in set(t)))]
i = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
open(i + '/' + a[:-2] + 'out', 'w').write('\n'.join(c))
