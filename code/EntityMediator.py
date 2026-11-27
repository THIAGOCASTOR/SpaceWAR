from code.Entity import Entity
from code.Player import Player
from code.Enemy import Enemy
from code.PlayerShot import PlayerShot
from code.EnemyShot import EnemyShot

class EntityMediator:

    @staticmethod
    def verify_collision(ent1: Entity, ent2: Entity):
        if ent1.health <= 0 or ent2.health <= 0:
            return

        if ent1.rect.colliderect(ent2.rect):

            if isinstance(ent1, PlayerShot) and isinstance(ent2, Enemy):
                ent2.health -= ent1.damage
                ent1.health = 0

            elif isinstance(ent1, EnemyShot) and isinstance(ent2, Player):
                ent2.health -= ent1.damage
                ent1.health = 0

            elif isinstance(ent1, Player) and isinstance(ent2, Enemy):
                ent1.health -= ent2.damage
                ent2.health = 0

    @staticmethod
    def verify_collision_all(entity_list: list[Entity]):

        for i in range(len(entity_list)):

            for j in range(i + 1, len(entity_list)):
                EntityMediator.verify_collision(
                    entity_list[i], entity_list[j]
                )

                EntityMediator.verify_collision(
                    entity_list[j], entity_list[i]
                )

    @staticmethod
    def verify_health(entity_list: list[Entity]):

        for ent in entity_list[:]:

            if ent.health <= 0:
                entity_list.remove(ent)

