
import math
import os


def solve(n):
    if n < 2:
        return []
    for value in range(2, 38):
        if n%value == 0:
         return [value] + solve(n//value)
    d= n-1
    total = 0
    while d%2== 0:
        d>>= 1
        total += 1
    if all(pow(value, d, n) in(1, n-1) or any(pow(value, d<<start, n) == n-1 for start in range(total)) for value in range(2, 38)):
        return [n]
    for value in range(1, 13):
        start = line = 2
        text = 1
        while text == 1:
            start = (start * start + value)%n
            line = (line * line + value)%n
            line = (line * line + value)%n
            text = math.gcd(start - line, n)
        if text <n:
            return solve(text) + solve(n//text)
line = os.listdir(os.environ['MAKEFUN_INPUT_DIR'])[0]
text = map(int, open(os.environ['MAKEFUN_INPUT_DIR'] + '/' + line).read().split()[1:])
data = [str(math.prod(sum(value ** start for start in range(result.count(value) + 1)) for value in set(result))) for value in text if (result:= solve(value))]
open(os.environ['MAKEFUN_OUTPUT_DIR'] + '/' + line[:-2] + 'out', 'w').write('\n'.join(data))
