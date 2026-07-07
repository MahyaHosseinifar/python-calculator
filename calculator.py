def menu():
    print("------------------------------------")
    print("calculator")
    print("1_ +")
    print("2_ -")
    print("3_ /")
    print("4_ *")
    print("5_Exit")

def sum():
    total = 0
    while True:
        num = input("Enter your numbers (for exit enter 'e'): ")
        if num.lower() == "e":
            break
        else:
            total += int(num)
    print("Sum = " , total)

def sub():
    sub = 0
    num1 = int(input("Enter num 1: "))
    num2 = int(input("Enter num 2: "))
    sub = num1 - num2
    print("Sub = ", sub)
    
def div():
    div = 0
    num1 = int(input("Enter num 1: "))
    num2 = int(input("Enter num 2: "))
    if num2 == 0:
        print("Division by zero is invalid.")
    else:
        div = num1 / num2
        print("div = ", div)

def mul():
    mul = 1
    while True:
        num = input("Enter your numbers (for exit enter 'e'): ")
        if num.lower() == "e":
            break
        else:
            mul *= int(num)       
    print("Mul = " , mul)


while True:
    
    menu()
    choice = input("Choose:")

    if choice == "1":
        print("Entered option 1")
        sum()
    elif choice == "2":
        print("Entered option 2")
        sub()
    elif choice == "3":
        print("Entered option 3")
        div()
    elif choice == "4":
        mul()
    elif choice == "5":
        break
    else:
        print("Invalid")

