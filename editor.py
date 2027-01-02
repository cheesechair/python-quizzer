import os
def clear():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def printQuizzes():
    try:
        file = open("quizzes.txt", "r")
    except FileNotFoundError:
        print("\"quizzes.txt\" not found!")
    quizlist = file.readlines()
    file.close()
    print("available quizzes:")
    for i, item in enumerate(quizlist):
        item = item.strip().split("-")
        print(str(i + 1) + ". " + item[1] + " (" + item[0] + ")")
    print("")

def addFile():
    listFile = open("quizzes.txt", "a")
    temp = open("quizzes.txt", "r")
    quizlist = temp.read()
    temp.close()
    clear()
    printQuizzes()
    while True:
        try:
            fileName = input("enter the name of the file you would like to add! (or \"exit\" to exit) ")
            if fileName == "exit":
                return
            elif not ".txt" in fileName:
                print("file must hava a .txt extension!")
                continue
            open(fileName, "r")
        except FileNotFoundError:
            while True:
                create = input("file not found!! would you like to create it?(y/n) ")
                if create != "y" and create != "n":
                    continue
                break
            if create == "n":
                continue
            open(fileName, "a")
            
        if fileName in quizlist:
            print("quiz already in list!")
            continue
        break
    name = input("enter the name of this quiz! ")
    listFile.write(fileName + "-" + name + "\n")
    print("succesfully added quiz to list!")
    
def editList():
    temp = open("quizzes.txt", "r")
    quizlist = temp.readlines()
    original = []
    for item in quizlist:
        original.append(item)
    temp.close()
    while True:
        clear()
        print("these are the contents of quizzes.txt:")
        for i, item in enumerate(quizlist):
            print(str(i+1) + "| " + item.strip())
        while True:
            while True:
                try:
                    editLine = int(input("which line would you like to edit?(enter an integer) "))
                    if editLine < 1 or editLine > len(quizlist):
                        print("please enter a valid line!")
                        continue
                    break
                except ValueError:
                    print("please enter an integer!")
                    continue
            print("you chose line " + str(editLine) + ":\n")
            print(quizlist[editLine - 1].strip())
            while True:
                correct = input("\nis this correct?(y/n) ")
                if correct != "y" and correct != "n":
                    print("please enter \"y\" or \"n\"!!")
                    continue
                else:
                    break
            if correct == "y":
                break
            else:
                continue
        while True:
            while True:
                print("\nwhat would you like to change?")
                print("1. file")
                print("2. quiz name")
                print("3. go back")
                try:
                    choice = int(input("enter the number of the option you would like: "))
                    if choice > 3 or choice < 1:
                        print("please enter a valid option!")
                        continue
                    break
                except ValueError:
                    print("please enter an integer!")
                    continue
            if choice == 1:
                while True:
                    fileName = input("what would you like the new filename to be? (exit to go back) ")
                    if fileName == "exit":
                        break
                    elif not ".txt" in fileName:
                        print("file must hava a .txt extension!")
                        continue
                    break
                if fileName == "exit":
                        continue
                try:
                    open(fileName, "r")
                except FileNotFoundError:
                    while True:
                        create = input("file not found!! would you like to create it?(y/n) ")
                        if create != "y" and create != "n":
                            continue
                        break
                    if create == "n":
                        continue
                    open(fileName, "a")
                quizlist[editLine - 1] = fileName + "-" + quizlist[editLine - 1].split("-")[1]
                print("\nnew line: \n" + quizlist[editLine - 1])
            elif choice == 2:
                newName = input("what would you like the new quiz name to be? (exit to go back) ")
                if newName == "exit":
                        continue
                quizlist[editLine - 1] = quizlist[editLine - 1].split("-")[0] + "-" + newName
                print("\nnew line: \n" + quizlist[editLine - 1])
            elif choice == 3:
                break
        while True:
            end = input("would you like to add more changes?(y/n) ")
            if end != "y" and end != "n":
                print("please enter \"y\" or \"n\"!!")
                continue
            else:
                break
        if end == "y":
            continue
        elif end == "n":
            print(quizlist)
            print(original)
            print("lines changed:")
            for i, item in enumerate(quizlist):
                if not item in original:
                    print(str(i + 1) + "| " + original[i].strip() + " => " + item.strip())
            while True:
                change = input("would you like to apply these changes?(y/n) ")
                if change != "y" and change != "n":
                    print("please enter \"y\" or \"n\"!!")
                    continue
                else:
                    break
            if change == "y":
                temp = open("quizzes.txt", "w")
                temp.write("")
                temp.close()
                temp = open("quizzes.txt", "a")
                for item in quizlist:
                    temp.write(item.strip() + "\n")
                temp.close()
                print("changes written")
                break
            elif change == "n":
                continue
    
#def checker():
#    clear()
#    printQuizzes()
    


clear()



while True:
    printQuizzes()
    print("pick an option:")
    print("1. add local file to the quiz list")
    print("2. edit quiz list")
    print("3. check if quiz is in the right format  (not yet implimented)")
    print("4. edit quiz (not yet implimented)")
    print("5. make new quiz (not yet implimented)")
    print("6. quit")
    while True:
        try:
            choice = int(input("enter the number of the option you would like: "))
            if choice > 6 or choice < 1:
                print("please enter a valid choice!!")
                continue
            break
        except ValueError:
            print("please enter an integer!")
            continue
    if choice == 1:
        addFile()
    elif choice == 2:
        editList()
    elif choice == 3:
        print("not yet implimented!")
    elif choice == 4:
        print("not yet implimented!")
    elif choice == 5:
        print("not yet implimented!")
    elif choice == 6:
        break


    while True:
        end = input("would you like to quit the program?(y/n) ")
        if end != "y" and end != "n":
            print("please enter \"y\" or \"n\"!!")
            continue
        else:
            break
    if end == "y":
        break
    clear()