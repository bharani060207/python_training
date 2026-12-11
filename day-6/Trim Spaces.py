line = input().rstrip("\r\n")
left = 0
right = len(line) - 1
while left <= right and line[left] == " ":
    left += 1
while right >= left and line[right] == " ":
    right -= 1
print(line[left : right + 1])