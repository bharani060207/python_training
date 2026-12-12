n = int(input())
a = set(map(int, input().split()))
m = int(input())
b = set(map(int, input().split()))
c = sorted(a^b) 
if len(c) == 0:
    print("{}")
else:
  print("{", end="")
  print(*c, sep=", ", end="")
  print("}")