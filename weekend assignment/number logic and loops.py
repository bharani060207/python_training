a,b=map(int,input().split())
print("number:")
p=False
g=[]
for i in range(a,b+1):
    if i%3==0 and i%5==0:
        p=True
        g.append(i)
if p==False:
    print("no value")
else:
    for i in range(0,len(g)):
        print(g[i],end=" ")
count3=0
for i in range(a,b+1):
    if i%3==0 and i%5!=0:
        count3+=1
print("divisible by 3:",count3)
count5=0
for i in range(a,b+1):
    if i%5==0 and i%3!=0:
        count5+=1
print("divisible by 5:",count5)
print("sum of both values divisible by 3 and 5:",sum(g))
        
    
        
        
