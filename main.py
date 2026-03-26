import json
import os
import hashlib

FILE = "passwords.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_data():
    if not os.path.exists(FILE):
        return {}
    with open(FILE,"r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE,"w") as f:
        json.dump(data,f,indent=4)

def add_account():
    site = input("Enter site name: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    data = load_data()
    data[site] = {
        "username": username,
        "password": hash_password(password)
    }

    save_data(data)
    print("Account saved!")

def view_accounts():
    data = load_data()

    if not data:
        print("No accounts saved")
        return

    for site in data:
        print("Site:",site," Username:",data[site]["username"])

def search_account():
    site = input("Enter site name: ")
    data = load_data()

    if site in data:
        print("Username:",data[site]["username"])
        print("Password hash:",data[site]["password"])
    else:
        print("Account not found")

while True:

    print("\n1 Add Account")
    print("2 View Accounts")
    print("3 Search Account")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice=="1":
        add_account()

    elif choice=="2":
        view_accounts()

    elif choice=="3":
        search_account()

    elif choice=="4":
        break

    else:
        print("Invalid choice")
