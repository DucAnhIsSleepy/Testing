import math

n = int(input())
r = []

for i in range(1, n + 1):
    for j in range(1, n + 1):
        if math.gcd(i, j) == 1:
            r.append([i, j])
            
r.sort(key=lambda x: x[0] / x[1])
print(r)