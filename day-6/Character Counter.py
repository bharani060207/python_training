sen=input()
upper=0
lower=0
num=0
spec=0
for i in sen:
  if ord(i)>=65 and ord(i)<=90:
    upper+=1
  elif ord(i)>=97 and ord(i)<=122:
    lower+=1
  elif ord(i)>=48 and ord(i)<=57:
    num+=1
  else:
    spec+=1
print(upper)
print(lower)
print(num)
print(spec)