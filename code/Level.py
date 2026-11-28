import pygame
import random
import math
from pygame import Surface
from code.Entity import Entity
from code.EntityFactory import EntityFactory
from code.Player import Player
from code.PlayerShot import PlayerShot
from code.Enemy import Enemy
from code.Const import EVENT_ENEMY, ENEMY_SPAWN_TIME, WIN_HEIGHT, WIN_WIDTH, ENTITY_HEALTH, HEALTH_BAR_WIDTH, \
    HEALTH_BAR_HEIGHT, \
    C_GREEN, C_RED, C_GRAY, C_WHITE, LEVEL_TIME, ENEMY_SPAWN_CHANCE, LEVEL_INTRO_TIME, LEVEL_TITLE, LEVEL_COLOR, \
    FONT_TITLE
from code.EnemyShot import EnemyShot
from code.EntityMediator import EntityMediator
from code.Background import Background


class Level:

    def __init__(self, window: Surface, name: str, score: int = 0):
        self.window = window
        self.name = name
        self.score = score
        self.font = pygame.font.Font(None, 30)
        self.entity_list: list[Entity] = []
        self.level_time = LEVEL_TIME[self.name]
        self.remaining_time = self.level_time
        self.entity_list.extend(
            EntityFactory.get_entity(f'{self.name}Bg')
        )
        self.entity_list.append(
            EntityFactory.get_entity('Player1')
        )
        self.title_font = pygame.font.Font(FONT_TITLE, 65)

    def run(self):
        pygame.time.set_timer(EVENT_ENEMY, 0)
        pygame.event.clear(EVENT_ENEMY)
        intro_return = self.intro()
        if intro_return != 'START':
            return intro_return
        pygame.mixer.music.load(f'./asset/{self.name}.mp3')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
        clock = pygame.time.Clock()
        pygame.time.set_timer(
            EVENT_ENEMY,
            ENEMY_SPAWN_TIME[self.name]
        )

        while True:
            delta_time = clock.tick(60) / 1000

            self.remaining_time = max(
                0, self.remaining_time - delta_time
            )

            for ent in self.entity_list[:]:
                ent.move()
                self.window.blit(source=ent.surf, dest=ent.rect)
                if isinstance(ent, Player):
                    shot = ent.shoot()
                    if shot is not None:
                        self.entity_list.append(shot)
                if isinstance(ent, PlayerShot):
                    if ent.rect.bottom <= 0:
                        self.entity_list.remove(ent)
                if isinstance(ent, Enemy):
                    if ent.rect.top >= WIN_HEIGHT:
                        self.entity_list.remove(ent)
                    else:
                        shot = ent.shoot()
                        if shot is not None:
                            self.entity_list.append(shot)
                if isinstance(ent, EnemyShot):
                    if ent.rect.top >= WIN_HEIGHT:
                        self.entity_list.remove(ent)

            self.score += EntityMediator.verify_collision_all(
                self.entity_list
            )
            EntityMediator.verify_health(self.entity_list)

            player_alive = False
            for ent in self.entity_list:
                if isinstance(ent, Player):
                    player_alive = True
                    self.draw_health_bar(ent)
                    break
            if not player_alive:
                pygame.time.set_timer(EVENT_ENEMY, 0)
                pygame.mixer.music.stop()
                return 'GAME_OVER'
            if self.remaining_time <= 0:
                pygame.time.set_timer(EVENT_ENEMY, 0)
                pygame.mixer.music.stop()
                return 'WIN'

            self.draw_score()
            self.draw_timer()

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.mixer.music.stop()
                    pygame.time.set_timer(EVENT_ENEMY, 0)
                    return 'QUIT'
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.mixer.music.stop()
                        pygame.time.set_timer(EVENT_ENEMY, 0)
                        return 'MENU'
                if event.type == EVENT_ENEMY:
                    enemy_name = random.choices(
                        ('Enemy1', 'Enemy2', 'Enemy3'),
                        weights=ENEMY_SPAWN_CHANCE[self.name],
                        k=1
                    )[0]
                    self.entity_list.append(
                        EntityFactory.get_entity(enemy_name)
                    )

    def draw_health_bar(self, player: Player):
        max_health = ENTITY_HEALTH[player.name]
        health_percentage = max(0, player.health) / max_health
        bar_width = int(HEALTH_BAR_WIDTH * health_percentage)
        pygame.draw.rect(
            self.window,
            C_GRAY,
            (10, 10, HEALTH_BAR_WIDTH, HEALTH_BAR_HEIGHT)
        )
        pygame.draw.rect(
            self.window,
            C_GREEN if health_percentage > 0.3 else C_RED,
            (10, 10, bar_width, HEALTH_BAR_HEIGHT)
        )

    def draw_score(self):
        score_text = self.font.render(
            f'SCORE: {self.score}',
            True,
            C_WHITE
        )
        score_rect = score_text.get_rect(
            top=10,
            right=WIN_WIDTH - 10
        )
        self.window.blit(score_text, score_rect)

    def draw_timer(self):
        timer_text = self.font.render(
            f'TIME: {math.ceil(self.remaining_time)}s',
            True,
            C_WHITE
        )
        timer_rect = timer_text.get_rect(
            top=35,
            centerx=WIN_WIDTH // 2
        )
        self.window.blit(timer_text, timer_rect)

    def level_text(self, text_size: int, text: str,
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

    def intro(self):

        clock = pygame.time.Clock()
        start_time = pygame.time.get_ticks()

        while True:
            clock.tick(60)
            elapsed_time = pygame.time.get_ticks() - start_time
            if elapsed_time >= LEVEL_INTRO_TIME:
                return 'START'
            countdown = (LEVEL_INTRO_TIME - elapsed_time + 999) // 1000
            for ent in self.entity_list:
                if isinstance(ent, Background):
                    ent.move()
                    self.window.blit(ent.surf, ent.rect)
            self.draw_text(
                self.title_font,
                'SpaceWAR',
                C_WHITE,
                (WIN_WIDTH // 2, 150),
                outline_color=(90, 120, 255),
                shadow_color=(10, 10, 40),
                shadow_offset=4
            )
            self.level_text(
                60,
                f'LEVEL 0{self.name[-1]}',
                C_WHITE,
                (WIN_WIDTH // 2, 300)
            )
            self.level_text(
                45,
                LEVEL_TITLE[self.name],
                LEVEL_COLOR[self.name],
                (WIN_WIDTH // 2, 380)
            )
            self.level_text(
                30,
                f'SURVIVE FOR {self.level_time} SECONDS',
                C_WHITE,
                (WIN_WIDTH // 2, 470)
            )
            self.level_text(
                100,
                str(countdown),
                C_WHITE,
                (WIN_WIDTH // 2, 620)
            )
            self.level_text(
                40,
                'GET READY!',
                LEVEL_COLOR[self.name],
                (WIN_WIDTH // 2, 720)
            )

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'QUIT'
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return 'MENU'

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
