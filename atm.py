balance=10000
amount=int(input("Enter the value"))
withdraw=int(input("Enter the withdraw amt"))
if (amount>0):
    print("suffient balance")
elif(amount/100):
    print("amt is multiply")
elif(balance>withdraw):
    print("eligible for withdraw")
elif(balance>=1000):
    print("eligible for withdrawal")
else:
    print("transaction error")
