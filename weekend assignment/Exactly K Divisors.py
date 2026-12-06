n,k=map(int,input().split())
while True:
    n+=1
    c=0
    for i in range(1,int(n**0.5)+1):
        if n%i==0:
            if i==n//i:
                c+=1
            else:
                c+=2

    if c==k:
        print(n)
        break
