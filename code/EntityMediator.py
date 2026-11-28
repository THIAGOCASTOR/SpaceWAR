import pygame
from code.Entity import Entity
from code.Player import Player
from code.Enemy import Enemy
from code.PlayerShot import PlayerShot
from code.EnemyShot import EnemyShot
from code.Const import ENTITY_SCORE, SFX_VOLUME


class EntityMediator:

    @staticmethod
    def verify_collision(ent1: Entity, ent2: Entity):
        if ent1.health <= 0 or ent2.health <= 0:
            return 0
        if ent1.rect.colliderect(ent2.rect):
            if isinstance(ent1, PlayerShot) and isinstance(ent2, Enemy):
                ent2.health -= ent1.damage
                ent1.health = 0
                if ent2.health <= 0:
                    return ENTITY_SCORE[ent2.name]
            elif isinstance(ent1, EnemyShot) and isinstance(ent2, Player):
                ent2.health -= ent1.damage
                ent1.health = 0
                EntityMediator.hit_sound.play()
            elif isinstance(ent1, Player) and isinstance(ent2, Enemy):
                ent1.health -= ent2.damage
                ent2.health = 0
                EntityMediator.hit_sound.play()
        return 0

    @staticmethod
    def verify_collision_all(entity_list: list[Entity]):
        score = 0
        collision_list = [
            ent for ent in entity_list
            if isinstance(ent, (Player, Enemy, PlayerShot, EnemyShot))
        ]
        for i in range(len(collision_list)):
            for j in range(i + 1, len(collision_list)):
                score += EntityMediator.verify_collision(
                    collision_list[i], collision_list[j]
                )
                score += EntityMediator.verify_collision(
                    collision_list[j], collision_list[i]
                )
        return score

    @staticmethod
    def verify_health(entity_list: list[Entity]):
        for ent in entity_list[:]:
            if ent.health <= 0:
                if isinstance(ent, (Player, Enemy)):
                    EntityMediator.explosion_sound.play()
                entity_list.remove(ent)

    @staticmethod
    def load_sounds():
        EntityMediator.hit_sound = pygame.mixer.Sound(
            './asset/PlayerHit.wav'
        )
        EntityMediator.hit_sound.set_volume(
            SFX_VOLUME['PlayerHit']
        )
        EntityMediator.explosion_sound = pygame.mixer.Sound(
            './asset/Explosion.wav'
        )
        EntityMediator.explosion_sound.set_volume(
            SFX_VOLUME['Explosion']
        )
