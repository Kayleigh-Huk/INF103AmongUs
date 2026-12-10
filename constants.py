import pygame

# screensize/map constants
TILEWIDTH = 16
TILEHEIGHT = 16
TILESIZE = 32
NROWS = 36
NCOLS = 28
SCREENWIDTH = NCOLS*TILEWIDTH
SCREENHEIGHT = NROWS*TILEHEIGHT
WIDTH = 1280   # 16 * 64 or 32 * 32 or 64 * 16
HEIGHT = 640  # 16 * 48 or 32 * 24 or 64 * 12
SCREENSIZE = (1280, 640)

# color definitions
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
LIGHT_GREEN = (144, 238, 144)
GRAY = (200, 200, 200)
DARK_GRAY = (150, 150, 150)
GREEN = (50, 200, 50)
RED = (200, 50, 50)
LIGHT_BLUE = (65, 105, 205)
BLUE = (0, 0, 139)

# task designations
OXYGEN = 1
UNLOCK_MANIFOLDS = 2
START_REACTOR = 3
DOWNLOAD = 4
UPLOAD = 5
ASTEROIDS = 6
TASK_LOCATIONS = {UNLOCK_MANIFOLDS: (737, 1098),
                  OXYGEN: (4161, 1553),
                  START_REACTOR : (865, 1467),
                  ASTEROIDS : (4491, 615)}
DOWNLOAD_LOCS = {"Cafeteria": (3802, 207.5),
                 "Admin": (3691, 1553),
                 "Weapons": (4435, 328),
                 "Navigation": (5419, 1095),
                 "Communications": (3913, 2469),
                 "Electrical": (2219, 1676)}

# frame settings
FPS = 60
PLAYER_SPEED = 400

# Sprite Layers
WALL_LAYER = 1
PLAYER_LAYER = 2
BOT_LAYER = 1
EFFECTS_LAYER = 3
ITEM_LAYER = 1

# player images 
COLOR_CHOICES = ["Blue", "Green", "Yellow", "Orange", "Red"]
PLAYER_IMGS = {}
for c in COLOR_CHOICES:
    # Player left movement
    player_imgs_left = []
    # loops 1 to N-1
    for i in range(1, 18):
        player_imgs_left.append(pygame.image.load(f'Assets/Images/Player/{c}/{c.lower()}_left_walk/'+'step'+str(i)+'.png'))
    # loops 1 to N-1
    for i in range(0, 17):
        player_imgs_left[i] = pygame.transform.smoothscale(player_imgs_left[i], (64, 86))

    # Player right movement
    player_imgs_right = []
    # loops 1 to 17
    for i in range(1, 18):
        player_imgs_right.append(pygame.image.load(f'Assets/Images/Player/{c}/{c.lower()}_right_walk/'+'step'+str(i)+'.png'))
    # loops 1 to 16
    for i in range(0, 17):
        player_imgs_right[i] = pygame.transform.smoothscale(player_imgs_right[i], (64, 86))


    # Player down movement
    player_imgs_down = []
    for i in range(1, 19):
        player_imgs_down.append(pygame.image.load(f'Assets/Images/Player/{c}/{c.lower()}_down_walk/'+'step'+str(i)+'.png'))
    # loops 1 to 16
    for i in range(0, 18):
        player_imgs_down[i] = pygame.transform.smoothscale(player_imgs_down[i], (64, 86))

    # Player Up movement
    player_imgs_up = []
    # loops 1 to 16
    for i in range(1, 18):
        player_imgs_up.append(pygame.image.load(f'Assets/Images/Player/{c}/{c.lower()}_up_walk/'+'step'+str(i)+'.png'))
    # loops 1 to 16
    for i in range(0, 17):
        player_imgs_up[i] = pygame.transform.smoothscale(player_imgs_up[i], (64, 86))

    player_img_dead = pygame.image.load(f'Assets/Images/Player/Dead/Dead{c.lower()}.png')
    player_img_dead = pygame.transform.smoothscale(player_img_dead, (64, 86))

    PLAYER_IMGS[c] = (player_imgs_left, player_imgs_right, player_imgs_up, player_imgs_down, player_img_dead)

LOBBY_IMG = pygame.image.load('Assets/Images/menu/back2.png')
LOBBY_IMG = pygame.transform.scale(LOBBY_IMG, SCREENSIZE)