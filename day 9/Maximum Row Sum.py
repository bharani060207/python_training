rows = []
while len(rows) < 4:
  line = input().strip()
  if line:
    nums = [int(x) for x in line.split()]
    rows.append(nums[:3])

max_total = None
best_student = 1

for idx, student_marks in enumerate(rows):
  total = 0
  for mark in student_marks:
    total += mark

  if max_total is None or total > max_total:
    max_total = total
    best_student = idx + 1

print(best_student)