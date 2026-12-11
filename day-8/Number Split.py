n = int(input())
arr = list(map(int, input().split()))
positives = []
negatives = []
for num in arr:
    if num > 0:
        positives.append(str(num))
    elif num < 0:
        negatives.append(str(num))
if len(positives) == 0:
    print()
else:
    print(" ".join(positives))
if len(negatives) == 0:
    print()
else:
    print(" ".join(negatives))