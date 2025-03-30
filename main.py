def team(number1):
    if number1 == "1":
        print("\n===== TEAM MANAGEMENT =====")
        print("welcome to the team side ")
        print("""

        1.Add team members/team 
        2.List teams members/team
        3.Delete team memeber
        4.Edit team member/ team name  """) 
        number12= input(
            "please select a one of the options above.(enter the numbers next to it 1-4): ")

        if number12 == "1":
            print("you have selected to add a team member/teamname ")
            side=input(""" 
        1.Add team name 
        2.Add team members 

        please enter from the options above (enter the numbers next to it 1-2): """)#asks user if they want to add a team name or a team member
            if side == "1":
                for i in range(1, 5):
                    team_name = input(f"Enter the team name {i}: ")#asks user to enter the team members names and then saves them in a file called team_name.txt
                    with open("team_name.txt", "a") as file:
                        file.write(team_name + "\n")
                        print("Team name added successfully!")
            if side == "2":
                    for iw in range(1, 21):
                        with open("team.txt", "a") as file:
                            team_member = input(f"enter team members {iw}: ")
                            file.write(team_member + "\n")
                        print(f"Team name '{team_member}' has been saved.")#asks user to enter the team members names and then saves them in a file called team.txt
        if number12 == "2":
            side1=input("""
        1.List team name 
        2.List team members

        please enter from the options above (enter the numbers next to it 1-2):
            """) 
            if side1 == "1":
                with open("team_name.txt", "r") as file:
                    team_names = file.read()
                    print(f"Team names: \n {team_names}")#lists out the team names in the file team_name.txt
            if side1 == "2":
                print("this is the team memeber list")
                with open("team.txt", "r") as file:
                    team_memebers = file.read()
                    print(f"team_memebers: \n {team_memebers}")#lists out the team names in the file team.txt
        if number12 == "3":
            print("  you have selected to delete a team member")
            deleted_team = input(
                "  please enter the team you would like you get rid of: ")
            with open("team.txt", "r") as file: #opens file in read mode
                lines = file.read()
                with open("team.txt", "w") as file:  #opens file in write mode
                    for line in lines:
                        if line.strip("\n") != deleted_team: #if the line is not equal to the deleted team it will be printed
                            file.write(line)
                print(f"{deleted_team} has been deleted")#asks user to enter the team they want to delete and then deletes it from the file team.txt

        if number12 == "4":
            print("you have selected to edit a team member/team name")
            side3=input("""
        1.edit team name 
        2.edit team members

        please enter from the options above (enter the numbers next to it 1-2):
            """)
            if side3 == "1":
                edited_team_name = input(
                    "  please enter the team name you would like to edit: ")
                edited_name = input(
                    f"  what would you like to change {edited_team_name} to:  ")
                with open("team_name.txt", "r") as file:
                    lines = file.readlines()
                    lines = [line.strip() for line in lines]#reads the file team_name.txt and then removes the new line character
                for i, line in enumerate(lines):
                    if line == edited_team_name:
                        lines[i] = edited_name
                with open("team_name.txt", "w") as file:
                    file.write("\n".join(lines))#writes the edited team name to the file team_name.txt

                print(f"{edited_team_name} has been edited to {edited_name}")
            if side3 == "2":    
                edited_team = input(
                    "  please enter the team member you would like to edit: ")
                edited = input(
                    f"  what would you like to change {edited_team} to:  ")
                with open("team.txt", "r") as file:
                    lines = file.readlines()
                    lines = [line.strip() for line in lines]#reads the file team.txt and then removes the new line character
                    with open("team.txt", "w") as file:
                        for i, line in enumerate(lines):
                            if line == edited_team:
                                lines[i] = edited
                    with open("team.txt", "w") as file:
                        file.write("\n".join(lines))#writes the edited team  to the file team.txt

                    print(f"{edited_team} has been edited")









list_of_usenames = ["momo"]

list_of_passwords = ["123"]


def login_system():
    attempts = 0
    while attempts < 5 :
        log_in_username = input("please enter your username: ")
        log_in_password = input("please enter password: ")

        if log_in_username in list_of_usenames:
            username_index = list_of_usenames.index(log_in_username)#checks if the username is in the list of usernames
            if log_in_password == list_of_passwords[username_index]:
                print("Access granted")
                print(f"welcome to the tournament {log_in_username}")
                return True
            else:
                print("Incorrect password. Try again.")
        else:
            print("Username not found. Try again.")

        attempts += 1
        remaining_attempts = 5 - attempts
        if remaining_attempts > 0:       #if the user has used all their attempts it will print the users attemps and then stop the program
            print(f"You have {remaining_attempts} attempts remaining.")
        elif remaining_attempts == 0:
            print("Too many failed attempts. Access denied.")
            exit() #stops the program if the user has used all their attempts

    return False




login_system()




def menue():
    print("\n" + "=" * 30)
    print("     TOURNAMENT MANAGEMENT     ")
    print("=" * 30)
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
        print("make sure to pick between (1/4) ")
    return num#asks user to pick a number between 1-4 and then depending on what number they pick it will print out the option.the numbe is then returned to the main program





def participent(num):
    if num == "1":
        print("\n===== PARTICIPENTS =====")
        print("welcome to the participent side ")
        print("""

        1.teams 
        2.individuals
        3.back to menue
     """)
        number1= input(
            "please select a one of the options above.(enter the numbers next to it 1-4): "
        )
        return number1 #asks user to pick a number between 1-3 and then depending on what number they pick it will print out the option then the number is returned to the main program








def indviduale(number1):
    if number1 == "2":
        print("\n===== INDIVIDUAL =====")
        print("welcome to the indviduale side ")
        print("""

        1.Add indvidual 
        2.List indvidual
        3.Delete indvidual
        4.Edit indvidual """)
        number12= input(
            "please select a one of the options above.(enter the numbers next to it 1-4): ")
        if number12 == "1":
                file = open("individual.txt", "a")
                for i in range(1, 21):
                    name = input(f"Enter paricipents name {i}: ")
                    file = open("individual.txt", "a")
                    file.write(name + "\n")
                    file.close
                    print(f" {name}' has been saved.")
                    file.close#asks user to enter the paricipents names and then saves them in a file called individual.txt

        if number12 == "2":
                print("this is the indviduale list")
                file = open("individual.txt", "r")
                print(file.read())
                file.close()#asks user to enter the paricipents names and then saves them in a file called individual.txt


        if number12 == "3":
            deleted_individual = input(
                "please enter the indvisual you would like yo get rid of: "
            )
            with open("individual.txt", "r") as file:
                lines = file.readlines()
                with open("individual.txt", "w") as file:
                    for line in lines:
                        if line.strip("\n") != deleted_individual:  #if the line is not equal to the deleted individual it will be printed
                            file.write(line)
                print(f"{deleted_individual} has been deleted")#asks user to enter the indvisual they want to delete and then deletes it from the file individual.txt


        if number12 == "4":
            edited_individual = input(
                "please enter the individual you would like to edit: ")
            edited = input(
                f"what would you like to change {edited_individual} to:  ")
            with open("individual.txt", "r") as file:
                lines = file.readlines()
                lines = [line.strip() for line in lines]#reads the file individual.txt and then removes the new line character
            for i, line in enumerate(lines):
                if line == edited_individual:
                    lines[i] = edited
            with open("individual.txt", "w") as file:
                file.write("\n".join(lines))##writes the edited individual to the file individual.txt

            print(f"{edited_individual} has been edited")





def event(num):
    if num == "2":
        print("\n===== EVENTS =====")
        print("welcome to the event")
        print("""
        1.create event
        2.Display event
        3.edit event
        4.delete event
         """)
        num2 = input(
            "please select a one of the options above.( enter the numbers from 1-4): "
        )
        if num2 == "1":
            print("You have chosen create event ")
            print("""
                1.teams 
                2.individuals
             """)
            event_side=input(" Please enter from (1/2): ")

            if event_side == "1":
                print("""
                1.athletic 
                2.academiic
                 """)
                event_type = input("please enter from (1/2): ")
                event_name = input("please enter the event name: ")#asks user to enter the event name and then saves it in a file called event.txt
                if event_type == "1":
                    print("you have chosen to create an athletic event")
                    with open("team_name.txt", "r") as file:
                        teams=file.read()
                        print(teams)#prints the team names in the file team_name.txt
                    with open("team_athletic.txt", "a") as file:
                        file.write(event_name + "\n"+ "\n" )
                        file.writelines(teams)#wrties the event name and the team names in the file team_athletic.txt
                    print(f" {event_name}' has been saved.")

                if event_type == "2":
                    print("you have chosen to create an academic event")
                    with open("team_name.txt", "r") as file:
                        teams=file.read()
                        print(teams)
                    with open("team_academic.txt", "a") as file:
                        file.write(event_name + "\n"+ "\n" )
                        file.writelines(teams)
                    print(f" {event_name}' has been saved.")

            if event_side == "2":
                print("""
                1.athletic 
                2.academiic
                 """)
                event_type = input("please enter from (1/2):  ")
                print("\n")
                event_name = input("please enter the event name: ")
                if event_type == "1":
                    print("you have chosen to create an athletic event")
                    with open("individual.txt", "r") as f:
                        individual=f.read()#reads the file individual.txt
                        print(individual)
                    with open("individual_athletic.txt", "a") as f:
                        f.write(event_name + "\n"+ "\n" )
                        f.writelines(individual)#writes the event name and the individual names in the file individual_athletic.txt
                    print(f" {event_name}' has been saved.")

                if event_type == "2":
                    print("you have chosen to create an academic event")
                    with open("individual.txt", "r") as file:
                        indvidual=file.read()
                        print(indvidual)
                    with open("individual_academic.txt", "a") as file:
                        file.write(event_name + "\n"+ "\n" )
                        file.write(indvidual)                        
                    print(f" {event_name}' has been saved.")
                else:
                    print("please enter from the options above")
            else:
                print("please enter from the options above")




        if num2 == "2":
            print("You have chosen display event ")
            print("\n")
            print("""
                1.teams 
                2.individuals
             """)
            event_side=input(" is the event for team or individual enter from (1/2): ")
            if event_side == "1":
                print("\n")
                print("""
                1.athletic 
                2.academiic
                 """)
                event_type = input("please enter from (1/2): " )
                if event_type == "1":
                    print("you have chosen to display an athletic event")
                    print("\n")
                    file = open("team_athletic.txt", "r")#opens the file team_athletic.txt
                    print(file.read())#prints the file team_athletic.txt
                    file.close()
                if event_type ==  "2":
                    print("you have chosen to display an academic event")
                    file = open("team_academic.txt", "r")
                    print(file.read())
                    file.close()
                else:
                    print("please enter from the options above")


            if event_side == "2":
                print("""
                    1.athletic
                    2.academiic 
                 """)
                event_type = input("please enter the event type athletic or academic: ")
                if event_type == "1":
                    file = open("individual_athletic.txt", "r")
                    print(file.read())
                    file.close()
                if event_type == "2":
                    file = open("individual_academic.txt", "r")
                    print(file.read())
                    file.close()
                else:
                    print("please enter from the options above")
            else:
                print("please enter from the options above")


        if num2 == "3":
            print("you have chose edit event. ")
            print("""
                1.teams 
                2.individuals
             """)
            event_side=input(" Please enter from (1/2): ")
            if event_side == "1":
                print("""
                1.athletic 
                2.academiic
                 """)
                event_type = input("please enter from 1/2:  ")
                event_name=input("please enter the event you would like to edit: ")
                edited_event=input("please enter the event name you would like to change it to: ")
                if event_type == "1":
                    with open("team_athletic.txt", "r") as file:
                        lines = file.readlines()#reads the file team_athletic.txtb then stores into varible called "lines"
                        with open("team_athletic.txt", "w") as file:
                            for i, line in enumerate(lines):
                                if line.strip("\n") != event_name:#if the line is not equal to the event name it will be printed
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
                else:
                    print("please enter from the options above")



            if event_side == "2":
                print("""
                1.athletic 
                2.academiic
                 """)
                event_type = input("please enter from (1/2):   ")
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
                else:
                    print("please enter from the options above")
            else:
                print("please enter from the options above")


        if num2 == "4":
            print("you have chose to delete event. ")
            print("""
                1.teams 
                2.individuals
             """)
            event_side=input(" is the event for team or individual enter from (1/2): ")
            if event_side == "1":
                print("""
                1.athletic 
                2.academiic
                 """)
                event_type = input("please enter from (1/2): ")
                event_name=input("please enter the event name you would like to delete: ")
                if event_type == "1":
                    with open("team_athletic.txt", "w") as file:
                        file.write("")
                    print(f"{event_name} has been deleted")
                if event_type == "2":
                    with open("team_academic.txt", "w") as file:#opens the file team_academic.txt
                        file.write("")#writes nothing in the file which overwrites the file deleting everything 
                    print(f"{event_name} has been deleted")
                else:
                    print("please enter from the options above")

            if event_side == "2":
                print("""
                1.athletic 
                2.academiic
                 """)
                event_type = input("please enter from (1/2): ")
                event_name=input("please enter the event name you would like to delete: ")
                if event_type == "1":
                    with open("individual_athletic.txt", "w") as file:
                        file.write("")
                    print(f"{event_name} has been deleted")
                if event_type == "2":
                    with open("individual_academic.txt", "w") as file:
                        file.write("")
                    print(f"{event_name} has been deleted")
                else:
                    print("please enter from the options above")
            else:
                print("please enter from the options above")




def leaderboard(num):
    if num== "3":
        print("welcome to the leaderboard")
        print("\n===== LEADERBOARDS =====")
        print("""
        1.enter scores
        2.veiw leaderboard
         """)
        side=input("please enter the side you would like to enter the scores from (1/2): ")
        if side == "1":
            print("you have chosen to enter scores")
            event_side=input("is the event for team or individual (1/2): ")
            if event_side == "1":
                event_type = input("please enter the event type athletic or academic: ")
                if event_type == "1":
                    print("you have chosen to enter scores for athletic event")
                    with open("team_athletic.txt", "r") as file:
                        teams=file.readlines()#reads the file team_athletic.txt then stores into varible called "teams"
                    with open("leaderboard_team_athletic.txt", "a") as file:
                        first_line = True
                        for team in teams:
                            team=team.strip("\n")
                            if team and not team.isspace():#only teams with names will be printed
                                if first_line:
                                    first_line = False#makes the first line false so it doesnt print the first line  when asking the user to input scores 
                                    continue
                                points = input(f"Enter points for {team}: ")  
                                file.write(f"{team} - points: {points}\n")  
                    print("Scores have been entered.")

                if event_type == "2":
                    print("you have chosen to enter scores for academic event")
                    with open("team_academic.txt", "r") as file:
                        teams=file.readlines()
                    with open("leaderboard_team_academic.txt", "a") as file:
                        first_line = True
                        for team in teams:
                            team=team.strip("\n")
                            if team and not team.isspace():
                                if first_line:
                                    first_line = False
                                    continue
                                points = input(f"Enter points for {team}: ")  
                                file.write(f"{team} - points: {points}\n")  
                    print("Scores have been entered.")
            if event_side == "2":
                event_type = input("please enter the event type athletic or academic: ")
                if event_type == "1":
                    print("you have chosen to enter scores for athletic event")
                    points=input("please enter the points you would like to enter: ")
                    with open("individual_athletic.txt", "r") as file:
                        teams=file.readlines()
                    with open("leaderboard_individual_athletic.txt", "a") as file:
                        first_line = True
                        for team in teams:
                            team=team.strip("\n")
                            if team and not team.isspace():
                                if first_line:
                                    first_line = False
                                    continue
                                points = input(f"Enter points for {team}: ")  
                                file.write(f"{team} - points: {points}\n")  
                    print("Scores have been entered.")
                if event_type == "2":
                    print("you have chosen to enter scores for academic event")
                    points=input("please enter the points you would like to enter: ")
                    with open("individual_academic.txt", "r") as file:
                        teams=file.readlines()
                    with open("leaderboard_individual_academic.txt", "a") as file:
                        first_line = True
                        for team in teams:
                            team=team.strip("\n")
                            if team and not team.isspace():
                                if first_line:
                                    first_line = False
                                    continue
                                points = input(f"Enter points for {team}: ")  
                                file.write(f"{team} - points: {points}\n")  
                    print("Scores have been entered.")

        if side == "2":
            print("you have chosen to view leaderboard")
            event_side=input("is the event for team or individual (1/2): ")
            if event_side == "1":
                event_type = input("please enter the event type athletic or academic: ")
                if event_type == "1":
                    print("you have chosen to view leaderboard for athletic event")
                    rankings = []#creates a list called rankings
                    with open("leaderboard_team_athletic.txt", "r") as file:
                        for line in file:
                            line = line.strip()#removes the \n from the line
                            if line and " - points: " in line:
                                parts = line.split(" - points: ")
                                if len(parts) == 2:#if the line has the word points in it it will be added to the list
                                    name, points = parts#splits the line into name and points
                                    try:
                                        points_int = int(points)
                                        rankings.append((name, points_int))#adds the name and points to the list
                                    except ValueError:
                                        pass #if the points are not a number it will not be added to the list

                    rankings.sort(key=lambda x: x[1], reverse=True)#sorts the list by the points in descending order

                    print("----------------- LEADERBOARD ---------------")
                    print("Rank | Name | Points")
                    print("--------------------------")
                    for i, (name, points) in enumerate(rankings, 1):#prints the rank, name and points
                        print(f"{i}. {name}: {points}")
                    print("------------------------------------------------")

                if event_type == "2":
                    print("you have chosen to view leaderboard for academic event")
                    rankings = []
                    with open("leaderboard_team_academic.txt", "r") as file:
                        for line in file:
                            line = line.strip()
                            if line and " - points: " in line:
                                parts = line.split(" - points: ")
                                if len(parts) == 2:
                                    name, points = parts
                                    try:
                                        points_int = int(points)
                                        rankings.append((name, points_int))
                                    except ValueError:
                                        pass

                    rankings.sort(key=lambda x: x[1], reverse=True)

                    print("----------------- LEADERBOARD ---------------")
                    print("Rank | Name | Points")
                    print("--------------------------")
                    for i, (name, points) in enumerate(rankings, 1):
                        print(f"{i}. {name}: {points}")
                    print("------------------------------------------------")

            if event_side == "2":
                event_type = input("please enter the event type athletic or academic: ")
                if event_type == "1":
                    print("you have chosen to view leaderboard for athletic event")
                    rankings = []
                    with open("leaderboard_individual_athletic.txt", "r") as file:
                        for line in file:
                            line = line.strip()
                            if line and " - points: " in line:
                                parts = line.split(" - points: ")
                                if len(parts) == 2:
                                    name, points = parts
                                    try:
                                        points_int = int(points)
                                        rankings.append((name, points_int))
                                    except ValueError:
                                        pass

                    rankings.sort(key=lambda x: x[1], reverse=True)

                    print("----------------- LEADERBOARD ---------------")
                    print("\n Rank |     Name    |      Points    ")
                    print("--------------------------")
                    for i, (name, points) in enumerate(rankings, 1):
                        print(f"{i}. {name}: {points}")
                    print("------------------------------------------------")

                if event_type == "2":
                    print("you have chosen to view leaderboard for academic event")
                    rankings = []
                    with open("leaderboard_individual_academic.txt", "r") as file:
                        for line in file:
                            line = line.strip()
                            if line and " - points: " in line:
                                parts = line.split(" - points: ")
                                if len(parts) == 2:
                                    name, points = parts
                                    try:
                                        points_int = int(points)
                                        rankings.append((name, points_int))
                                    except ValueError:
                                        pass

                    rankings.sort(key=lambda x: x[1], reverse=True)

                    print("----------------- LEADERBOARD ---------------")
                    print("Rank | Name | Points")
                    print("--------------------------")
                    for i, (name, points) in enumerate(rankings, 1):
                        print(f"{i}. {name}: {points}")
                    print("------------------------------------------------")




while True:
    option = menue()#calls the function menue and stores the value in the variable option
    if option == "1":
        number1 = participent(option)
        if number1 == "1":
            team(number1)#calls the function team and stores the value in the variable number1
        elif number1 == "2":
            indviduale(number1)
    elif option == "2":
        event(option)#calls the function event and stores the value in the variable option
    elif option == "3":
        leaderboard(option)
        pass
    elif option == "4":
        print("Exiting program. Goodbye!")
        break





