
import math
import os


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
        total = total + 1
    if all(pow(input, d, n) in(1, n-1) or any(pow(input, d<<start, n) == n-1 for start in range(total)) for input in range(2, 38)):
        return [n]
    for name in range(1, 100):
        key = 2
        list = 2
        line = 1
        while line == 1:
            key = (key * key + name)%n
            list = (list * list + name)%n
            list = (list * list + name)%n
            line = math.gcd(key - list, n)
        if line < n:
            return solve(line) + solve(n//line)
next = os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))[0]
on = map(int, open(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/' + next).read().split()[1:])
input = [str(math.prod(sum(value ** start for start in range(text.count(value) + 1)) for value in set(text))) for key in on if (text:= solve(key))]
open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + next[:-2] + 'out', 'w').write('\n'.join(input))