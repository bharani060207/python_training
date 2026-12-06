s=int(input())
n=str(s)
m=0
f=0
for i in range(10,-1,-1):
    c=n.count(str(i))
    if c>m:
        m=c
        f=i
if m==1:
  print(-1)
else:
  print(f)
