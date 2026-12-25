import random as rand
import keyboard as kb
import pickle
from pathlib import Path
import time
import math
#variables
running = True
dice_set = [1, 2, 3, 4, 5, 6]
savefile_path = Path('save.pkl')
stats = {'money': 0, 'wins': 0, 'losses': 0, 'minigame_chance': 20, 'heads_chance': 50}
#the chance of the coinflip minigame starting is 20% by default
minigame_chance = stats['minigame_chance']
minigame_displayrules = True
heads_chance = stats['heads_chance']
minigame_start = rand.randint(0,100) <= minigame_chance
coinflip_heads = rand.randint(0,100) >= heads_chance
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
    print('Saving...')
    try:
        with open(savefile_path, 'wb') as f:
            pickle.dump(stats, f)
    except NameError as e:
        print(e, ' is not assigned a value')
    except OSError as e:
        ('Unable to save file: ', e)
    except Exception:
        print('An unknown error has occurred.')

def loadsave():
    if not savecheck():
        print('No save file was found')
        return None
    else:
        try:
            with open(savefile_path, 'rb') as f:
                loaded_stats = pickle.load(f)
        except (OSError, pickle.UnpicklingError) as e:
            print('Unable to load save:', e)
            return None
        else:
            return loaded_stats
def menu():
    while True:
        print('Choose an option: \n 1. Save Game \n 2. Load Game \n 3. Play \n 4.Check Stats \n 5. Quit')
        menu_choice = int(input('> ').strip())
        if menu_choice == 1:
            dumpsave()
        elif menu_choice == 2:
            loaded = loadsave()
        if loaded is not None:
            stats.update(loaded)
            print('Save loaded successfully')
            print(loaded)
        elif menu_choice == 3:
            game()
        elif menu_choice == 4:
            print(f'Money: {m}, Wins: {w}, Losses: {l}, Minigame chance: {minigame_chance}, Heads chance: {heads_chance}')
        elif menu_choice == 5:
            quit
#coinflip minigame
def minigame():
    def flipcoin():
        if coinflip_heads:
            coin_result = True
        else:
            coin_result = False
        return coin_result
    print('Minigame!')
    if minigame_displayrules:
        print('Flip a coin! If the coin lands on heads you win!')
    print('Press space to flip a coin')
    kb.wait('space')
    flipcoin()
    if flipcoin():
        print('The coin landed on heads! You won!')
        print('+10 money')
        stats['money']+10
        stats['wins']+1
    return
#main game
def game(): 
    while True:
        user_input = int(input('Choose a number 1-6: '))
        dice_result = rand.choice(dice_set)
        try:
            if minigame_start:
                minigame()
            else:
                if  user_input == dice_result:
                        print(f'tThe die landed on {dice_result}')
                        print('You lost :( ')
                        print('Press space to continue \n')
                        stats['losses']+1
                        kb.wait('space')
                        time.sleep(0.3)
                elif user_input != dice_result:
                    print(f'The die landed on {dice_result}')
                    print('You won!')
                    print('Press space to continue \n')
                    stats['money']+5
                    stats['wins']+1
                    kb.wait('space')
                    time.sleep(0.3)
                elif user_input not in dice_set:
                    print('please choose a number 1-6 \n')
        except ValueError:
            print('Please enter a valid number')
            menu()
        except TypeError:
            print('Invalid input')
        except RuntimeError:
            print('An unexpected error has occured')
            print('Please contact program owner')

if __name__ == '__main__':
    savecheck()
    menu()


#prettyflyforawhiteguy1