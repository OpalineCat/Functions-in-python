def well_wishes () :
    print("Hello")
    print("How are you?")

well_wishes()

#Weather conditions

def weather(s) :
    if (s == "summer"):
        print("The temperature will be high")
    elif (s == "spring"):
        print("Thetemperature will be pleasent")
    else:
        print("The temperature will be low")

s = input("Enter the season")

weather(s)

#CALCULATOR

def add(p,q):
    return p + q
def subtract(p,q):
    return p - q
def multiply(p,q):
    return p * q
def divide(p,q):
    return p / q
def exponent(p,q):
    return p ** q
def modulo(p,q):
    return p % q


print("Welcome to the calculator!!")

print("a. Addition")
print("b. Subtraction")
print("c. Multiplication")
print("d. Division")
print("e. Exponent")
print("f. Modulo")

choice = input("Enter your choice of operation. a/b/c/d/e/f")

p = int(input("Enter the first number"))
q = int(input("Enter the second number"))

if(choice == "a"):
    print("addition:" , add(p,q))
elif(choice == "b"):
    print("subtraction:" , subtract(p,q))
elif(choice == "c"):
    print("multiplication:" , multiply(p,q))
elif(choice == "d"):
    print("division:" , divide(p,q))
elif(choice == "e"):
    print("exponent:" , exponent(p,q))
elif(choice == "f"):
    print("modulo:" , modulo(p,q))
else:
    print("Invalid choice letter")