import json
import time
import os
from colorama import Fore, Style, init

with open("database.json", "r")as f:
    data = json.load(f)

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def save_data():
    with open("database.json", "w")as f:
        json.dump(data,f, indent=4)

print("Loading..")
time.sleep(1)
print("data loading..")
time.sleep(1)
print(Fore.GREEN + "Success!" + Style.RESET_ALL)

while True:
# Авторизация
    clear_console()
    if data['name'] == "":
        print("You dont have account. Login please")
        register = input("Write your login : ")
        time.sleep(2)
        data['name'] = register  # Сначала сохраняем
        print(Fore.LIGHTGREEN_EX + f"Success. Your login : {data['name']}" + Style.RESET_ALL) # Потом печатаем
        save_data()

    clear_console()
    if data['pass'] == "":
        print("Come up with a password")
        password = input("Write here : ")
        time.sleep(2)
        print(Fore.LIGHTGREEN_EX + "Success" + Style.RESET_ALL)
        data['pass'] = password
        save_data()

    if data['country'] == "":
        clear_console()
        print("Which country are you in?")
        country = input("Write here : ")
        data['country'] = country
        save_data()

    clear_console()
    print("Is the information correct?")
    print("###")
    print(f"Name : {data['name']}")
    print(f"Password : {data['pass']}")
    print(f"Country : {data['country']}")
    print("###")
    time.sleep(3)

    confirm = input("yes or no : ").strip().lower()

    if confirm == "yes":
        clear_console()
        print(f"Welcome {data['name']} to King Drink!")
        time.sleep(2.3)
        clear_console()
        break
    elif confirm == "no":
        data['name'] = ""
        data['pass'] = ""
        data['country'] = "" 
        save_data()
        continue

while True:
    print("King Drink!")
    print("#############")
    print("[1] Project")
    print(Fore.RED + "[2]I have a job" + Style.RESET_ALL)    
    print("[3]Profile")
    print("#######")

    action = input("Write your action : ")

    if action == "1":
        print("Write name your project  : ")
        project = input("")
        data['project'] = project
        save_data()

    elif action == '2':
        print("Write a your profession : ")
        proffesion = input("")
        data['profession'] = proffesion
        save_data()

    elif action == "3":
        class Profile:
            def __init__(self, project, profession):
                self.project = project
                self.profession = profession

            def show_info(self):
                print(f"Your project: {self.project}")
                print(f"Your profession: {self.profession}")

        # Safely get values (avoids KeyError)
        project = data.get('project', 'Not set')
        profession = data.get('profession', 'Not set')

        profile1 = Profile(project, profession)
        profile1.show_info()
