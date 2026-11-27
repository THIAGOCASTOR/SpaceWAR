import pygame
from code.Entity import Entity
from code.Const import WIN_WIDTH, WIN_HEIGHT, ENTITY_SPEED


class Background(Entity):

    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)

        self.surf = pygame.transform.scale(
            self.surf, (WIN_WIDTH, WIN_HEIGHT)
        )

        self.rect = self.surf.get_rect(
            left=position[0], top=position[1]
        )

    def move(self):
        self.rect.centery += ENTITY_SPEED[self.name]

        if self.rect.top >= WIN_HEIGHT:
            self.rect.y -= WIN_HEIGHT * 2
