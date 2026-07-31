import json
import os
import re

class PasswordManager:
    test = []
    def SavePassword(self):
        try:
            if os.path.exists('password.json'):
                with open('password.json', 'r') as f:
                    password = json.load(f)
                    passwords = input("Enter your password  ")
                with open('password.json', 'w+') as f:
                    password.append(passwords)
                    json.dump(password, f, indent=4)
                print('Password saved Successfully')
            else:
                with open('password.json', 'r+') as f:
                    password = json.load(f)
                    passwords = input("Enter your password  ")
                with open('password.json', 'a+') as f:
                    password.append(passwords)
                    json.dump(password, f, indent=4)
                print('Password saved Successfully')
        except (ValueError):
            print("Invalid Password ")
    def SearchPassword(self):
        try:
            if not os.path.exists('password.json'):
                print("File where you're password is stored doesn't exist ")
            else:
                with open('password.json', 'r+') as f:
                    password = json.load(f)
                    passwords = input("Enter the password you want to search  ")
                    story = re.findall(passwords, password)
                if story:
                 print("Password Found ")
                else:
                    print("Password not found ")
        except (ValueError):
            print("Invalid Password ")
    def DeletePassword(self):
        try:
            if not os.path.exists('password.json'):
                print("File where you're password is stored doesn't exist ")
            else:
                with open('password.json', 'r+') as f:
                    password = json.load(f)
                    passwords = input("Enter the password you want to delete  ")
                with open('password.json', 'w+') as f:
                    test = [tests for tests in password if tests != passwords]
                    json.dump(test, f, indent=4)
                    print('Password deleted Successfully')
        except (ValueError):
            print("Invalid Password ")
    def ShowAllPasswords(self):
        if not os.path.exists('password.json'):
            print("File where you're password is stored doesn't exist ")
        else:
          with open('password.json', 'r+') as f:
              password = json.load(f)
              print(password)
    def EditPassword(self):
        try:
            if not os.path.exists('password.json'):
                print("File where you're password is stored doesn't exist ")
            else:
                with open('password.json', 'r+') as f:
                    password = json.load(f)
                    passwords = input("Enter the password you want to edit ")
                    New_Password = input("Enter the new password ")
                with open('password.json', 'w+') as f:
                    json.dump(password, f, indent=4)

                for i in range(len(password)):
                    if password[i] == passwords:
                        password[i] = New_Password
                password.append(passwords)
                print('Password Saved Successfully')
        except(ValueError):
            print("Invalid Password ")


class SocialMedia(PasswordManager):
    def ChooseSocialMedia(self):
        print("Choose Social Media (1-7) ")
        print("1. Facebook ")
        print("2. Instagram ")
        print("3. Twitter ")
        print("4. YouTube ")
        print("5. linkedin ")
        print("6. Github ")
        print("7. Exit")
    def PasswordAction(self):
        print("What do you want to do (1-6) : 😊😊😊 ")
        print("1. Save Password ")
        print("2. Search Password ")
        print("3. Delete Password ")
        print("4. Edit Password ")
        print("5. Show Password ")
        print("6. Exit")

print("\\\\\\\\\\\\\\\\\\Welcome to Password Manager///////////////////")
person = SocialMedia()
person.ChooseSocialMedia()
while True:
    choice = int(input("Choose a social media  "))
    if choice == 1:
        print("You chose Facebook ")
        person.PasswordAction()
        option = int(input())
        if option == 1:
            person.SavePassword()
        elif option == 2:
            person.SearchPassword()
        elif option == 3:
            person.DeletePassword()
        elif option == 4:
            person.EditPassword()
        elif option == 5:
            person.ShowAllPasswords()
        elif option == 6:
            break
    elif choice == 2:
        print("You chose Instagram ")
        person.PasswordAction()
        option = int(input())
        if option == 1:
            person.SavePassword()
        elif option == 2:
            person.SearchPassword()
        elif option == 3:
            person.DeletePassword()
        elif option == 4:
            person.EditPassword()
        elif option == 5:
            person.ShowAllPasswords()
        elif option == 6:
            break
    elif choice == 3:
        print("You chose Twitter ")
        person.PasswordAction()
        option = int(input())
        if option == 1:
            person.SavePassword()
        elif option == 2:
            person.SearchPassword()
        elif option == 3:
            person.DeletePassword()
        elif option == 4:
            person.EditPassword()
        elif option == 5:
            person.ShowAllPasswords()
        elif option == 6:
            break
    elif choice == 4:
        print("You chose YouTube ")
        person.PasswordAction()
        option = int(input())
        if option == 1:
            person.SavePassword()
        elif option == 2:
            person.SearchPassword()
        elif option == 3:
            person.DeletePassword()
        elif option == 4:
            person.EditPassword()
        elif option == 5:
            person.ShowAllPasswords()
        elif option == 6:
            break
    elif choice == 5:
        print("You chose LinkedIn ")
        person.PasswordAction()
        option = int(input())
        if option == 1:
            person.SavePassword()
        elif option == 2:
            person.SearchPassword()
        elif option == 3:
            person.DeletePassword()
        elif option == 4:
            person.EditPassword()
        elif option == 5:
            person.ShowAllPasswords()
        elif option == 6:
            break
    elif choice == 6:
        print("You chose Github ")
        person.PasswordAction()
        option = int(input())
        if option == 1:
            person.SavePassword()
        elif option == 2:
            person.SearchPassword()
        elif option == 3:
            person.DeletePassword()
        elif option == 4:
            person.EditPassword()
        elif option == 5:
            person.ShowAllPasswords()
        elif option == 6:
            break
    elif choice == 7:
        print("_________Thank you for using Password Manager_________")
        break