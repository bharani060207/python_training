a, b = map(int, input().split())

print(a + b)
print(a - b)
print(a * b)

q = abs(a) // abs(b)
r = abs(a) % abs(b)

if (a < 0) != (b < 0):
    q = -q

if a < 0 or b < 0:
    r = -r

print(q)
print(r)