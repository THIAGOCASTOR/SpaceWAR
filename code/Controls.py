import pygame
from pygame import Surface
from code.Const import WIN_WIDTH, WIN_HEIGHT, C_WHITE, C_LIGHTBLUE, FONT_TITLE, C_YELLOW
from code.Entity import Entity
from code.EntityFactory import EntityFactory


class Controls:

    def __init__(self, window: Surface):
        self.window = window
        self.entity_list: list[Entity] = []
        self.entity_list.extend(
            EntityFactory.get_entity('ResultBg')
        )
        self.title_font = pygame.font.Font(FONT_TITLE, 60)
        self.subtitle_font = pygame.font.Font(FONT_TITLE, 30)

    def controls_text(self, text_size: int, text: str,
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

    def draw_key(self, text: str, position: tuple,
                 width: int = 70, height: int = 70):
        key_rect = pygame.Rect(0, 0, width, height)
        key_rect.center = position
        pygame.draw.rect(
            self.window,
            (21, 29, 56),
            key_rect,
            border_radius=8
        )
        pygame.draw.rect(
            self.window,
            C_LIGHTBLUE,
            key_rect,
            width=2,
            border_radius=8
        )
        self.controls_text(
            30,
            text,
            C_WHITE,
            position
        )

    def run(self):
        clock = pygame.time.Clock()
        center_x = WIN_WIDTH // 2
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
                'CONTROLS',
                C_YELLOW,
                (WIN_WIDTH // 2, 180)
            )
            self.controls_text(
                30, 'MOVEMENT',
                C_WHITE, (center_x, 260)
            )
            # Movement
            self.draw_key('UP', (center_x, 335))

            self.draw_key('LEFT', (center_x - 90, 420))
            self.draw_key('DOWN', (center_x, 420))
            self.draw_key('RIGHT', (center_x + 90, 420))
            # Shoot
            self.controls_text(
                30, 'SHOOT',
                C_WHITE, (center_x, 510)
            )
            self.draw_key(
                'SPACE', (center_x, 565), 310, 60
            )
            # Return to menu
            self.controls_text(
                30, 'RETURN TO MENU',
                C_WHITE, (center_x, 650)
            )
            self.draw_key(
                'ESC', (center_x, 710), 100, 60
            )
            self.controls_text(
                25, 'PRESS ESC TO RETURN',
                C_WHITE, (center_x, WIN_HEIGHT - 80)
            )

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key in (
                            pygame.K_ESCAPE,
                            pygame.K_RETURN
                    ):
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
