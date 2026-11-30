import sys
sys.path.append("/modules")

from FilteredInput import *
import xml.etree.ElementTree as ET

def filterAttribute(attributeName,attributeValue,list):
    filteredList = []
    for x in list:
        if(x.findtext(attributeName) == attributeValue):
            filteredList.append(x)

QuestionTree = ET.parse("/data/questions.xml")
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
    difficultyNumber = 0 if difficulty == "easy" else 1 if difficulty == "normal" else 2 if difficulty=="hard" else 4 if difficulty=="challenging" else "if this hits the code isnt working"
    questions = filterAttribute("difficulty",difficultyNumber,QuestionTree.getroot().findall("question"))
    for question in questions:
        questionNumber += 1
        givesLive = "[LIVES]" in question.findtext("tags")
        allOrNothing = "[ALLORNOTHING]" in question.findtext("tags")
        if(allOrNothing):
            print("This question is all or nothing, which means your score will be doubled if you get it right and halved if you get it wrong. High-risk, High-reward!")
        if("[OPTIONAL]" in question.findtext("tags")):
            print("This question is optional.")
            if(Input("Would you like to take it? (y/n)",["y","n"])=="n"):
                # skip current iteration of loop and continue to next
                continue
        playerAnswer = input(question.findtext("text"))
        if(playerAnswer == question.findtext("answer")):
            print("whatever the correct answer message is")
            if("[NOSCORE]" not in question.findtext("tags")):
                score += int(question.findtext("points")) + difficultyNumber
            else:
                print("Score remains unchanged")
            if(givesLive):
                print("+1 lives")
        else:
            print("whatever the incorrect answer message is")
            lives -= 1

        if(lives<1):
            print("GAME OVER")
        if(len(questions)==questionNumber):
            print("Final score:",score)
            break
        print("Lives left:",lives)
        print("Current score:",score)
    if(Input("Would you like to play another round? (y/n)",["y","n"]) == "n"):
        playing = False