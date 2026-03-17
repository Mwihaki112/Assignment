#validation.py
import re

#Validate email address
def validate_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern, email):
        return "Valid email address."
    else:
        return "Invalid email address." 
    
#Validate phone number
def validate_phone_number(phone):
    pattern = r"^07\d{8}$"
    if re.match(pattern, phone):
        return "Valid phone number."
    else:
        return "Invalid phone number."
    
#Validate password
def validate_password(password):
    if len(password) >= 8:
        return "Valid password."
    
    #Must contain letters and numbers
    if re.search(r"[A-Za-z]", password) and re.search(r"\d", password):
        return "Valid password."
    else:
        return "Invalid password."
    
    #Test inputs
email = input("Enter an email address: ")
phone = input("Enter a phone number: ") 
password = input("Enter a password: ")

#Output validation results
print("Email Address:", validate_email(email))
print("Phone Number:", validate_phone_number(phone))
print("Password:", validate_password(password))