n=abs(int(input()))
oddsum=0
evensum=0
while n>0:
  digit=n%10
  if digit%2==0:
    evensum+=digit
  else:
    oddsum+=digit
  n=n//10
print(f"Sum of even digits={evensum}")  
print(f"Sum of odd digits={oddsum}")