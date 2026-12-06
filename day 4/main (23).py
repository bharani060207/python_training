num=int(input())
sign=1
if num<0:
  sign=-1
num=abs(num)  
rev = 0
while num>0:
    digit=num% 10
    rev=rev*10+digit
    num=num// 10
print(rev*sign)