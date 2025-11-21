import math

n = int(input())
r = []

for a in range(1, n + 1):
    for b in range(1, n + 1):
        if math.gcd(a, b) == 1:
            r.append([a, b])
            
r.sort(key=lambda x: x[0] / x[1])
print(r)