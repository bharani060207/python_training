n=int(input())
if n<=1:
  print("Not Prime Number")
else:
  count=0
  for  x  in range(1,n+1):
    if n%x==0:
      count+=1
  print("Prime Number"if count==2 else"Not Prime Number" )  
  
