import pygame

# C
C_WHITE = (255, 255, 255)
C_BLACK = (0, 0, 0)
C_RED = (255, 0, 0)
C_GREEN = (0, 255, 0)
C_BLUE = (0, 0, 255)
C_LIGHTBLUE = (99, 121, 250)
C_YELLOW = (255, 255, 0)
C_GRAY = (60, 60, 60)

# D
DB_NAME = 'SpaceWAR.db'

# E
ENTITY_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg1': 1,
    'Level1Bg2': 2,
    'Level1Bg3': 3,
    'Level1Bg4': 4,
    'Level1Bg5': 5,
    'Level1Bg6': 6,
    'Level2Bg0': 0,
    'Level2Bg1': 1,
    'Level2Bg2': 2,
    'Level2Bg3': 3,
    'Level2Bg4': 4,
    'Level2Bg5': 5,
    'Level2Bg6': 6,
    'Level3Bg0': 0,
    'Level3Bg1': 1,
    'Level3Bg2': 2,
    'Level3Bg3': 3,
    'Level3Bg4': 4,
    'Level3Bg5': 5,
    'Level3Bg6': 6,
    'Player1': 7,
    'Player1Shot': 12,
    'Enemy1': 2,
    'Enemy2': 3,
    'Enemy3': 4,
    'EnemyShot': 8,
}
EVENT_ENEMY = pygame.USEREVENT + 1
ENEMY_SPAWN_TIME = {
    'Level1': 1800,
    'Level2': 1400,
    'Level3': 1000
}
ENEMY_SPAWN_CHANCE = {
    'Level1': (60, 30, 10),
    'Level2': (30, 45, 25),
    'Level3': (15, 35, 50)
}
ENEMY_SIZE = {
    'Enemy1': (100, 100),
    'Enemy2': (110, 110),
    'Enemy3': (120, 120),
}
ENEMY_SHOT_SIZE = (20, 40)
ENEMY_SHOT_DELAY = {
    'Enemy1': 1800,
    'Enemy2': 1400,
    'Enemy3': 1000,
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

# F
FONT_TITLE = './asset/fonts/SpaceFont.ttf'

# H
HEALTH_BAR_WIDTH = 150
HEALTH_BAR_HEIGHT = 15

# L
LEVEL_LIST = ('Level1', 'Level2', 'Level3')
LEVEL_TIME = {
    'Level1': 60,
    'Level2': 90,
    'Level3': 120
}
LEVEL_INTRO_TIME = 3000
LEVEL_TITLE = {
    'Level1': 'DEEP SPACE',
    'Level2': 'ASTEROID FIELD',
    'Level3': 'FINAL FRONTIER'
}
LEVEL_COLOR = {
    'Level1': C_LIGHTBLUE,
    'Level2': (210, 148, 255),
    'Level3': (255, 113, 67)
}

# M
MENU_OPTION = (
    'NEW GAME',
    'SCORE',
    'CONTROLS',
    'EXIT'
)

# P
PLAYER_SIZE = (100, 100)
PLAYER_SHOT_SIZE = (20, 40)
PLAYER_SHOT_DELAY = 200

# R
RESULT_BG_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg3': 1,
    'Level1Bg4': 2,
    'Level1Bg5': 3,
    'Level1Bg6': 4
}

# S
SFX_VOLUME = {
    'PlayerShot': 0.2,
    'PlayerHit': 0.5,
    'Explosion': 0.4
}

# W
WIN_WIDTH = 540
WIN_HEIGHT = 960
