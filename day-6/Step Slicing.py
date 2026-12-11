t_case=int(input())
for i in range(1,t_case+1):
  string,step=input().split()
  step=int(step)
  print(string[::step])