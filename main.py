file = open("questions.txt", "r")
line = file.readline()
questions, title, author, partcred = line.strip().split("-")
line = file.readline()
correct = 0
wrong = 0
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
        ans.sort()
        guess = list(str(guess))
        guess.sort()
        for item in str(guess):
            if item in ans:
                r += 1
        if int(partcred) == 0:
            if guess == ans:
                correct += 1
            else:
                wrong += 1
        else:
            correct += 1 / len(ans) * r
            wrong += 1 / len(ans) * (len(ans) - r)
        
        print("you got " + str(r) + "/" + str(len(ans)) + " right!")
    line = file.readline()
file.close()

print("you got " + str(round(correct, 2)) + " right and " + str(round(wrong, 2)) + " wrong!!")