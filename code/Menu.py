import pygame
from pygame import Surface, Rect
from code.Const import WIN_WIDTH, WIN_HEIGHT, MENU_OPTION, C_WHITE, C_LIGHTBLUE


class Menu:

    def __init__(self, window: Surface):
        self.window = window

        self.surf = pygame.image.load('./asset/MenuBg.png')
        self.surf = pygame.transform.scale(
            self.surf, (WIN_WIDTH, WIN_HEIGHT)
        )

        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self):
        clock = pygame.time.Clock()
        menu_option = 0
        pygame.mixer.music.load('./asset/Menu.mp3')
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

        while True:
            clock.tick(60)

            self.window.blit(source=self.surf, dest=self.rect)
            self.menu_text(65, "SpaceWAR", C_LIGHTBLUE, (WIN_WIDTH / 2, 180))
            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    text_color = C_LIGHTBLUE
                else:
                    text_color = C_WHITE

                self.menu_text(
                    25,
                    MENU_OPTION[i],
                    text_color,
                    (WIN_WIDTH / 2, 650 + 50 * i)
                )

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.mixer.music.stop()
                    return "EXIT"
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if menu_option < len(MENU_OPTION) - 1:
                            menu_option += 1
                        else:
                            menu_option = 0

                    if event.key == pygame.K_UP:
                        if menu_option > 0:
                            menu_option -= 1
                        else:
                            menu_option = len(MENU_OPTION) - 1
                    if event.key == pygame.K_RETURN:
                        pygame.mixer.music.stop()
                        return MENU_OPTION[menu_option]

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):

        text_font = pygame.font.SysFont("Lucida Console", text_size)
        text_surf = text_font.render(text, True, text_color)
        text_rect = text_surf.get_rect(center=text_center_pos)

        self.window.blit(source=text_surf, dest=text_rect)
