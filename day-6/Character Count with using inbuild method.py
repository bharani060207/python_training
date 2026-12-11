s = input().rstrip("\r\n")
target = input().strip()
count = 0
for ch in s:
    if ch == target:
        count += 1
print(count)