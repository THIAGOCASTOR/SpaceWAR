import pygame
import random
from code.Entity import Entity
from code.Const import ENTITY_SPEED, ENEMY_SIZE, ENEMY_SHOT_DELAY
from code.EnemyShot import EnemyShot


class Enemy(Entity):

    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.surf = pygame.transform.scale(
            self.surf, ENEMY_SIZE[self.name]
        )
        self.rect = self.surf.get_rect(
            midbottom=position
        )
        self.last_shot = pygame.time.get_ticks()
        self.shot_delay = ENEMY_SHOT_DELAY[self.name]
        self.shot_delay += random.randint(0, 500)

    def move(self):
        self.rect.centery += ENTITY_SPEED[self.name]

    def shoot(self):
        current_time = pygame.time.get_ticks()

        if self.rect.bottom <= 0:
            return None
        if current_time - self.last_shot >= self.shot_delay:
            self.last_shot = current_time

            return EnemyShot(
                'EnemyShot',
                self.rect.midbottom
            )
        return None
