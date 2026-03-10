import random

NO_PLAY=0
LADDER=1
SNAKE=2

class Player:

    def __init__(self,name):
        self.name = name
        self.position=0

def roll_dice(position,name):
    dice=random.randint(1,6)
    print(f'{name} rolled the dice and got {dice}')

    option=random.randint(0,2)

    if option == NO_PLAY:
        print("No Play")
        print(f'{name} stays at: {position}')

    elif option == LADDER:
        print("Ladder")
        if position + dice > 100:
            pass
        position += dice
        print(f'{name} moved to: {position}')

    elif option == SNAKE:
        print("Snake")
        position -= dice

        if position < 0:
            position = 0

        print(f'{name} moved to: {position}')

    return position


player1,player2=Player('Player1'),Player('Player2')

dice_count=0
while player1.position < 100 and player2.position < 100:

    player1.position=roll_dice(player1.position,player1.name)
    dice_count+=1

    if player1.position == 100:
        print(f'{player1.name} wins the game!')
        break

    player2.position=roll_dice(player2.position,player2.name)
    dice_count+=1

    if player2.position == 100:
        print(f'{player2.name} wins the game!')
        break

print(f'Total dice rolls: {dice_count}')

