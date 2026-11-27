import pygame
from code.Const import WIN_WIDTH, WIN_HEIGHT
from code.Menu import Menu
from code.Level import Level


class Game:

    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption("SpaceWAR")

    def run(self):
        while True:

            menu = Menu(self.window)
            menu_return = menu.run()

            if menu_return == "NEW GAME":
                level = Level(self.window, "Level1")
                level_return = level.run()

                if not level_return:
                    pygame.quit()
                    return

            elif menu_return == "SCORE":
                print("Exibindo pontuação")

            elif menu_return == "EXIT":
                print("Fechando jogo")
                pygame.quit()
                return
