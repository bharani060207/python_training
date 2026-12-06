tot=0
count=0
while True:
    c=int(input())

    match c:
        case 1:
            tot+=120
            count+=1
        case 2:
            tot+=250
            count+=1
        case 3:
            tot+=100
            count+=1
        case 4:
            tot+=80
            count+=1
        case 5:
            break
        case _:
            continue

dis=0

if tot>500:
    dis=tot*0.10

bill=tot-dis

print("Total Items:",count)
print("Total Bill:",tot)
print("Discount:",int(dis))
print("Final Bill:",int(bill))
