size=int(input())
lis=list(map(int,input().split()))
add=int(input())
lis.append(add)
pos,ins=map(int,input().split())
lis.insert(ins,pos)
rem=int(input())
lis.remove(rem)
for i in lis:
  print(i,end=" ")

