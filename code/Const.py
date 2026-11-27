import pygame

# C
C_WHITE = (255, 255, 255)
C_BLACK = (0, 0, 0)
C_RED = (255, 0, 0)
C_GREEN = (0, 255, 0)
C_BLUE = (0, 0, 255)
C_LIGHTBLUE = (99, 121, 250)
C_YELLOW = (255, 255, 0)

# E
ENTITY_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg1': 1,
    'Level1Bg2': 2,
    'Level1Bg3': 3,
    'Level1Bg4': 4,
    'Level1Bg5': 5,
    'Level1Bg6': 6,
    'Player1': 5,
    'Player1Shot': 12,
    'Enemy1': 2,
    'Enemy2': 3,
    'Enemy3': 4,
    'EnemyShot': 8,
}
EVENT_ENEMY = pygame.USEREVENT + 1
ENEMY_SPAWN_TIME = 1500
ENEMY_SIZE = {
    'Enemy1': (100, 100),
    'Enemy2': (110, 110),
    'Enemy3': (120, 120),
}
ENEMY_SHOT_SIZE = (20, 40)
ENEMY_SHOT_DELAY = {
    'Enemy1': 1500,
    'Enemy2': 1000,
    'Enemy3': 750,
}
ENTITY_HEALTH = {
    'Player1': 100,
    'Player1Shot': 1,
    'Enemy1': 30,
    'Enemy2': 50,
    'Enemy3': 80,
    'EnemyShot': 1,
}
ENTITY_DAMAGE = {
    'Player1': 30,
    'Player1Shot': 20,
    'Enemy1': 10,
    'Enemy2': 20,
    'Enemy3': 30,
    'EnemyShot': 10,
}
ENTITY_SCORE = {
    'Enemy1': 100,
    'Enemy2': 200,
    'Enemy3': 300,
}

# M
MENU_OPTION = (
    'NEW GAME',
    'SCORE',
    'EXIT'
)

# P
PLAYER_SIZE = (100, 100)
PLAYER_SHOT_SIZE = (20, 40)
PLAYER_SHOT_DELAY = 200

# W
WIN_WIDTH = 540
WIN_HEIGHT = 960
