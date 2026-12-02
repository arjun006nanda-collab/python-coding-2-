#if
age=20
if age>=18:
    print("eligible to vote")

#if-else
a = 4
if a % 2 == 0:
    print("even number")
else:
    print("odd number")
    
#if-elif-else
mark = 90
if mark >= 90:
    print("A grade")
elif mark >= 80:
    print("B grade")
elif mark >= 70:
    print("C grade")
else:
    print("Fail")
    
#nested
usename=input("enter username:")
password=input("enter password")

if username=="admin":
    if password=="12345":
        print("login sucessful")
else:
     print("invalid password")
else:
     print("invalid username")

    
