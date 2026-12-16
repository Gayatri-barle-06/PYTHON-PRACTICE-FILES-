def addition(a, b):
    return a + b

def subtraction(aa, bb):
    return aa - bb

def divition(aaa, bbb):
    return aaa / bbb 

def multiply(aaaa, bbbb):
    return aaaa * bbbb 

while True:
    num1 = float(input("enter number: "))
    opraters = input("enter opraters to perform task: ")
    num2 = float(input("enter number: "))
    if opraters == "+":
        print(addition(num1, num2))
        againe = input("are you perform the task again? : " )
        if againe.lower() == "yes":
            continue
        else:
            print("ok, thank you for visit")
            break
    elif opraters == "-":
        print(subtraction(num1, num2))
        againe = input("are you perform the task again? : ")
        if againe.lower() == "yes":
            continue
        else:
            print("ok, thank you for visit")
            break
    elif opraters == "/":
       print(divition(num1,  num2))
       againe = input("are you perform the task again? : " )
       if againe.lower() == "yes":
            continue
       else:
            print("ok, thank you for visit")
            break
    elif opraters == "*":
       print(multiply(num1, num2))
       againe = input("are you perform the task again? : " )
       if againe.lower() == "yes":
            continue
       else:
            print("ok, thank you for visit")
            break
    else:
       print("enter valide number...")
       againe = input("are you perform the task again? : " )
       if againe.lower() == "yes":
        continue
       else:
        print("ok, thank you for visit")
        break
