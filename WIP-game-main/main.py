import random as rand
import keyboard as kb
import pickle
from pathlib import Path
kb.add_hotkey('q', quit)
#variables
running = True
dice_set = [1, 2, 3, 4, 5, 6]
savefile_path = Path('save.pkl')
save_present = None
money = 5
def savecheck():
    if savefile_path.exists():
        save_present = True
    else:
        save_present = False
    return save_present
def loadsave():
    
print('Press space to play or press S to load a save')
while running:
    user_input = int(input('Choose a number 1-6: '))
    dice_result = rand.choice(dice_set)
    if user_input == dice_result:
                     print(f'tThe die landed on {dice_result}')
                     print('You lost :( ')
                     print('Press space to continue \n')
                     kb.wait('space')
    else:
        if user_input not in dice_set:
            print('please choose a number 1-6 \n')
        else:
            print(f'The die landed on {dice_result}')
            print('You won!')
            print('Press space to continue \n')
            kb.wait('space')
            money = money + 1
