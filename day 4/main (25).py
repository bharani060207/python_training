n=int(input())
temp=n
power=len(str(n))
ams_no=0
while n>0:
  digit=n%10
  digit=digit**power
  ams_no=ams_no+digit
  n=n//10
if temp==ams_no:
  print("Armstrong Number")
else:
  print("Not Armstrong Number")