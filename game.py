import random

NO_PLAY=0
LADDER=1
SNAKE=2

class Player:

    def __init__(self,name):
        self.name = name
        self.position=0

player=Player('Player1')
print('Snake and Ladder Game started')
print(f'Player1 position is {player.position}')


## Roling the Dice
dice=random.randint(1,6)
print(f'Player1 rolled the dice and got {dice}')


## Checking for options
option=random.randint(0,2)

if option == NO_PLAY:
    print("No Play")
    print("Player stays at:", player.position)

elif option == LADDER:
    print("Ladder")
    player.position += dice
    print("Player moved to:", player.position)

elif option == SNAKE:
    print("Snake")
    player.position -= dice

    if player.position < 0:
        player.position = 0

    print("Player moved to:", player.position)