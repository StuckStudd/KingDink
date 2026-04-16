import json
import time
import os
from colorama import Fore, Style

# Load data safely
try:
    with open("database.json", "r") as f:
        data = json.load(f)
except:
    data = {}

# Ensure keys exist
data.setdefault('name', "")
data.setdefault('pass', "")
data.setdefault('country', "")
data.setdefault('project', "")
data.setdefault('profession', "")

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def save_data():
    with open("database.json", "w") as f:
        json.dump(data, f, indent=4)

class Profile:
    def __init__(self, project, profession):
        self.project = project
        self.profession = profession

    def show_info(self):
        print(f"Your project: {self.project or 'Not set'}")
        print(f"Your profession: {self.profession or 'Not set'}")

print("Loading..")
time.sleep(1)
print("data loading..")
time.sleep(1)
print(Fore.GREEN + "Success!" + Style.RESET_ALL)

# --- AUTH ---
while True:
    clear_console()

    if not data['name']:
        print("You dont have account. Login please")
        data['name'] = input("Write your login: ")
        save_data()

    if not data['pass']:
        print("Come up with a password")
        data['pass'] = input("Write here: ")
        save_data()

    if not data['country']:
        print("Which country are you in?")
        data['country'] = input("Write here: ")
        save_data()

    clear_console()
    print("Is the information correct?")
    print("###")
    print(f"Name: {data['name']}")
    print(f"Password: {data['pass']}")
    print(f"Country: {data['country']}")
    print("###")

    confirm = input("yes or no: ").strip().lower()

    if confirm == "yes":
        print(f"Welcome {data['name']} to King Drink!")
        time.sleep(2)
        break
    else:
        data['name'] = ""
        data['pass'] = ""
        data['country'] = ""
        save_data()

# --- MENU ---
while True:
    clear_console()
    print("King Drink!")
    print("#############")
    print("[1] Project")
    print(Fore.RED + "[2] I have a job" + Style.RESET_ALL)
    print("[3] Profile")
    print("#######")

    action = input("Write your action: ")

    if action == "1":
        clear_console()
        data['project'] = input("Write your project: ")
        save_data()

    elif action == "2":
        clear_console()
        data['profession'] = input("Write your profession: ")
        save_data()

    elif action == "3":
        clear_console()
        profile = Profile(data.get('project'), data.get('profession'))
        profile.show_info()
        input("\nPress Enter to continue...")
