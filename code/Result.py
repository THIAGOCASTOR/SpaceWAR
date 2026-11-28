import pygame
from pygame import Surface
from code.Const import WIN_WIDTH, WIN_HEIGHT, C_WHITE, C_RED, C_GREEN, FONT_TITLE
from code.Entity import Entity
from code.EntityFactory import EntityFactory


class Result:

    def __init__(self, window: Surface, result: str, score: int):
        self.window = window
        self.result = result
        self.score = score
        self.entity_list: list[Entity] = []
        self.entity_list.extend(
            EntityFactory.get_entity('ResultBg')
        )
        self.title_font = pygame.font.Font(FONT_TITLE, 50)
        self.subtitle_font = pygame.font.Font(FONT_TITLE, 90)
        self.subtitle_font2 = pygame.font.Font(FONT_TITLE, 65)

    def run(self):
        clock = pygame.time.Clock()
        if self.result == 'GAME_OVER':
            pygame.mixer.music.load('./asset/GameOver.mp3')
        elif self.result == 'WIN':
            pygame.mixer.music.load('./asset/Victory.mp3')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
        while True:
            clock.tick(60)
            for ent in self.entity_list:
                ent.move()
                self.window.blit(ent.surf, ent.rect)
            self.draw_text(
                self.title_font,
                'SpaceWAR',
                C_WHITE,
                (WIN_WIDTH // 2, WIN_HEIGHT // 6),
                outline_color=(90, 120, 255),
                shadow_color=(10, 10, 40),
                shadow_offset=4
            )
            if self.result == 'GAME_OVER':
                self.draw_text(
                    self.subtitle_font2,
                    'GAME OVER',
                    C_RED,
                    (WIN_WIDTH // 2, WIN_HEIGHT // 3),
                    outline_color=(90, 120, 255),
                    shadow_color=(10, 10, 40),
                    shadow_offset=4
                )
            elif self.result == 'WIN':
                self.draw_text(
                    self.subtitle_font,
                    'VICTORY',
                    C_GREEN,
                    (WIN_WIDTH // 2, WIN_HEIGHT // 3),
                    outline_color=(90, 120, 255),
                    shadow_color=(10, 10, 40),
                    shadow_offset=4
                )
            self.result_text(
                35,
                f'FINAL SCORE: {self.score}',
                C_WHITE,
                (WIN_WIDTH // 2, WIN_HEIGHT // 2)
            )
            self.result_text(
                25,
                'PRESS ENTER TO CONTINUE',
                C_WHITE,
                (WIN_WIDTH // 2, int(WIN_HEIGHT * 0.8))
            )

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.mixer.music.stop()
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                        pygame.mixer.music.stop()
                        return True

    def result_text(self, text_size: int, text: str,
                    text_color: tuple, text_center_pos: tuple):
        text_font = pygame.font.Font(None, text_size)
        text_surf = text_font.render(
            text,
            True,
            text_color
        )
        text_rect = text_surf.get_rect(
            center=text_center_pos
        )
        self.window.blit(text_surf, text_rect)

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
