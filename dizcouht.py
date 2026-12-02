amount=int(input("enter the amount"))
if amount>10000:
    print("20% discount eligible")
elif (amount <10000<5000):
    print("10% discount")
elif (amount <5000<2000):
    print("5% discount")
else:
    print("no discount")
