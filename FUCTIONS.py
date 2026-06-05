#here im storing all the fuctions needed for the game

#functions for difficultys
import json


def end1(difficulty):
    end = input("\ntype anything to start the game or 'q' to end: ")
    if end.lower() ==  'q':
        print(f"\t  ...QUITED FROM {difficulty.upper()} DIFFICULTY...")
        return end
    print(
    f"welcome to the number geussing game!! ({difficulty.upper()} DIFFICULTY)")
    print(
    "you can have up to 10 attempts, so dont screw it up")

def end2(difficulty):
    end = input("type anything to continue or 'q' to quit: ")
    if end.lower() ==  'q':
        print(f"\t  ...QUITED FROM {difficulty.upper()} DIFFICULTY...")
        return end

#assining each difficulty with the right range of values it can randomly pick
def num_1(difficulty):
    import random
    if difficulty == 'easy':
        return random.randrange(0, 51)
    elif difficulty == 'medium':
        return random.randrange(0, 101)
    elif difficulty == 'hard':
        return random.randrange(0, 201)
    elif difficulty == 'insane':
        return random.randrange(0, 501)
    
#assining each difficulty with a limit
def num_2(difficulty):
    import random
    if difficulty == 'easy':
        return int(50)
    elif difficulty == 'medium':
        return int(100)
    elif difficulty == 'hard':
        return int(200)
    elif difficulty == 'insane':
        return int(500)

#this is where the main concept of the game is structured
def pillar_of_game(difficulty):
    #creating variables
    num = num_1(difficulty)
    attempts = 0
    wins = 0
    loses = 0
    while True:
            #input validation
            try:
                number = int(
                    input(f"\ntype a number from 0-{num_2(difficulty)} and geuss right!!: "))
                attempts += 1
            except ValueError:
                print("enter a number")
                continue
            
            #geuss checking
            if number < 0 or number > num_2(difficulty):
                print("error 'the value is higher or lower from the limit'")
                print("...RESTARTING ROUND...")
                num = num_1(difficulty)
                continue
            
            #warn the played that he/she typed a number out of the limits
            elif number < num:
                print("the number is bigger")
            
            elif number > num:
                print("the number is smaller")
            
            #  winning, losing conditions and results/end(optional)
            elif number == num:
                print(f"nice you found the right number: {number}")
                print(f"it took {attempts} attempts for you to find it")
                num = num_1(difficulty)
                attempts = 0
                wins += 1

                #storing wins, loses according to difficulty
                filename = f'wins_loses_{difficulty}.json'
                try:
                    with open(filename, "r+") as f:
                        data = json.load(f)
                        #sum the saved values with the values gathered in this run
                        data["wins"] += wins
                        data["loses"] += loses

                        f.seek(0)   #point the cursor back to possition zero
                        json.dump(data, f)
                        f.truncate() #erase any unwanted text
                except FileNotFoundError:
                    #if not previously created, a file with the according values and difficulty will be created
                    #its create to store the wins/loses
                    json_structure = {"wins": wins,"loses": loses}
                    with open(filename, "w") as f:
                        json.dump(json_structure, f)


                #gives the option to view the stats(wins/loses) and can also exit the difficulty
                results = input("if you wish to see results or end type'r': ")
                if results.lower() ==  'r':
                    #generate the results text with the saved values
                    with open(filename) as f:
                        data = json.load(f)
                        print(
                            f"\n\tyou have generally won {data["wins"]} times and lost {data["loses"]} times!!")
                    break
            
            #adding a limit to the number of attempts a player has
            #and restart the game when passed
            if attempts == 10:
                print(
                    "you run out of attempts lol, good luck on the next round!!")
                attempts = 0
                loses += 1
                num = num_1(difficulty)


#functions for main file
def start_end():
    end = input("type anything to start or 'q' to end: ")
    if end.lower() ==  'q':
        quit()

def continue_or_end():
    end = input("\nif you want to stop playing completely type'q': ")
    if end.lower() ==  'q':
        print("\t   ...PROGRAM ENDED...")
        return end

def greetings():
    print("welcome to the number geussing game!!")
    print("there are up to four difficultys(easy, medium, hard, insane)")
