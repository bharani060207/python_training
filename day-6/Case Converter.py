string=input()
upper=""
for i in string:
  i=ord(i)
  if i >=65 and i<=90:
    i=i+32
    i=chr(i)
    upper=i
print(upper)