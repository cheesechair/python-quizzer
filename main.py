file = open("questions.txt", "r")
line = file.readline()
questions = int(line.strip())
line = file.readline()
correct = 0
wrong = 0

while line:
    data = line.strip().split("-")
    num, choices, ans, question = data
    print(num + ". " + question)
    for i in range(int(choices)):
        line = file.readline()
        print(line.strip())
    while True:
        try:
            guess = int(input("what is the answer?? (enter an integer) "))
        except:
            print("please enter an integer!!")
            continue
        break
    if guess == int(ans):
        input("you got it! press enter to continue")
        correct += 1
    else:
        input("wrong :-(...  press enter to continue")
        wrong += 1
    line = file.readline()
file.close()