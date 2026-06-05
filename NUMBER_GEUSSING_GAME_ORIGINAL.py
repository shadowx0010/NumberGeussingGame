#this is the combination of the four difficultys i made for number geussing game
#import all the difficulties and some functions needed to operate the game
from difficultys import number_difficulty
from FUCTIONS import (start_end, continue_or_end, greetings)

#all available difficultys
difficultys = ['easy', 'medium', 'hard', 'insane']

#ask the user if he wants to play or not
start_end()

#show a welcoming message which also show the difficulties
greetings()

#session loop: give the option to choose from any difficulty
while True:
    #users choise
    choice = input("please pick a difficulty and start playing: ")
            
    #error message incase the user does not type the difficultys correct
    if choice.lower() not in difficultys:
        print(
        f"\nthere is no such difficulty as {choice}, please try again")
        continue

    #starting the game with the difficulty the player typed
    number_difficulty(choice.lower())
    
    #ask whether he wants to play another difficulty or end the program
    if continue_or_end() ==  'q':
        break    