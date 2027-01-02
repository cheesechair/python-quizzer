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
    
def checker():
    quizzes = open("quizzes.txt", "r")
    quizlist = quizzes.readlines()
    quizzes.close()
    clear()
    printQuizzes()
    while True:
        try:
            selection = input("which quiz do you want? enter the number of the quiz, or the name of a local file ")
            if ".txt" in selection:
                open(selection, "r")
                quiz = selection
            else:
                selection = int(selection)
                if selection < 1 or selection > len(quizlist):
                    print("please enter an option 1-" + str(len(quizlist)) + "!")
                    continue
                quiz = quizlist[selection - 1].strip().split("-")[0]
            file = open(quiz, "r")
        except:
            print("please enter an integer or valid file name!!")
            continue
        break
    clear()
    print(file.read())
    file.seek(0)
    lines = file.readlines()
    print(lines)
    temp = lines[0].strip().split("-")
    print(temp)
    if len(temp) != 4:
        print("line 1 must have 4 paremeters seperated by dashes! (-)")
        print("current line:\n\n" + lines[0].strip() +"\n")
        print("example:\n\n2-test quiz-cheesechair-1\n")
        print("the parameters are, in order: questions(int), quiz name(string), quiz author(string), and partial credit allowed(int, 0 or 1)")
        input("enter to go back:")
        return
    questions, name, author, partcred = temp
    try:
        questions = int(questions)
        partcred = int(partcred)
        if partcred != 1 and partcred != 0:
            int("")
    except ValueError:
        print("line questions and partial credit values must be ints, and partial credit must be 1 or 0")
        print("current line:\n\n" + lines[0].strip() +"\n")
        print("example:\n\n2-test quiz-cheesechair-1\n")
        input("enter to go back:")
        return
    temp = lines[1].strip().split("-")
    if len(temp) != 5:
        print("line 2 must have 5 paremeters seperated by dashes! (-)")
        print("current line:\n\n" + lines[1].strip() +"\n")
        print("example:\n\n1-4-2-0-what is the capital of france?\n")
        print("the parameters are, in order: question number(int), questions choices(int), right answer(s)(int), multiple choice(int), question(string)")
        input("enter to go back:")
        return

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
        checker()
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