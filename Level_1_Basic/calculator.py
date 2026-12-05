def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b == 0:
        return " b cannot be equal to zero"
    return a/b
num_1 = float(input("Enter the First Number:-"))
num_2 = float(input("Enter the Second Number:-"))

print("select the operation:-",end="")
print("1.Add 2.Subtract 3.Multiplication 4.Division")

choice = int(input("enter the choice of the operation:-"))
if choice >4 or choice < 1:
    print("invalid choice")

if choice == 1:
    result =  add(num_1,num_2)
elif choice == 2:
    result =  subtract(num_1,num_2)
elif choice == 3:
    result =  multiply(num_1,num_2)
elif choice == 4:
    result =  divide(num_1,num_2)

print("result :- ",result)