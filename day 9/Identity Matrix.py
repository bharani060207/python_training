n = int(input())
matrix = []
for i in range(n):
    lis = list(map(int, input().split()))
    matrix.append(lis)
flag = True
for i in range(n):
    for j in range(n):
        if i == j:
            if matrix[i][j] != 1:
                flag = False
        else:
            if matrix[i][j] != 0:
                flag = False
if flag:
    print("Identity Matrix")
else:
    print("Not Identity Matrix")