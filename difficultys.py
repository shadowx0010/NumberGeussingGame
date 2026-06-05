#this is the difficulty system of the number geussing game
def number_difficulty(difficulty):
    #import the fuctions needed to structure the difficulty system
    from FUCTIONS import (end1, end2, num_1, num_2, pillar_of_game)
    
    #start the game by asking if he wants to play or not
    if end1(difficulty) == 'q':
        return 
    
    #session loop: ask the player if he wants to continue playing
    while True :
        #difficulty loop: player trys to geuss the number with the corrisponding difficulty
        #as many times as he/her wants
        pillar_of_game(difficulty)

        #giving the option on whether to stop the program
        #or pick a different difficulty        
        if end2(difficulty) == 'q':
            return 
