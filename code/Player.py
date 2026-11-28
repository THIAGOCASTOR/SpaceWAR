import pygame
from code.Entity import Entity
from code.Const import WIN_WIDTH, WIN_HEIGHT, ENTITY_SPEED, PLAYER_SIZE, PLAYER_SHOT_DELAY, SFX_VOLUME
from code.PlayerShot import PlayerShot


class Player(Entity):

    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.surf = pygame.transform.scale(
            self.surf, PLAYER_SIZE
        )
        self.rect = self.surf.get_rect(
            centerx=position[0], centery=position[1]
        )
        self.last_shot = -PLAYER_SHOT_DELAY
        self.shot_sound = pygame.mixer.Sound(
            './asset/PlayerShot.wav'
        )
        self.shot_sound.set_volume(
            SFX_VOLUME['PlayerShot']
        )

    def move(self):
        pressed_key = pygame.key.get_pressed()

        if pressed_key[pygame.K_UP]:
            self.rect.centery -= ENTITY_SPEED[self.name]
        if pressed_key[pygame.K_DOWN]:
            self.rect.centery += ENTITY_SPEED[self.name]
        if pressed_key[pygame.K_LEFT]:
            self.rect.centerx -= ENTITY_SPEED[self.name]
        if pressed_key[pygame.K_RIGHT]:
            self.rect.centerx += ENTITY_SPEED[self.name]
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIN_WIDTH:
            self.rect.right = WIN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > WIN_HEIGHT:
            self.rect.bottom = WIN_HEIGHT

    def shoot(self):
        pressed_key = pygame.key.get_pressed()
        current_time = pygame.time.get_ticks()

        if pressed_key[pygame.K_SPACE]:

            if current_time - self.last_shot >= PLAYER_SHOT_DELAY:
                self.last_shot = current_time
                self.shot_sound.play()
                return PlayerShot(
                    f'{self.name}Shot',
                    self.rect.midtop
                )

        return None