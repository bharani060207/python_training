a=list(map(int,input().split()))
c=0
o=1
for i in a:
  c+=i
for i in a:
  o*=i
print(c)
print(o)