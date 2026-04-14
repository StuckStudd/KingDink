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
        print("[1]Create project")
        project = int(input("Write your action : "))
        if project == "1":
            print("Write name project ")
            name_project = input("")
            time.sleep(1.2)
            data['project'] = name_project
            save_data()

            print("Add description to your project.")

            description_project = input("")

            data['description_project'] = description_project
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
