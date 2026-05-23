import random


while True:
    dice_roll = input("Roll the dice! (y/n): ").lower()
    if dice_roll == ('y'):
        dice1= random.randint(1, 6)
        dice2= random.randint(1, 6)
        print(f"({dice1}, {dice2})")
    elif dice_roll == ('n'):
        print("Thank you for your choice")
        break
    else:
        print("invalide choice")





#Loop
    #ask the question
    #roll the dice?
    #if gamer say y
    # generate 2 random num
    # print them
    #if gamer say n
    # terminate the game
    #print thank you message
    # else say invalide text
