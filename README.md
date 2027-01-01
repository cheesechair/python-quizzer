# python quizzer!

this program takes a text file of questions and quizzes you on them!

![](https://files.catbox.moe/tiunjz.png)
![](https://files.catbox.moe/6mzmu1.png)
# usage:

## quiz files:
the first line of a quiz file contains the data for the whole quiz in the format `(num of questions)-(quiz name)-(author)-(partial credit allowed)`. the line after that contains the question information in the format `(question number)-(question choices)-(question answer(s))-(question text)`. the next few lines contain answer one choice each, for however many answer choices there are. this continues for the amount of questions. here is an example:

```
2-test quiz-cheesechair-0
1-4-2-0-what is the capital of france?
rome
paris
london
marseille
2-5-135-1-who are the hackclub mascots? (pick three)
orpheus
bob
heidi
buster
dinobox
```

## quizzer
`main.py` is the quizzer. it asks you which quiz from the list (`quizzes.txt`) you would like to take, or you can load a local file. you then get um. quizzed. here is an example:

```
available quizzes:
1. test quiz (test.txt)
2. music quiz (music.txt)
which quiz do you want? enter the number of the quiz, or the name of a local file 1

this is test quiz by cheesechair! there are 2 questions!
1. what is the capital of france?

1. rome
2. paris
3. london
4. marseille
what is the answer?? (enter an integer) 2
you got it! press enter to continue 

2. who are the hackclub mascots? (pick three)

1. orpheus
2. bob
3. heidi
4. buster
5. dinobox
what are the answers?? (enter the numbers of the answers, no spaces) 135
you got 3/3 right! press enter to continue

you got 2 right, 0 wrong, and 0 in partial credit!!!
thats 100.0%!
would you like to quit?(y/n) 
```

## editor
`editor.py` is the editor. it has 5 functions:

1. add local file to the quiz list
2. edit quiz list
3. check if quiz is in the right format (not yet implimented)
4. edit quiz (not yet implimented)
5. make new quiz (not yet implimented)

i feel like these are pretty self explanatory lol

# installation
download the [latest release](https://github.com/cheesechair/python-quizzer/releases/tag/1.0.0) and run make sure you have [python](https://www.python.org/) instaled!! this is a terminal app

no ai was used!!
