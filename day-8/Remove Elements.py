n = int(input())
arr = list(map(int, input().split()))
target = int(input())
result = []
for num in arr:
    if num != target:
        result.append(num)
if len(result) == 0:
    print()
else:
    print(" ".join(map(str, result)))