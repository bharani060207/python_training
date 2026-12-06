n=int(input())

a=list(map(str,input().split()))

if len(a)==n:
    bat=30
    for i in range(len(a)):
        if bat==100:
            break
        if a[i]=='C':
            bat=min(100,bat+10)
        elif a[i]=='U':
            bat=max(0,bat-15)
        elif a[i]=='S':
            break
    print("Final Battery:",bat,"%")
else:
    print("Invalid Input")
        
        
