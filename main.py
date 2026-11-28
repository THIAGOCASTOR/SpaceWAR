import os
import sys
from pathlib import Path

from code.Game import Game

if __name__ == '__main__':

    if getattr(sys, 'frozen', False):
        os.chdir(Path(sys.executable).resolve().parent)
    else:
        os.chdir(Path(__file__).resolve().parent)

    game = Game()
    game.run()
