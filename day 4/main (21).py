num = abs(int(input()))
if num == 0:
  print(0)
else:
  min_val = 10
  while num >0:
    digit = num % 10
    if digit < min_val:
      min_val = digit
    num = num//10
  print(min_val)
  
  