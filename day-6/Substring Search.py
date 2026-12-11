text=input()
pattern=input()
found=False
for index in range(len(text)-len(pattern)+1):
  if text[index:index+len(pattern)]==pattern:
    found=True
    break
if found:
    print("YES")
else:
    print("NO")