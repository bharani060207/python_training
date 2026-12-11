sen = input()
list = sen.split()
for word in list:
  print(word[::-1],end=" ")