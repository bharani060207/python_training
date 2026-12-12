R, C = map(int, input().split())

matrix = []
for _ in range(R):
  row = list(map(int, input().split()))
  matrix.append(row)

for row in matrix:
  print(*row)