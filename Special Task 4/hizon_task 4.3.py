import datetime
from prettytable import PrettyTable 

original_pin = 1234
user_pin = original_pin

user = {
    'pin': user_pin,
    'balance': 2500
}

admin = {
    'admin1' : {
        "name" : "Jed",
        "password" : "admin123"
    },
    'admin2' : {
        "name" : "Mark",
        "password" : "pogiako"
    }
}

admin_table = PrettyTable(["Name", "Password", "Date", "Time", "Change"])
headers = ["Name", "Password", "Date", "Time", "Change"]

admin_log = []

def withdraw_cash():
    while True:
        amount = int(input("Enter Amount : "))
        if amount > user['balance']:
            print("Insufficient Amount : ")
        else:
            user['balance'] = user['balance'] - amount
            print(f"{amount} Pesos successfully widthdrawn your remaining balance is {user['balance']} Pesos")
            print('')
            return False

def balance_enquiry():
    print(f"Amount Left is {user['balance']} Peso")
    print('')

def admin_access():
    print('\n{} ADMIN ONLY! {}'.format("*" * 3, "*" * 3))

    while True:
        username = str(input("Enter Username: ").strip())
        password = str(input("Enter Password: ").strip())

        is_found = False

        for admin_key in admin:
            if username == admin[admin_key]['name'] and password == admin[admin_key]['password']:
                is_found = True
                change_pin()
                changelogs(username, password)

        if is_found:
            break
        else:
            print("ERROR! Invalid Username or Password!")
            
            while True:
                is_quit = str(input("Retry (Y/N)?: ")).upper()
                if is_quit == 'Y':
                    break
                elif is_quit == 'N':
                    return
                else:
                    print("ERROR! Invalid Response!")

def change_pin():
    print("\n{} Change User's Pin{}".format("*" * 3, "*" * 3))
    while True:
        print(f"User's current pin is: {user['pin']}")
        new_pin = int(input("New Pin: "))
        confirm_pin = int(input("Confirm New Pin: "))

        if new_pin == confirm_pin:
            user['pin'] = new_pin          
            print("Pin Successfuly Updated!")
            return
        else:
            print("ERROR! Pins do not match!")

def changelogs(username, password):
    now = datetime.datetime.now()
    current_date = now.strftime('%Y-%m-%d')
    current_time = now.strftime('%H-%M-%S')
    admin_table.add_row([username, password, current_date, current_time, "PIN CHANGE"])
    write_file()

def write_file():
    file = open("atm.txt", "w")
    file.write(str(admin_table))
    file.close()

def main():
    is_quit = False

    print('')
    print("Welcome to the Pythondex ATM")

    while True:
        try:
            pin = int(input('Enter your PIN Number: '))
            is_quit = False
            if pin == user['pin']:
                while is_quit == False:
                    print('\n{} Welcome User! {}'.format("*" * 3, "*" * 3))
                    print("What do you want to do?")
                    print(" ->Enter 1 to Widthdraw Cash \n ->Enter 2 for Balance Enquiry \n ->Enter 3 to End Transaction")
                    print("\n->Enter 4 to Enter Admin Panel (RESTRICTED)")

                    try:
                        query = int(input("\nSelect on the Menu list you want to do: "))

                        if query == 1:
                            withdraw_cash()
                        elif query == 2:
                            balance_enquiry()
                        elif query == 3:
                            print("Logging off...")
                            is_quit = True
                            break
                        elif query == 4:
                            admin_access()
                            continue
                        else:
                            print("ERROR! Please enter a correct value shown!bbb")
                    except Exception as e:
                        print(e)
                        print("ERROR! Please enter a correct value shown!")
            else:
                print("{}\nIncorrect Pin!\n{}".format("*"*10, "*"*10))
        except(ValueError):
            print("{}\nIncorrect Pin!\n{}".format("*"*10, "*"*10))

if __name__ == "__main__":
    main()