s = input().strip()
target = input().strip()

result = "".join(ch for ch in s if ch != target)
print(result)