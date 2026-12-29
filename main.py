file = open("questions.txt", "r")
line = file.readline()
questions = int(line.strip())
line = file.readline()

while line:
    data = line.strip().split("-")
    num, choices, ans, question = data
    print(question)
    for i in range(int(choices)):
        line = file.readline()
        print(line.strip())
    line = file.readline()
file.close()