
n = int(input())
li = list(map(int, input().split()))

largest = li[0]
second = None

for i in li:
    if i > largest:
        second = largest
        largest = i

    elif i < largest:
        if second == None or i > second:
            second = i

if second == None:
    print("NONE")
else:
    print(second)
