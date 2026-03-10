class Player:

    def __init__(self,name):
        self.name = name
        self.position=0

player=Player('Player1')
print('Snake and Ladder Game started')
print(f'Player1 position is {player.position}')