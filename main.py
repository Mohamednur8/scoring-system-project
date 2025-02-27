def team(number1):
    if number1 == "1":
        print("welcome to the team side ")
        print("""

        1.Add team members/team 
        2.List teams members/team
        3.Delete team memeber
        4.Edit team member/ team name  """)
        number12= input(
            "please select a one of the options above.(enter the numbers next to it 1-4): ")








list_of_usenames = ["momo"]

list_of_passwords = ["123"]


def login_system():
    attempts = 3
    while attempts > 0:
        log_in_username = input("please enter your username: ")
        log_in_password = input("please enter password: ")

        if log_in_username in list_of_usenames:
            username_index = list_of_usenames.index(log_in_username)

            if log_in_password == list_of_passwords[username_index]:
                print("Access granted")
                print(f"welcome to the tournament {log_in_username}")
                break
            else:
                print("Incorrect password. Try again.")
        else:
            print("Username not found. Try again.")


login_system()




def menue():
    print("""
    1. participent 
    2. event  
    3. scoring system
    4 .exit """)
    num = input(
        "please select a one of the options above.(enter the numbers next to it 1-4): "
    )
    if num == "1":
        print("You have chosen participent ")
    elif num == "2":
        print("You have chosen event ")
    elif num == "3":
        print("You have chosen scoring system ")
    elif num == "4":
        print("you have chose to exit this program goodbye. ")
    else:
        print("make sure to pick between 1 and 4 ")
    return num



def participent(num):
    if num == "1":
        print("welcome to the participent side ")
        print("""

        1.teams 
        2.individuals
        3.back to menue
     """)
        number1= input(
            "please select a one of the options above.(enter the numbers next to it 1-4): "
        )
        return number1




        
        if number12 == "1":
            option = input(" team or individual ")
            if option == "team":
                file = open("team.txt", "a")
                for i in range(1, 5):
                    team_name = input(f"Enter the team name {i}: ")
                    for iw in range(1, 6):
                        team_member = input(f"enter team members {iw}: ")
                        file.write(team_member + "\n")
                    file.write(team_name + "\n" + "\n")
                file.close
                print(f"Team name '{team_name}' has been saved.")

        
        if number12 == "2":
            option2 = input("List out team or indivisual: ")
            if option2 == "team":
                file = open("team.txt", "r")
                print(file.read())
                file.close()
            if option2 == "indivisual":
                file = open("individual.txt", "r")
                print(file.read())
                file.close()

        
        if number12 == "3":
            edited_team = input(
                "please enter the team member/team name you would like to edit: ")
            edited = input(
                f"what would you like to change {edited_team} to:  ")
            with open("team.txt", "r") as file:
                lines = file.readlines()
                lines = [line.strip() for line in lines]
                with open("team.txt", "w") as file:
                    for i, line in enumerate(lines):
                        if line == edited_team:
                            lines[i] = edited
                        file.write("\n".join(lines))
                print(f"{edited_team} has been edited")
            


def indviduale(number1):
    if number1 == "2":
        print("welcome to the indviduale side ")
        print("""

        1.Add indviduale 
        2.List indviduale
        3.Delete indviduale
        4.Edit indviduale  """)
        number12= input(
            "please select a one of the options above.(enter the numbers next to it 1-4): ")
        if number12 == "1":
                file = open("individual.txt", "a")
                for i in range(1, 5):
                    indviduale_name = input(f"Enter the indviduale name {i}: ")
                    for iw in range(1, 6):
                        indviduale_member = input(f"enter indviduale members {iw}: ")
                        file.write(indviduale_member + "\n")
                    file.write(indviduale_name + "\n" + "\n")
                    print(f"indviduale name '{indviduale_name}' has been saved.")
                file.close




        if number12 == "2":
            deleted_individual = input(
                "please enter the indvisual you would like yo get rid of: "
            )
            with open("individual.txt", "r") as file:
                lines = file.readlines()
                with open("individual.txt", "w") as file:
                    for line in lines:
                        if line.strip("\n") != deleted_individual:
                            file.write(line)
                print(f"{deleted_individual} has been deleted")


        if number12 == "3":
            edited_individual = input(
                "please enter the individual you would like to edit: ")
            edited = input(
                f"what would you like to change {edited_individual} to:  ")
            with open("individual.txt", "r") as file:
                lines = file.readlines()
                lines = [line.strip() for line in lines]
                with open("individual.txt", "w") as file:
                    for i, line in enumerate(lines):
                        if line == edited_individual:
                            lines[i] = edited
                    file.write("\n".join(lines))
            print(f"{edited_individual} has been edited")
            




def event(num):
    if num == "2":
        print("welcome to the event")
        print("""
        1.creat event
        2.Display event
        3.edit event
        4.delete event
         """)
        num2 = input(
            "please select a one of the options above.(enter the numbers next to it 1-4): "
        )
        if num2 == "1":
            print("You have chosen create event ")
            event_side=input(" is the event for team or individual: (from 1/2)")

            if event_side == "1":
                event_type = input("please enter the event type athletic or academic (1/2): ")
                event_name = input("please enter the event name: ")
                if event_type == "1":
                    print("you have chosen to create an athletic event")
                    with open("team.txt", "r") as file:
                        teams=file.read()
                        print(teams)
                    with open("team_athletic.txt", "w") as file:
                        file.writelines(teams)
                        file.write(event_name + "\n"+ "\n" )
                    print(f" {event_name}' has been saved.")

                if event_type == "2":
                    print("you have chosen to create an academic event")
                    with open("team.txt", "r") as file:
                        teams=file.read()
                        print(teams)
                    with open("team_academic.txt", "w") as file:
                        file.writelines(teams)
                        file.write(event_name + "\n"+ "\n" )
                    print(f" {event_name}' has been saved.")

            if event_side == "2":
                event_type = input("please enter the event type athletic or academic: ")
                event_name = input("please enter the event name: ")
                if event_type == "1":
                    print("you have chosen to create an athletic event")
                    with open("individual.txt", "r") as f:
                        individual=f.read()
                        print(individual)
                    with open("individual_athletic.txt", "w") as f:
                        f.write(event_name + "\n"+ "\n" )
                        f.writelines(individual)
                    print(f" {event_name}' has been saved.")

                if event_type == "2":
                    print("you have chosen to create an academic event")
                    with open("individual.txt", "r") as file:
                        indvidual=file.read()
                        print(indvidual)
                    with open("individual_academic.txt", "w") as file:
                        file.write(event_name + "\n"+ "\n" )
                        file.write(indvidual)                        
                    print(f" {event_name}' has been saved.")



        if num2 == "2":
            print("You have chosen display event ")
            event_side=input(" is the event for team or individual enter from (1/2): ")
            if event_side == "1":
                event_type = input("please enter the event type athletic or academic: ")
                if event_type == "athletic":
                    print("you have chosen to display an athletic event")
                    file = open("team_athletic.txt", "r")
                    print(file.read())
                    file.close()
                if event_type ==  "academic":
                    print("you have chosen to display an academic event")
                    file = open("team_academic.txt", "r")
                    print(file.read())
                    file.close()
            if event_side == "individual":
                event_type = input("please enter the event type athletic or academic: ")
                if event_type == "athletic":
                    file = open("individual_athletic.txt", "r")
                    print(file.read())
                    file.close()
                if event_type == "academic":
                    file = open("individual_academic.txt", "r")
                    print(file.read())
                    file.close()

        if num2 == "3":
            print("you have chose edit event. ")
            event_side=input(" is the event for team or individual enter from 1/2: ")
            if event_side == "1":
                event_type = input("please enter the event type athletic or academic: ")
                event_name=input("please enter the event you would like to edit: ")
                edited_event=input("please enter the event name you would like to change it to: ")
                if event_type == "1":
                    with open("team_athletic.txt", "r") as file:
                        lines = file.readlines()
                        with open("team_athletic.txt", "w") as file:
                            for i, line in enumerate(lines):
                                if line.strip("\n") != event_name:
                                    file.write(line)
                                else:
                                    file.write(edited_event + "\n")
                    print(f"{event_name} has been edited")


                if event_type == "2":
                    with open("team_academic.txt", "r") as file:
                        lines = file.readlines()
                        with open("team_academic.txt", "w") as file:
                            for i, line in enumerate(lines):
                                if line.strip("\n") != event_name:
                                    file.write(line)
                                else:
                                    file.write(edited_event + "\n")
                    print(f"{event_name} has been edited")


            if event_side == "2":
                event_type = input("please enter the event type athletic or academic: ")
                event_name=input("please enter the event name you would like to edit: ")
                edited_event=input("please enter the event name you would like to change it to: ")
                if event_type == "1":
                    with open("individual_athletic.txt", "r") as file:
                        lines = file.readlines()
                        with open("individual_athletic.txt", "w") as file:
                            for i, line in enumerate(lines):
                                if line.strip("\n") != event_name:
                                    file.write(line)
                                else:
                                    file.write(edited_event + "\n")    
                    print(f"{event_name} has been edited")


                if event_type == "2":
                    with open("individual_academic.txt", "r") as file:
                        lines = file.readlines()
                        with open("individual_academic.txt", "w") as file:
                            for i, line in enumerate(lines):
                                if line.strip("\n") != event_name:
                                    file.write(line)
                                else:
                                    file.write(edited_event + "\n")
                        print(f"{event_name} has been edited")



        


while True:
    option = menue()
    if option == "1":
        number1 = participent(option)
        if number1 == "1":
            team(number1)
        elif number1 == "2":
            indviduale(number1)
    elif option == "2":
        event(option)
    elif option == "3":
        # Handle scoring system (you can implement this)
        pass
    elif option == "4":
        print("Exiting program. Goodbye!")
        break



