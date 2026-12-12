n=int(input())
a=set(map(int,input().split()))
m=int(input())
b=set(map(int,input().split()))
c=sorted(a&b)
print("{",end="")
for i in range(len(c)):
    print(c[i],end="")
    if i!=len(c)-1:
        print(", ",end="")
print("}")