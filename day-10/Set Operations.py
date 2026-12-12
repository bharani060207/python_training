size=int(input())
se=set(map(int,input().split()))
size2=int(input())
se2=set(map(int,input().split()))
u=se|se2
i=se&se2
d=se-se2
sd=se^se2
print("Union:",*u)
print("Intersection:",*i)
print("Difference (A - B):",*d)
print("Symmetric difference:",*sd)
