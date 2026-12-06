p = input()
if (len(p)>=8 and any(i.isupper() for i in p) and any(i.islower() for i in p) and any(i.isdigit() for i in p) and
any(i in "@#$!" for i in p)):
    print("Strong Password")
else:
    print("Weak Password")
