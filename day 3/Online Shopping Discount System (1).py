amount = int(input())
if amount>10000:
    discount=amount*20/100
elif amount>=5000:
    discount=amount*10/100
elif amount>=2000:
    discount=amount*5/100
else:
    discount=0
bill=amount-discount
print(f"Discount Amount: {discount:.2f}")
print(f"Final Bill: {bill:.2f}")

