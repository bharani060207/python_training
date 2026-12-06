n=int(input())
p=str(n)
count=0
if len(p)==6:
    if int(p[0])!=int(p[5]):
        s=0
        for i in range(0,len(p)):
           s=s+int(p[i])
        if s%3==0:
            
            for i in range(0,len(p)):
                if int(p[i])%2==0:
                    count+=1
if count>=2:
    print("valid Transaction ID")    
else:
    print("Invalid Transaction ID")
