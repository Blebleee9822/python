

import random

def bmi_calculator():
    name = (input("What is your name?: "))
    weight_kg = int(input("What is your Body Weight?: "))
    height_cm = int(input("What is you Body Height?: "))

    height_m = height_cm / 100

    _equation_ = weight_kg / (height_m ** 2)
     
    print(f"Hello! {name}, this is you BMI: {_equation_}")

bmi_calculator()


#########################################
                
    
import random

def total_average():
    name = (input("Enter student name: "))
    mathscore = int(input("Enter Match score: "))
    englishscore = int(input("Enter English score: "))
    sciencescore = int(input("Enter Science score: "))

    addition_of_all_subj = mathscore + englishscore + sciencescore
    average = addition_of_all_subj / 3

    
    
    if average >= 90:
        grade = ("A")
    elif average >= 75:
        grade = ("B")
    elif average >= 60:
        grade = ("C")
    else:
        grade = ("F")

    print(f"Result")
    print(f"Name:{name}")
    print(f"Average:{average}")
    print(f"Grade:{grade}")
   
total_average()

###############################################

import random

def tax_calculation():

    products = {
        "Pancake" : 10,
        "Burger" : 25,
        "Cabbage" : 30
        }
    _tax_ = 0.12

    
    _choices_ = input("What product?(Pancake, Burger, Cabbage): ").lower()

    if _choices_ in products:

        _base_price = products[_choices_]

        tax_amount = _base_price * _tax_
        _total_ = tax_amount + _base_price


        print(f"The product {_choices_} is costing you {_base_price}")
        print(f"The total amount with Tax will be:{_total}")

tax_calculation()


###################################################

import random

def temperature_converter():

    ##variables##

    name = (input("What is your name?: "))
    temperature_values = {
        "Fahrenheit" : 
        





##########################################################################
import random
def system_input():
    name = input("What is your name?: ")
    email = input("What is your Email Address: ")
    amount = input("Enter Amount: ")
    ##equation##

    all_input = (f"Your name is {name}, with an email of {email}, money provided is {amount}")

    if name == "":
        print("Please put your name")
    elif "@" not in email:
        print("Email cannot be found")
    elif  not amount.isdigit():
        print("Put valid number")
    else:

        print(f"Hello {name}, can you confirm if your email is {email}, and the amount given is {amount}")
        confirm = input("Yes or No: ")
        if confirm == "yes":
            print("Thankyou")
        else:
            print("Please check your detials, and try again")
system_input()













    
