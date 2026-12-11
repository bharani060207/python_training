words = input().split()
initials = [w[0].upper() for w in words]
print(".".join(initials))