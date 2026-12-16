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
stats = {'money': 0, 'wins': 0, 'losses': 0}
m = stats['money']
w = stats['wins']
l = stats['losses']
def savecheck():
    if savefile_path.exists():
        save_present = True
    else:
        save_present = False
    return save_present
def dumpsave(save_present): 
    if save_present == True:
        pickle.dump(stats, open('save.pkl', 'ab'))
    else:
        pickle.dump(stats, open('save.pkl', 'wb'))
def loadsave(save_present):
    if save_present == True:
        try:
            pickle.load(open('save.pkl', 'rb'))
    except FileNotFoundError:
        print('Save file not found')
    else:
        loaded_stats = pickle.load(open('save.pkl', 'rb'))
        return loaded_stats
def savemenu():
    print('Choose an option: \n 1. Save game \n 2. Load game \n 3. Back')
    menu_choice = input(' ')
kb.add_hotkey('s', pass)
print('Press space to play or press S to load a save')
kb.wait('space')
while running:
    user_input = int(input('Choose a number 1-6: '))
    dice_result = rand.choice(dice_set)
    if user_input == dice_result:
                     print(f'tThe die landed on {dice_result}')
                     print('You lost :( ')
                     print('Press space to continue \n')
                     l = l+1
                     kb.wait('space')
    else:
        if user_input not in dice_set:
            print('please choose a number 1-6 \n')
        else:
            print(f'The die landed on {dice_result}')
            print('You won!')
            print('Press space to continue \n')
            m = m+1
            w = w+1
            kb.wait('space')
