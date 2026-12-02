
import warnings
with warnings.catch_warnings():
    warnings.simplefilter('ignore', SyntaxWarning)
    # simulate import of module giving SyntaxWarning
    warnings.warn('bad', SyntaxWarning)	
import sys
sys.path.append(".\\modules")
#print(sys.path)
import warnings
warnings.filterwarnings("ignore")
from FilteredInput import *
import xml.etree.ElementTree as ET
from random import shuffle

def filterAttribute(attributeName,attributeValue,list):
    filteredList = []
    for x in list:
        if((int(x.findtext(attributeName)) == attributeValue)):
            filteredList.append(x)
    return filteredList
QuestionTree = ET.parse(".\\data\\questions.xml")
playing = True

while playing:
    score = 0
    correctQuestions = 0
    givesLive = False
    allOrNothing = False
    questionNumber = 0

    print("Welcome to idk what the game show name is")
    print("insert information about what this is")
    difficulty = Input("What difficulty would you like to play? (Easy/Normal/Hard/Challenging)",["easy","normal","hard","challenging"])
    liveLimit = 6 if difficulty == "easy" else 4 if difficulty == "normal" else 2 if difficulty=="hard" else 1 if difficulty=="challenging" else "if this hits the code isnt working"
    lives = liveLimit
    # also score addition
    difficultyNumber = 1 if difficulty == "easy" else 2 if difficulty == "normal" else 3 if difficulty=="hard" else 4 if difficulty=="challenging" else "if this hits the code isnt working"
    questions = filterAttribute("difficulty",difficultyNumber,QuestionTree.getroot().findall("question"))
    shuffle(questions)
    for question in questions:
        questionNumber += 1
        print(question.findtext("text").replace("\"",""))
        if(question.findtext("tags")!=None):
            givesLive = "[LIVES]" in question.findtext("tags")
            allOrNothing = "[ALLORNOTHING]" in question.findtext("tags")
            if(allOrNothing):
                print("This question is all or nothing, which means your score will be doubled if you get it right and halved if you get it wrong. High-risk, High-reward!")
            if("[OPTIONAL]" in question.findtext("tags")):
                print("This question is optional.")
                if(Input("Would you like to take it? (y/n)",["y","n"])=="n"):
                    # skip current iteration of loop and continue to next
                    continue
        playerAnswer = input("What do you think the answer is?")
        #print(question.findtext("answer").lower().strip())
        #print(playerAnswer.lower().strip())
        if(str(playerAnswer).lower().strip().replace("\"","") == question.findtext("answer").lower().strip().replace("\"","")):
            print("whatever the correct answer message is")
            if(not doubleOrNothing)
                score += int(question.findtext("points")) + difficultyNumber
            else:
                score = score * 2
            if(question.findtext("tags")!=None):
                if("[NOSCORE]" in question.findtext("tags")):
                    score -= int(question.findtext("points")) + difficultyNumber
                    print("Score remains unchanged")
                if(givesLive):
                    print("+1 lives")
                    lives += 1
        else:
            print("whatever the incorrect answer message is:",question.findtext("answer"))
            print ("The correct answer was",)
            lives -= 1
            if(doubleOrNothing):
                score = score / 2
        print("Lives left:",lives)
        print("Current score:",score)
        if(lives<1):
            print("GAME OVER")
            print("Final score:",score)
            break
        if(len(questions)==questionNumber):
            print("You got through all the questions without dying!")
            
            print("Final score:",score)
            break
    if(Input("Would you like to play another round? (y/n)",["y","n"]) == "n"):
        print("Thanks for playing!")
        playing = False