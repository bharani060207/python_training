string=input()
dic={}
 # if i in dic :
  #   dic[i]=dic[i]+1
  # else :
  #   dic[i]=1
for i in string :
  if i!=' ':
   dic[i]=dic.setdefault(i,0)+1
  
for i in dic :
  print(i,dic[i])