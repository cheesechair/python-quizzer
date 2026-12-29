# python quizzer!

this program takes a text file of questions and quizzes you on them!

# usage:

the first line contains the data for the whole quiz in the format `(num of questions)-(quiz name)-(author)-(partial credit allowed)`. the line after that contains the question information in the format `(question number)-(question choices)-(question answer(s))-(question text)`. the next few lines contain answer one choice each, for however many answer choices there are. this continues for the amount of questions. here is an example:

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