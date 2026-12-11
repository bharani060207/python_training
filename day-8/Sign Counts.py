s=int(input())
a=list(map(int,input().split()))
b=0
j=0
g=0
for i in a:
  if i>0:
    b+=1
  elif i<0:
    j+=1
  elif i==0:
    g+=1
print(b,j,g)