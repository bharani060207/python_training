n = int(input())

emp = {}

for i in range(n):
    id, name = input().split()
    emp[id] = name

unique = set(emp.values())

print(unique)