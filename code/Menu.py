import pygame
from pygame import Surface
from code.Const import WIN_WIDTH, WIN_HEIGHT, MENU_OPTION, C_WHITE, C_LIGHTBLUE, C_BLACK, FONT_TITLE


class Menu:

    def __init__(self, window: Surface):
        self.window = window
        self.surf = pygame.image.load('./asset/MenuBg.png')
        self.surf = pygame.transform.scale(
            self.surf, (WIN_WIDTH, WIN_HEIGHT)
        )
        self.title_font = pygame.font.Font(FONT_TITLE, 72)
        self.option_font = pygame.font.Font(FONT_TITLE, 28)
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
            self.draw_text(
                self.title_font,
                'SpaceWAR',
                C_WHITE,
                (WIN_WIDTH // 2, 180),
                outline_color=(90, 120, 255),
                shadow_color=(10, 10, 40),
                shadow_offset=4
            )
            for i in range(len(MENU_OPTION)):

                selected = i == menu_option

                text = MENU_OPTION[i]

                if selected:
                    text = f'> {text} <'

                color = C_LIGHTBLUE if selected else C_WHITE

                self.draw_text(
                    self.option_font,
                    text,
                    color,
                    (WIN_WIDTH // 2, 650 + 50 * i),
                    outline_color=(25, 25, 60),
                    shadow_color=C_BLACK,
                    shadow_offset=2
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

    def draw_text(self, font, text, color, center_pos,
                  outline_color=(20, 20, 60),
                  shadow_color=(0, 0, 0),
                  shadow_offset=4):
        # Sombra
        shadow_surf = font.render(text, True, shadow_color)
        shadow_rect = shadow_surf.get_rect(
            center=(
                center_pos[0] + shadow_offset,
                center_pos[1] + shadow_offset
            )
        )
        self.window.blit(shadow_surf, shadow_rect)
        # Contorno
        outline_surf = font.render(text, True, outline_color)
        for dx, dy in [
            (-2, 0), (2, 0),
            (0, -2), (0, 2),
            (-2, -2), (-2, 2),
            (2, -2), (2, 2)
        ]:
            outline_rect = outline_surf.get_rect(
                center=(
                    center_pos[0] + dx,
                    center_pos[1] + dy
                )
            )
            self.window.blit(outline_surf, outline_rect)
        # Texto principal
        text_surf = font.render(text, True, color)
        text_rect = text_surf.get_rect(center=center_pos)
        self.window.blit(text_surf, text_rect)
