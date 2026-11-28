import pygame
from code.Entity import Entity
from code.Const import WIN_WIDTH, WIN_HEIGHT, ENTITY_SPEED


class Background(Entity):

    def __init__(self, name: str, position: tuple, speed=None):
        super().__init__(name, position)
        self.speed = ENTITY_SPEED[name] if speed is None else speed
        self.surf = pygame.transform.scale(
            self.surf, (WIN_WIDTH, WIN_HEIGHT)
        )
        self.rect = self.surf.get_rect(
            left=position[0], top=position[1]
        )

    def move(self):
        self.rect.centery += self.speed
        if self.rect.top >= WIN_HEIGHT:
            self.rect.y -= WIN_HEIGHT * 2
