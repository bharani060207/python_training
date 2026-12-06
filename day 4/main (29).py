num = int(input())
if num == 0:
  print(1)
else:
  sum_num = 0
  while num > 0 :
    digit = num %10
    fact = 1
    for i in range(1,digit+1):
      fact=fact*i
    sum_num=sum_num+fact
    num=num//10
  print(sum_num)