import random as rand
import keyboard as kb
import pickle
from pathlib import Path
#variables
running = True
dice_set = [1, 2, 3, 4, 5, 6]
savefile_path = Path('save.pkl')
stats = {'money': 1, 'wins': 0, 'losses': 0}
m = stats['money']
w = stats['wins']
l = stats['losses']
#save system
def savecheck():
    global save_present
    if savefile_path.exists():
        save_present = True
    else:
        save_present = False
    return save_present
def dumpsave():
    if savecheck():
        try:
            with open(savefile_path, 'wb') as f:
                pickle.dump(playerstats, f)
        except NameError as e:
            print(e, ' is not assigned a value')
        except OSError as e:
            ('Unable to save file: ', e)
        else:
            print('Saved successfully')
def loadsave():
    if not savecheck():
        print('No save file was found')
        return None
        try:
            with open(savefile_path, 'rb') as f:
                loaded_stats = pickle.load(f)
        except (OSError, pickle.UnpicklingError) as e:
            print('Unable to load save:', e)
            return None
        else:
            print('Loaded save successfully.')
            print(loaded_stats) 
            return loaded_stats
def menu():
    menu_choices = {1: 'save', 2: 'load', 3: 'play', 4: 'exit'}
    while True:
        print('Choose an option: \n 1. Save game \n 2. Load game \n 3. Play \n 4. Quit')
        try:
            menu_choice = int(input('> ').strip())
        except ValueError:
            print('Please enter a valid number')
        if menu_choice == 1:
            dumpsave()
        elif menu_choice == 2:
            loaded = loadsave()
            if loaded is not None:
                stats.update(loaded)
                print('Save loaded successfully')
        elif menu_choice == 3:
            game()
        elif menu_choice == 4:
            quit
        else:
            raise IndexError('Option not found in list')
        
kb.add_hotkey('s', menu)
#main game
def game(m, w, l):
    while running:
        user_input = int(input('Choose a number 1-6: '))
        dice_result = rand.choice(dice_set)
        if user_input == dice_result:
            print(f'tThe die landed on {dice_result}')
            print('You lost :( ')
            print('Press space to continue \n')
            l = l+1
            kb.wait('space')
        elif user_input != dice_result:
            print(f'The die landed on {dice_result}')
            print('You won!')
            print('Press space to continue \n')
            m = m+1
            w = w+1
            kb.wait('space')
        elif user_input not in dice_set:
            print('please choose a number 1-6 \n')
            
if __name__ == '__main__':
    savecheck()
    menu()
    
