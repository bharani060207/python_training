num = int(input())
if num<0:
  print("NO")
else:
  temp=num
  rev=0
  while temp>0:
    digit=temp%10
    rev=rev*10+digit
    temp=temp//10
  if num==rev:
    print("YES")
  else:
    print("NO")