import pygame
from code.Const import WIN_WIDTH, WIN_HEIGHT, LEVEL_LIST
from code.Menu import Menu
from code.Level import Level
from code.Result import Result
from code.Score import Score
from code.Controls import Controls
from code.EntityMediator import EntityMediator


class Game:

    def __init__(self):
        pygame.init()
        EntityMediator.load_sounds()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption("SpaceWAR")
        icon = pygame.image.load('./asset/Icon.png')
        icon = pygame.transform.scale(icon, (32, 32))
        pygame.display.set_icon(icon)

    def run(self):
        while True:
            menu = Menu(self.window)
            menu_return = menu.run()
            if menu_return == "NEW GAME":
                score = 0
                for level_name in LEVEL_LIST:
                    level = Level(self.window, level_name, score)
                    level_return = level.run()
                    score = level.score
                    if level_return == 'QUIT':
                        pygame.quit()
                        return
                    elif level_return == 'MENU':
                        break
                    elif level_return == 'GAME_OVER':
                        result = Result(self.window, 'GAME_OVER', score)
                        if not result.run():
                            pygame.quit()
                            return
                        score_screen = Score(self.window)
                        if not score_screen.save(score):
                            pygame.quit()
                            return
                        break
                    elif level_return == 'WIN':
                        print(f'{level_name} concluído!')
                else:
                    result = Result(self.window, 'WIN', score)
                    if not result.run():
                        pygame.quit()
                        return
                    score_screen = Score(self.window)
                    if not score_screen.save(score):
                        pygame.quit()
                        return
            elif menu_return == "SCORE":
                score_screen = Score(self.window)
                if not score_screen.show():
                    pygame.quit()
                    return
            elif menu_return == "CONTROLS":
                controls = Controls(self.window)
                if not controls.run():
                    pygame.quit()
                    return
            elif menu_return == "EXIT":
                print("Fechando jogo...")
                pygame.quit()
                return
