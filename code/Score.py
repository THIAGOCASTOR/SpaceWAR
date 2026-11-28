import pygame
from datetime import datetime
from pygame import Surface
from code.Const import WIN_WIDTH, WIN_HEIGHT, C_WHITE, C_YELLOW, C_LIGHTBLUE, DB_NAME, FONT_TITLE
from code.DBProxy import DBProxy
from code.Entity import Entity
from code.EntityFactory import EntityFactory


class Score:

    def __init__(self, window: Surface):
        self.window = window
        self.entity_list: list[Entity] = []
        self.entity_list.extend(
            EntityFactory.get_entity('ResultBg')
        )
        self.title_font = pygame.font.Font(FONT_TITLE, 60)
        self.subtitle_font = pygame.font.Font(FONT_TITLE, 45)

    def score_text(self, text_size: int, text: str,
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

    def save(self, score: int):

        player_name = ''
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)
            for ent in self.entity_list:
                ent.move()
                self.window.blit(ent.surf, ent.rect)
            self.draw_text(
                self.title_font,
                'SpaceWAR',
                C_WHITE,
                (WIN_WIDTH // 2, 100),
                outline_color=(90, 120, 255),
                shadow_color=(10, 10, 40),
                shadow_offset=4
            )
            self.draw_text(
                self.subtitle_font,
                'SAVE SCORE',
                C_YELLOW,
                (WIN_WIDTH // 2, WIN_HEIGHT // 3)
            )
            self.score_text(
                35,
                f'FINAL SCORE: {score}',
                C_WHITE,
                (WIN_WIDTH // 2, int(WIN_HEIGHT * 0.45))
            )
            self.score_text(
                30,
                'ENTER YOUR NAME',
                C_WHITE,
                (WIN_WIDTH // 2, int(WIN_HEIGHT * 0.55))
            )
            self.score_text(
                40,
                player_name + '_',
                C_LIGHTBLUE,
                (WIN_WIDTH // 2, int(WIN_HEIGHT * 0.65))
            )
            self.score_text(
                25,
                'PRESS ENTER TO SAVE',
                C_WHITE,
                (WIN_WIDTH // 2, int(WIN_HEIGHT * 0.8))
            )

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return True
                    elif event.key == pygame.K_RETURN:
                        if player_name.strip():
                            db = DBProxy(DB_NAME)
                            db.save(
                                player_name.strip(),
                                score,
                                datetime.now().strftime('%d/%m/%Y')
                            )
                            db.close()
                            return True
                    elif event.key == pygame.K_BACKSPACE:
                        player_name = player_name[:-1]
                    else:
                        if len(player_name) < 12:
                            if event.unicode.isalnum() or event.unicode == ' ':
                                player_name += event.unicode.upper()

    def show(self):
        db = DBProxy(DB_NAME)
        score_list = db.retrieve_top10()
        db.close()
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)
            for ent in self.entity_list:
                ent.move()
                self.window.blit(ent.surf, ent.rect)
            self.draw_text(
                self.title_font,
                'SpaceWAR',
                C_WHITE,
                (WIN_WIDTH // 2, 100),
                outline_color=(90, 120, 255),
                shadow_color=(10, 10, 40),
                shadow_offset=4
            )
            self.draw_text(
                self.subtitle_font,
                'TOP 10 SCORES',
                C_YELLOW,
                (WIN_WIDTH // 2, 180)
            )
            self.score_text(
                25, 'POS', C_LIGHTBLUE, (40, 230)
            )
            self.score_text(
                25, 'NAME', C_LIGHTBLUE, (160, 230)
            )
            self.score_text(
                25, 'SCORE', C_LIGHTBLUE, (330, 230)
            )
            self.score_text(
                25, 'DATE', C_LIGHTBLUE, (460, 230)
            )
            for i, (name, score, date) in enumerate(score_list):
                y = 280 + i * 50
                color = C_YELLOW if i == 0 else C_WHITE
                self.score_text(
                    25, str(i + 1), color, (40, y)
                )
                self.score_text(
                    25, name, color, (160, y)
                )
                self.score_text(
                    25, str(score), color, (330, y)
                )
                self.score_text(
                    25, date, color, (460, y)
                )
            if not score_list:
                self.score_text(
                    30,
                    'NO SCORES YET',
                    C_WHITE,
                    (WIN_WIDTH // 2, WIN_HEIGHT // 2)
                )
            self.score_text(
                25,
                'PRESS ESC TO RETURN',
                C_WHITE,
                (WIN_WIDTH // 2, WIN_HEIGHT - 80)
            )

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_ESCAPE, pygame.K_RETURN):
                        return True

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