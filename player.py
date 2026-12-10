"""
Code in this file was modified from the following Github repo:
https://github.com/AI0702/Among-Us-clone/tree/main 

All credit goes to the creators of the repository.
"""
import pygame as pg
from constants import *
from pygame.math import Vector2 as vec

class Player(pg.sprite.Sprite):
    def __init__(self, game, pos, player_id, player_islocal, player_colour):
        self._layer = PLAYER_LAYER
        if player_islocal:
            self.groups = game.all_sprites
        else:
            self.groups = game.all_sprites, game.player_sprites

        pg.sprite.Sprite.__init__(self, self.groups)
        self.game = game

        self.player_id = player_id
        self.alive_status = True
        self.player_islocal = player_islocal
        self.player_imgs_left = []
        self.player_imgs_right = []
        self.player_imgs_down = []
        self.player_imgs_up = []
        self.image = PLAYER_IMGS[player_colour][0][0]
        self.sync_img = "self.Players[p[0]].player_imgs_down"
        self.sync_img_index = "[0]"
        self.left_img_index = 0
        self.right_img_index = 0
        self.up_img_index = 0
        self.down_img_index = 0
        self.player_colour = player_colour

        self.player_imgs_left = PLAYER_IMGS[player_colour][0]
        self.player_imgs_right = PLAYER_IMGS[player_colour][1]
        self.player_imgs_down = PLAYER_IMGS[player_colour][3]
        self.player_imgs_up = PLAYER_IMGS[player_colour][2]
        self.image_dead = PLAYER_IMGS[player_colour][4]
        
        self.rect = self.image.get_rect()
        self.hit_rect = self.rect
        self.vel = vec(0, 0)    
        self.pos = vec(pos)
        self.pos_corpse = vec(0, 0)
        self.pos_corpse_img = "self.Players[p[0]].image_dead"
        self.pos_corpse_img_index = ""
        self.ghost_img = "self.invsible_player_image"
        self.ghost_img_index = ""
        self.last_played = 0
        self.now = 0
        self.tasks_completed = 0
        self.victim_id = 0
        self.victim_id_report = 0
        self.imposter = False
        self.voted = None
        self.got_votes = 0
        self.got_reported = False
        
    # Check which key or combination of keys are being pressed
    # Control player movement speed
    def get_keys(self):
        if self.player_islocal == True and self.alive_status == True and self.game.emergency == False:
            self.vel = vec(0, 0)
            keys = pg.key.get_pressed()
            # key f + L/R/U/D to allow move once hidden
            if (keys[pg.K_LEFT] and not self.game.is_doing_task or keys[pg.K_a] and not self.game.is_doing_task) and self.game.invisible_play_count == 0:
                self.now = pg.time.get_ticks()
                self.image = self.player_imgs_left[self.left_img_index]
                self.sync_img = "self.Players[p[0]].player_imgs_left"
                self.sync_img_index = "[p[6]]"
                self.left_img_index += 1
                # if image is the last image of array then point it to 0 index means first image i.e restart
                if self.left_img_index >= len(self.player_imgs_left):
                    self.left_img_index = 0
                self.vel.x = - PLAYER_SPEED
            if (keys[pg.K_RIGHT] and not self.game.is_doing_task or keys[pg.K_d] and not self.game.is_doing_task) and self.game.invisible_play_count == 0:
                self.now = pg.time.get_ticks()
                self.image = self.player_imgs_right[self.right_img_index]
                self.sync_img = "self.Players[p[0]].player_imgs_right"
                self.sync_img_index = "[p[7]]"
                self.right_img_index += 1
                # if image is the last image of array then point it to 0 index means first image i.e restart
                if self.right_img_index >= len(self.player_imgs_right):
                    self.right_img_index = 0
                self.vel.x = PLAYER_SPEED
            if (keys[pg.K_UP] and not self.game.is_doing_task or keys[pg.K_w] and not self.game.is_doing_task) and self.game.invisible_play_count == 0:
                self.now = pg.time.get_ticks()
                self.image = self.player_imgs_up[self.up_img_index]
                self.sync_img = "self.Players[p[0]].player_imgs_up"
                self.sync_img_index = "[p[8]]"
                self.up_img_index += 1
                # if image is the last image of array then point it to 0 index means first image i.e restart
                if self.up_img_index >= len(self.player_imgs_up):
                    self.up_img_index = 0
                self.vel.y = - PLAYER_SPEED
            if (keys[pg.K_DOWN] and not self.game.is_doing_task or keys[pg.K_s] and not self.game.is_doing_task) and self.game.invisible_play_count == 0:
                self.now = pg.time.get_ticks()
                self.image = self.player_imgs_down[self.down_img_index]
                self.sync_img = "self.Players[p[0]].player_imgs_down"
                self.sync_img_index = "[p[9]]"
                self.down_img_index += 1
                # if image is the last image of array then point it to 0 index means first image i.e restart
                if self.down_img_index >= len(self.player_imgs_down):
                    self.down_img_index = 0
                self.vel.y = PLAYER_SPEED
            if (keys[pg.K_DOWN] and keys[pg.K_LEFT] and not self.game.is_doing_task or keys[pg.K_s] and keys[pg.K_a] and not self.game.is_doing_task or keys[pg.K_UP] and keys[pg.K_LEFT] and not self.game.is_doing_task or keys[pg.K_w] and keys[pg.K_a] and not self.game.is_doing_task) and self.game.invisible_play_count == 0:
                self.now = pg.time.get_ticks()
                self.image = self.player_imgs_left[self.left_img_index]
                self.sync_img = "self.Players[p[0]].player_imgs_left"
                self.sync_img_index = "[p[6]]"
                # left intentionally zero because upper loop is incremeting also
                # and if we also +1 in index it will double the speed of animation
                self.left_img_index += 0
                # if image is the last image of array then point it to 0 index means first image i.e restart
                if self.left_img_index >= len(self.player_imgs_left):
                    self.left_img_index = 0
            if (keys[pg.K_DOWN] and keys[pg.K_RIGHT] and not self.game.is_doing_task or keys[pg.K_s] and keys[pg.K_d] and not self.game.is_doing_task or keys[pg.K_UP] and keys[pg.K_RIGHT] and not self.game.is_doing_task or keys[pg.K_w] and keys[pg.K_d] and not self.game.is_doing_task) and self.game.invisible_play_count == 0:
                self.now = pg.time.get_ticks()
                self.left_img_index = self.right_img_index
                self.image = self.player_imgs_right[self.right_img_index]
                self.sync_img = "self.Players[p[0]].player_imgs_right"
                self.sync_img_index = "[p[7]]"
                # left intentionally zero because upper loop is incremeting also
                # and if we also +1 in index it will double the speed of animation
                self.right_img_index += 0
                # if image is the last image of array then point it to 0 index means first image i.e restart
                if self.right_img_index >= len(self.player_imgs_right):
                    self.right_img_index = 0
                self.vel.x = PLAYER_SPEED
            
            if self.vel.x != 0 and self.vel.y != 0:
                self.vel *= 0.7071

    def collide_with_walls(self, dir):
        if self.alive_status == True:    
            if dir == 'x':
                hits = pg.sprite.spritecollide(self, self.game.walls, False)
                if hits:
                # if hits with object on left or right side
                # if we hit from right -- x is +ve for right direction
                    if self.vel.x > 0:
                        self.pos.x = hits[0].rect.left - self.rect.width
                # if we hit from left -- x is -ve for left direction
                    if self.vel.x < 0:
                        self.pos.x = hits[0].rect.right
                # regardless of which direction we hit vx = 0
                    self.vel.x = 0
                    self.rect.x = self.pos.x

            if dir == 'y':
                hits = pg.sprite.spritecollide(self, self.game.walls, False)
                # hit = item/object/sprite
                # hits = hit collide with object/ walls/ spites / sprites group
                if hits:
                # if hits with object on left or right side
                # if we hit from right
                    if self.vel.y > 0:
                        self.pos.y = hits[0].rect.top - self.rect.height
                # if we hit from left
                    if self.vel.y < 0:
                        self.pos.y = hits[0].rect.bottom
                # regardless of which direction we hit vx = 0
                    self.vel.y = 0
                    self.rect.y = self.pos.y

    def update(self):
        self.get_keys()
        self.pos += self.vel * self.game.dt

        self.rect.x = self.pos.x    
        self.collide_with_walls('x')
        self.rect.y = self.pos.y
        self.collide_with_walls('y')

        if not self.alive_status:
            self.image = self.image_dead

class Obstacle(pg.sprite.Sprite):
    def __init__(self, game, x, y, width, height):
        self.groups = game.walls
        pg.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        # pg.Rect is used so it can cause collisions
        self.rect = pg.Rect(x, y, width, height)
        self.x = x
        self.y = y
        self.rect.x = x
        self.rect.y = y
