
n = int(input())
li = list(map(int, input().split()))

largest = li[0]
smallest = li[0]

for i in li:
    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print(largest, smallest)
