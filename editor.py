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
            file = open(fileName, "a")
            file.close()
            
        if fileName in quizlist:
            print("quiz already in list!")
            continue
        break
    name = input("enter the name of this quiz! ")
    listFile.write(fileName + "-" + name + "\n")
    print("succesfully added quiz to list!")
    


clear()



while True:
    printQuizzes()
    print("pick an option:")
    print("1. add local file to the quiz list")
    print("2. edit quiz list")
    print("3. check if quiz is in the right format")
    print("5. edit quiz")
    print("6. make new quiz")
    while True:
        try:
            choice = int(input("enter the number of the option you would like: "))
            if choice > 4 or choice < 1:
                print("please enter a valid choice!!")
                continue
            break
        except ValueError:
            print("please enter an integer!")
            continue
    if choice == 1:
        addFile()
    elif choice == 2:
        exitList()
    elif choice == 3:
        checker()
    elif choice == 4:
        editQuiz()
    elif choice == 5:
        newQuiz()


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