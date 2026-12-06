import math
a,b=map(int,input().split())
h=False

for i in range(a,b+1):
  n=i
  t=0
  if n==0:
    t=math.factorial(0)
  while n>0:
    p=n%10
    t=t+math.factorial(p)
    n=n//10
  if i==t:
    h=True
    print(i,end=" ")
if h==False:
  print(-1)
