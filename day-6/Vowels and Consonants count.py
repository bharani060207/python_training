text=input().lower()
vcount=0
ccount=0
for i in text:
  if i in "aeiou":
    vcount+=1
  elif(ord(i)>=97 and ord(i)<=122) and (i not in "aeiou"):
    ccount+=1
  else:
    pass
print(vcount,ccount,sep=" ")