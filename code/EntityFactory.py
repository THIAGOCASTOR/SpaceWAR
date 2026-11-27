import random
from code.Background import Background
from code.Const import WIN_WIDTH, WIN_HEIGHT, ENEMY_SIZE
from code.Player import Player
from code.Enemy import Enemy


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
        match entity_name:
            case 'Level1Bg':
                list_bg = []

                for i in range(7):
                    list_bg.append(
                        Background(f'Level1Bg{i}', (0, 0))
                    )
                    list_bg.append(
                        Background(f'Level1Bg{i}', (0, -WIN_HEIGHT))
                    )
                return list_bg
            case 'Player1':
                return Player(
                    'Player1', (WIN_WIDTH // 2, WIN_HEIGHT - 100)
                )
            case 'Enemy1' | 'Enemy2' | 'Enemy3':
                enemy_width = ENEMY_SIZE[entity_name][0]
                position_x = random.randint(
                    enemy_width // 2,
                    WIN_WIDTH - enemy_width // 2
                )
                return Enemy(
                    entity_name, (position_x, 0)
                )
        return None
