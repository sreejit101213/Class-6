a = 10
b = 12
c = 0

if a and b and c:
    print("All the numbers have boolean value as True")
else:
    print("Atleast one of the numbers have boolean value as False")

a = 10
b = -10
c = 0

if a or b or c:
    print("Either one of the numbers is greater than 0")
else:
    print("No number is greater than 0")

if b > 0 or c > 0:
    print("Either b or c is greater than 0")
else:
    print("Neither b nor c is greater than 0")