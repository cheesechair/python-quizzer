import os

def clear():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

while True:
    quizzes = open("quizzes.txt", "r")
    quizlist = quizzes.readlines()
    quizzes.close()
    print("available quizzes:")
    for i, item in enumerate(quizlist):
        item = item.strip().split("-")
        print(str(i + 1) + ". " + item[1] + " (" + item[0] + ")")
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

    line = file.readline()
    questions, title, author, partcred = line.strip().split("-")
    line = file.readline()
    correct = 0
    wrong = 0
    pc = 0
    print("this is " + title + " by " + author + "! there are " + questions + " questions!")
    while line:
        data = line.strip().split("-")
        num, choices, ans, mc, question = data
        mc = int(mc)
        if len(ans) > 1:
            ans = list(ans)
        print(num + ". " + question + "\n")
        for i in range(int(choices)):
            line = file.readline()
            print(str(i + 1) + ". " + line.strip())
        while True:
            try:
                if mc == 0:
                    guess = int(input("what is the answer?? (enter an integer) "))
                else:
                    guess = int(input("what are the answers?? (enter the numbers of the answers, no spaces) "))
            except ValueError:
                print("please enter an integer!!")
                continue
            break
        if mc == 0:
            if str(guess) in ans:
                input("you got it! press enter to continue \n")
                correct += 1
            else:
                input("wrong :-(...  press enter to continue \n")
                wrong += 1
        else:
            r = 0
            temppc = 0
            ans.sort()
            guess = list(str(guess))
            guess.sort()
            for item in str(guess):
                if item in ans:
                    r += 1
            
            if guess == ans:
                correct += 1
            else:
                if int(partcred) == 0:
                    wrong += 1
                else:
                    temppc = 1 / len(ans) * r
                    if temppc == 0:
                        wrong += 1
                    else:
                        pc += temppc
            
            input("you got " + str(r) + "/" + str(len(ans)) + " right! press enter to continue\n")
        line = file.readline()
    file.close()
    if partcred == 0:
        print("you got " + str(round(correct, 2)) + " right and " + str(round(wrong, 2)) + " wrong!!")
    else:
        print("you got " + str(correct) + " right, " + str(wrong) + " wrong, and " +  str(round(pc, 2)) + " in partial credit!!!")
    print("thats " + str(round(100 / int(questions) * (correct + pc), 2)) + "%!")
    while True:
        end = input("would you like to quit?(y/n) ")
        if end != "y" and end != "n":
            print("please enter \"y\" or \"n\"!!")
            continue
        else:
            break
    if end == "y":
        break
    clear()