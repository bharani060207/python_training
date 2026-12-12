s=int(input())
a=list(map(int,input().split()))
b=[]
for i in a:
  if i not in b:
    b.append(i)
for i in b:
  count=0
  for j in a:
    if i==j:
      count+=1
  print(i,"-",count,"times")    