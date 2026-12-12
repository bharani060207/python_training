list_2D=[]
for row in range(0,3):
  one_D_list=list(map(int,input().split()))
  list_2D.append(one_D_list)
for i in range(0,3):
  for j in range(i+1,3):
    list_2D[i][j],list_2D[j][i]=list_2D[j][i],list_2D[i][j]

for i in list_2D:
  print(*i)