s=int(input())
a=list(map(int,input().split()))
b=0
j=0
for i in a:
  if i%2==0:
    b+=1
  else:
    j+=1
print(b,end=" ")
print(j)