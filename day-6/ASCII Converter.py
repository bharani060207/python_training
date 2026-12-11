time=int(input())
for i in range(time):
  operation=input()
  if operation=="ENCODE":
    string=input()
    for ch in string:
      print(ord(ch),end=" ")
  else:
    asciivalue=list(map(int,input().split()))
    for a in asciivalue:
      print(chr(a),end="")
  print()