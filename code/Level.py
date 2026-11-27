import pygame
import random
from pygame import Surface
from code.Entity import Entity
from code.EntityFactory import EntityFactory
from code.Player import Player
from code.PlayerShot import PlayerShot
from code.Enemy import Enemy
from code.Const import EVENT_ENEMY, ENEMY_SPAWN_TIME, WIN_HEIGHT
from code.EnemyShot import EnemyShot
from code.EntityMediator import EntityMediator


class Level:

    def __init__(self, window: Surface, name: str):
        self.window = window
        self.name = name

        self.entity_list: list[Entity] = []

        self.entity_list.extend(
            EntityFactory.get_entity('Level1Bg')
        )
        self.entity_list.append(
            EntityFactory.get_entity('Player1')
        )

    def run(self):
        pygame.mixer.music.load(f'./asset/{self.name}.mp3')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
        clock = pygame.time.Clock()
        pygame.time.set_timer(EVENT_ENEMY, ENEMY_SPAWN_TIME)

        while True:
            clock.tick(60)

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

            EntityMediator.verify_collision_all(self.entity_list)
            EntityMediator.verify_health(self.entity_list)

            player_alive = False
            for ent in self.entity_list:

                if isinstance(ent, Player):
                    player_alive = True
                    break
            if not player_alive:
                pygame.time.set_timer(EVENT_ENEMY, 0)
                pygame.mixer.music.stop()
                return True

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.mixer.music.stop()
                    pygame.time.set_timer(EVENT_ENEMY, 0)
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.mixer.music.stop()
                        pygame.time.set_timer(EVENT_ENEMY, 0)
                        return True
                if event.type == EVENT_ENEMY:
                    enemy_name = random.choice(
                        ('Enemy1', 'Enemy2', 'Enemy3')
                    )
                    self.entity_list.append(
                        EntityFactory.get_entity(enemy_name)
                    )
