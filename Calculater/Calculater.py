import math 
try:

    num1 = float (input("Enter 1st number..."))
    num2 = float(input("Enter 2nd number..."))
except ValueError:
    print ("Enter a valid input ")



def add(num1, num2):
    return num1+num2
def sub(num1, num2):
    return num1-num2
def mul(num1, num2):
    return num1*num2
def div(num1, num2):
    try:
       return num1/num2
    except ZeroDivisionError:
        return "Error: Cant devide by Zero"
def power(num1, num2):
    if num1 <0 and not num2.is_integer():
        return "Error: Negetive number with decimal power can't define"
    try: 
        return num1**num2
    except ZeroDivisionError:
        return "Error: cant define power of zero"
    except OverflowError:
        return "Power is too big "
print ("PLease select operation -\n"
       "1. Addition \n"
       "2. Substraction \n"
       "3. Multiply \n"
       "4. Divide \n"
       "5. Power \n")

choice = int(input("Select option (1-5): "))  
if choice ==1:
    print (num1,"+", num2, "=" ,add(num1,num2))
elif choice ==2:
    print (num1,"-", num2, "=", sub(num1,num2))
elif choice ==3:
    print (num1,"*", num2, "=" ,mul(num1,num2))
elif choice ==4:
    print (num1,"/", num2, "=", div(num1,num2))
elif choice ==5:
    print (num1,"**", num2, "=" ,power(num1,num2))
else: 
    print ("Enter a valid choice")


