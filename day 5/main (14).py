n=input()
m=0
f=0
for i in range(10):
    c=n.count(str(i))
    if c>m:
        m=c
        f=i
print(f)
