import json
import time
import os
from colorama import Fore, Style


with open("database.json", "r")as f:
    data = json.load(f)

def save_data():
    with open("database.json", "w")as f:
        json.dump(data, f, indent=4)

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')


print("loading..")
time.sleep(2)
print("data loading..")
time.sleep(2)
print(Fore.GREEN + "Success!" + Style.RESET_ALL)


if data['name'] == "":
    print("Write your username.")
    register = input("")
    print("Name cant be empty")

    data['name'] = register
    save_data()
else:
    print(Fore.GREEN + "Success!" + Style.RESET_ALL)

if data['pass'] == "":
    print("Create password.")
    register_password = input("")
    data['pass'] = register_password
    save_data()

time.sleep(2)

while True:
    clear_console()
    print("Welcome to KingDink.")
    print(f"Hello {data['name']}")
    time.sleep(3)
    print("Welcome to KingDink")
    clear_console()
    print(f"Name : {data['name']}")
    print("##########")
    print("[1]Create portfolio.")
    print("[2]Create Profile description")
    print("[3]My projects")
    print("[4]My profile")
    print("[5]My badge")
    print("[6]Active code to Badge")
    print(Fore.RED + "[7]I have job" + Style.RESET_ALL)
    print(Fore.GREEN + "[8]Learning " + Style.RESET_ALL)
    print("##########")
    
    try:
     while True:
      action = input("Write your choice : ")
      break
    except ValueError:
        print(Fore.RED + "Write only nummer." + Style.RESET_ALL)
        time.sleep(3)

    if action == "1":
        portfolio = input("Write portfolio here : ")
        data['portfolio'] = portfolio
        data['xp'] += 1
        save_data()
        continue

    elif action == "2":
        description = input("Write your discription : ")
        data['description'] = description
        data['xp'] += 1
        save_data()
        time.sleep(2)
        print(f"Your description : {data['description']}")
        time.sleep(2)
        continue

    elif action == "3":
       print("Write name project")
       project_name = input("")
       data['project'] = project_name
       print("Success")
       time.sleep(2)
       print("Write project description ")
       project_description = input("")
       data['desction_project'] = project_description
       print("Sucess")
       time.sleep(2)
       data['xp'] += 1
       clear_console()
       print("Project saved.")
       time.sleep(5)
       save_data()

    elif action == "4":
        class Profile:
    # 1. 'Магия' создания: сюда залетают данные, когда ты создаешь объект
            def __init__(self, name, portfolio, discription, project, project_description, badge,work,company,country):
                self.name = name  # Это атрибуты (свойства)
                self.portfolio = portfolio
                self.disctiprion = discription
                self.project = project
                self.badge = badge
                self.project_description = project_description
                self.work = work
                self.company = company
                self.country = country

    # 2. Метод (функция внутри класса), который выводит текст
            def show_info(self):
                clear_console()
                print("--- Profile ---")
                print(f"Name: {self.name}")
                print(f"Portfolio: {self.portfolio}")
                print(f"Discription : {self.disctiprion}")
                print(f"Your Project : {self.project}")
                print(f"Project Description : {self.project_description}")
                print(f"Badge {self.badge}")
                print(f"Work : {self.work}")
                print(f"Company : {self.company}")
                print(f"Country : {self.country}")
                data['xp'] += 1
                time.sleep(10.5)
                


        profile = Profile(f"{data['name']}", f"{data['portfolio']}", f"{data['description']}", f"{data['project']}", f"{data['desction_project']}", f"{data['badge']}", f"{data['work']}", f"{data['company']}", f"{data['country']}")

        

        profile.show_info()
    
    elif action == "5":
        print(f"Your badge {data['badge']}")
        print("[1] How to get badge?")
        try:
         while True:
          how_to_get_badge = int(input(""))
          break
        except:
           print("Only nummer.")
        
        if how_to_get_badge == 1:
           data['xp'] += 1
           print("1. Active in proggram [Activer]")
           print("2. Get Admin or developer role [Dev Team]")
           print("3. Secret role [???]")
           print("4. Found on Developers github")
           time.sleep(5)
    
    elif action == "6":
        data['xp'] += 1
        print("Activate your code here:")
        active_code = input()

        # сначала проверяем особый код
        if active_code == "sjK219sx":
            print("Write secret code:")
            secret = input()

            if secret == data['secret_code']:
                data['badge'] = "sjK219sx"
                print(f"Your badge: {data['badge']}")
                save_data()
            else:
                print("Wrong secret code")
                 
        # потом обычные коды
        elif active_code in data['code_to_badge']:
            data['badge'] = active_code
            print(f"Your badge: {data['badge']}")
            save_data()
        else:
            print("Invalid code")

        time.sleep(2)
    
    elif action == "7":
       data['xp'] += 1
       clear_console()
       print("Write your profession ")
       profession = input("")
       data['work'] = profession
       save_data()

       time.sleep(3)
       
       clear_console()
       print("Write company name ")
       company_register = input("")
       data['company'] = company_register
       save_data()

       time.sleep(3)

       clear_console()
       print("In whitch country is your company? ")
       country_company = input("")
       data['country'] = country_company
       save_data()
