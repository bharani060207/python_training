
n = int(input())
li = list(map(int, input().split()))

op = input().split()

if op[0] == 'D':
    index = int(op[1])
    li.pop(index)

elif op[0] == 'U':
    index = int(op[1])
    value = int(op[2])
    li[index] = value

if len(li) == 0:
    print("EMPTY")
else:
    print(*li)
