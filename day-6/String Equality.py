s1 = input().strip()
s2 = input().strip()
if len(s1) != len(s2):
    print("Not Equal")
else:
    equal = True
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            equal = False
            break
    print("Equal" if equal else "Not Equal")