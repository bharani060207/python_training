n, m = map(int, input().split())

if n > 0:
    list1 = list(map(int, input().split()))
else:
    list1 = []

if m > 0:
    list2 = list(map(int, input().split()))
else:
    list2 = []

merged = []

for x in list1:
    merged.append(x)

for y in list2:
    merged.append(y)

if len(merged) == 0:
    print()
else:
    print(" ".join(map(str, merged)))