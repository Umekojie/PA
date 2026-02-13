"""Stages of life
Josephine Cattell
this program will be an if-elif-else chain to determing the stages of life
2/13/2026"""

age = int(input("Please enter age."))
if age<2:
    print("This person is a baby.")
elif age<4:
    print("This person is a toddler.")
elif age>=4 and age<13:
    print("This person is a kid")
elif age>=13 and age<20:
    print("This person is a teenager.")
elif age>=20 and age<65:
    print("This person is an adult.")
else age>=65:
    print("This person is an elder.")