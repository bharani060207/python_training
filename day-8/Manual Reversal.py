n = int(input())
lis = list(map(int, input().split()))

start = 0
end = n - 1

while start < end:
    lis[start], lis[end] = lis[end], lis[start]
    start = start + 1
    end = end - 1

print(*lis)