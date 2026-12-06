n=int(input())
p=str(n)
k=False
j=False
if len(p)==4:
    if len(set(p))!=1:
            if int(p[0])+int(p[1])!=int(p[2])+int(p[3]):
                for i in range(0,len(p)):
                    if int(p[i])%2==0:
                        k=True
                for i in range(0,len(p)):
                    if int(p[i])%2!=0:
                        j=True
if k==True and j==True:
    print("Secure PIN ")
else:
    print("Weak PIN ")
                
        
        
