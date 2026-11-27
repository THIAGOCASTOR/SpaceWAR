import pygame
from code.Entity import Entity
from code.Const import ENTITY_SPEED, PLAYER_SHOT_SIZE


class PlayerShot(Entity):

    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)

        self.surf = self.surf.subsurface(
            self.surf.get_bounding_rect()
        ).copy()

        self.surf = pygame.transform.scale(
            self.surf, PLAYER_SHOT_SIZE
        )

        self.rect = self.surf.get_rect(
            midbottom=position
        )

    def move(self):
        self.rect.centery -= ENTITY_SPEED[self.name]
