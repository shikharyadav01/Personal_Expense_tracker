# collect data from the user 
from datetime import datetime

date_formate = "%d-%m-%y"
CATEGORIES = {"I": " income", "E": "expense"}

def get_date(prompt, allow_default=False):
    date_str = input(prompt)
    if allow_default and not date_str:
        return datetime.today().strftime(date_formate)
    
    try:

        valid_date = datetime.strptime(date_str,date_formate)
        return valid_date.strftime(date_formate)
    except ValueError:
        print("invalid date formate. please enter the date in dd-mm-yy")
        return  get_date(prompt,allow_default)

def get_amount():
    try:
        amount = float(input("enter the amount: "))
        if amount <= 0 :
            raise ValueError("amount cannot be negative number. please enter valid amount ")
        return amount
    except ValueError as e:
        print(e)
        return get_amount()

def get_catagory():
    category = input("enter the category('I'for income 'E' for expense ):").upper()
    if category in CATEGORIES:
        return CATEGORIES[category]
    
    print("invalid category. please enter valid category")
    return get_catagory

def get_description():
    return input("enter a description")