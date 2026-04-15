import json
import time
import os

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
print("Success.")


if data['name'] == "":
    print("Write your username.")
    register = input("")
    data['name'] = register
    save_data()
else:
    print("Success.")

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
    print("##########")
    
    try:
     while True:
      action = input("Write your choice : ")
      break
    except ValueError:
        print("Write only nummer.")

    if action == "1":
        portfolio = input("Write portfolio here : ")
        data['portfolio'] = portfolio
        save_data()
        continue

    elif action == "2":
        description = input("Write your discription : ")
        data['description'] = description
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
       clear_console()
       print("Project saved.")
       time.sleep(5)
       save_data()

    elif action == "4":
        class Profile:
    # 1. 'Магия' создания: сюда залетают данные, когда ты создаешь объект
            def __init__(self, name, portfolio, discription, project, project_description):
                self.name = name  # Это атрибуты (свойства)
                self.portfolio = portfolio
                self.disctiprion = discription
                self.project = project
                self.project_description = project_description

    # 2. Метод (функция внутри класса), который выводит текст
            def show_info(self):
                clear_console()
                print("--- Profile ---")
                print(f"Name: {self.name}")
                print(f"Portfolio: {self.portfolio}")
                print(f"Discription : {self.disctiprion}")
                print(f"Your Project : {self.project}")
                print(f"Project Description : {self.project_description}")
                time.sleep(10.5)
                


        profile = Profile(f"{data['name']}", f"{data['portfolio']}", f"{data['description']}", f"{data['project']}", f"{data['desction_project']}")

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
           print("1. Active in proggram [Activer]")
           print("2. Get Admin or developer role [Dev Team]")
           print("3. Secret role [???]")
           time.sleep(5)
