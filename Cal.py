import time

qtn = input("Do you want add, substract, multiply, or divide? ")
time.sleep(1)
print("Processing Data..........")
time.sleep(1)
print("Loading..........")
time.sleep(1)
print("You want to ", qtn)

if qtn == "add":
    def Add():
       num1 = int(input("Enter number1 to add: "))

       time.sleep(1)
       print("Loading..........")
       time.sleep(1)

       num2 = int(input("Enter number2 to add: "))

       time.sleep(1)
       print("Loading..........")
       time.sleep(1)

       return print(num1 + num2)

    Add()
elif qtn == "substract":
    def Sub():
       num1 = int(input("Enter number1 to substract: "))

       time.sleep(1)
       print("Loading..........")
       time.sleep(1)

       num2 = int(input("Enter number2 to substract: "))

       time.sleep(1)
       print("Loading..........")
       time.sleep(1)

       return print(num1 - num2)

    Sub()
elif qtn == "multiply":
    def Mul():
        num1 = int(input("Enter number1 to multiply: "))

        time.sleep(1)
        print("Loading..........")
        time.sleep(1)
    
        num2 = int(input("Enter number2 to multiply: "))

        time.sleep(1)
        print("Loading..........")
        time.sleep(1)

        return print(num1 * num2)

    Mul()
elif qtn == "divide":
    def Div():
        num1 = int(input("Enter number1 to divide: "))

        time.sleep(1)
        print("Loading..........")
        time.sleep(1)
    
        num2 = int(input("Enter number2 to divide: "))

        time.sleep(1)
        print("Loading..........")
        time.sleep(1)

        return print(num1 / num2)

    Div()
else:
    print("Sorry :( computer did not understand what you wrote, please write any of these words add, substract, multiply, or divide")