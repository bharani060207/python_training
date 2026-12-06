a,n=map(int,input().split())
h=False
for i in range(a,n+1):
  c=0
  for j in range(1,i):
    if i%j==0:
      c=c+j
  if i==c:
    h=True
    print(i,end=" ")
if h==False:
  print("No perfect numbers")
