import requests
import html

class Question:
    def __init__(self, category, questionStr, correctAnswerFlag):
        self.category = category
        self.questionStr = questionStr
        self.correctAnswerFlag = correctAnswerFlag

class Quiz:
    def __init__(self, numQuestion):
        self.apiUrl = "https://opentdb.com/api.php?amount=&difficulty=easy&type=boolean&amount="
        self.numQuestion = numQuestion
        self.questionList = []
        self.loadQuestions(numQuestion)
        
    def loadQuestions(self,numQuestion):
        response = requests.get(self.apiUrl +str(numQuestion))

        if response.ok :
            #print(response.json())
            data = response.json()
            result = data["results"]

            for q in result:
                category = q["category"]
                questionType = q["type"]
                difficulty = q["difficulty"]
                questionStr = html.unescape(q["question"])
                print(questionStr)
                correctAnswerFlag = q["correct_answer"].lower() in ['true', '1', 'yes']

                qObj = Question(category, questionStr, correctAnswerFlag)
                self.questionList.append(qObj)

    def startQuiz(self):
        print("\nWelcome to the quiz")
        numCorrectUserAnswers = 0
        n = 0
        numQuestion = len(self.questionList)
        while n < numQuestion:
            q = self.questionList[n]
            print("Question nubmer " + str(n) + ": " + q.questionStr)
            #print("Answer:", q.correctAnswerFlag)

            answer = input("Pick correct answer as y/n: ")
            answerBool = False
            if answer == "y":
                answerBool = True

            if answerBool == q.correctAnswerFlag:
                print("Correct!")
                numCorrectUserAnswers += 1
            else:
                print("Wrong :(")

            n +=1

        print("Number of correct answers: ", numCorrectUserAnswers,
            " from", len(self.questionList), " questions")


quiz = Quiz(10)
quiz.startQuiz()