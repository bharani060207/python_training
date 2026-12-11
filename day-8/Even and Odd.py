size=int(input())
li=list(map(int,input().split()))
even=[]
odd=[]

for i in li :
  if i % 2==0 :
    even.append(i)
  else :
    odd.append(i)
  
if len(even)==0:
  print("Even: NONE")
else :
  print("Even:",*even)

if len(odd)==0:
  print("Odd: NONE")
else :
  print("Odd:",*odd)