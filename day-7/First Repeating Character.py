s = input().strip()
for ch in s:
    if s.count(ch) > 1:
        print(ch)
        break
else:
    print("No Repeating Character")