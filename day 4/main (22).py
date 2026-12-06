num=abs(int(input()))
maxval=secmax=-1
if num==0:
  print("-1")
else:
  while num>0:
    digit=num%10
    if digit>maxval:
      secmax=maxval
      maxval=digit
    elif digit<maxval and digit>secmax:
      secmax=digit
    num=num//10
  print(secmax)  