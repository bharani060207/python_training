n = int(input())
li = list(map(int, input().split()))
unique = []
for i in li:
    if i not in unique:
        unique.append(i)
print(*unique)