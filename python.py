import os

password = "12345"   # security issue (hardcoded password)

def login(user):
    if user == "admin":
        print("Welcome Admin")
    else:
        print("Access Denied")

def calculate(a, b):
    return a/b   # issue: no zero check

login("admin")
print(calculate(10, 0))  # runtime problem