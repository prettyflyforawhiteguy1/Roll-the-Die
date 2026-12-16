import pickle
from pathlib import Path
import keyboard as kb
savefile_path = Path('save.pkl')
save_present = None
from main import money
def savecheck():
    if savefile_path.exists():
        save_present = True
    else:
        save_present = False
    return save_present
