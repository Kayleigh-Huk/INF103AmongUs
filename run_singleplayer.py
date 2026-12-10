import pygame
import socket
import json
import subprocess
import sys
from os import path
from pygame.locals import *
from pygame.math import Vector2 as vec

from constants import *
from tilemap import TiledMap, Camera
from player import Player, Obstacle
from oxygen_task import OxygenTask
from unlock_manifolds_task import UnlockManifoldsTask
from start_reactor_task import StartReactorTask
from download_task import DownloadTask
from asteroids_task import AsteroidsTask

class GameController(object):
    def __init__(self):
        # init pygame 
        pygame.init()
        self.screen = pygame.display.set_mode(SCREENSIZE, 0, 32)
        self.clock = pygame.time.Clock()

        # init all sprites and layers
        self.all_sprites = pygame.sprite.LayeredUpdates()
        self.walls = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.player_sprites = pygame.sprite.Group()

        # display and map attributes
        self.font = pygame.font.SysFont("arial", 40)
        self.map = TiledMap('map.tmx')
        self.map_img = self.map.make_map()
        self.game_folder = path.dirname(__file__)
        self.map_folder = path.join(self.game_folder, 'Assets/Maps')
        self.camera = Camera(self.map.width, self.map.height)
        self.init_obstacles()

        # game attributes 
        self.player_pos = [(3288, 873), (3046, 791), (3046, 651), (3563, 653), (3563, 762), (2968, 530), (3566, 553)]
        self.dt = None
        self.emergency = False
        self.invisible_play_count = 0

        # player attributes
        self.player_id = 0
        self.current_task = None
        self.is_doing_task = False
        self.player = Player(self, self.player_pos[self.player_id], self.player_id, True, COLOR_CHOICES[self.player_id])
        self.completed_tasks = 0
        
        # task objects
        self.oxygen_task = OxygenTask(self, self.screen, self.font)
        self.unlock_manifolds_task = UnlockManifoldsTask(self.screen, self.font)
        self.start_reactor_task = StartReactorTask(self.screen, self.font)
        self.download_task = DownloadTask(self.screen, self.font)
        self.asteroids_task = AsteroidsTask(self.screen, self.font)

        # task attributes
        self.current_task_locs = TASK_LOCATIONS
        self.current_task_locs[DOWNLOAD] = DOWNLOAD_LOCS[self.download_task.download_loc]
        self.current_task_locs[UPLOAD] = DOWNLOAD_LOCS[self.download_task.upload_loc] 

    def init_obstacles(self):
        # make outer rectangle that will display on screen
        self.map_rect = self.map_img.get_rect()
        for tile_object in self.map.tmxdata.objects:
            if tile_object.name == 'walls':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'tables':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'props':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'generator':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'medbay_comp':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'engines':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'reactor':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'security_room_comp':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'admin_btn1':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)
            if tile_object.name == 'admin_btn2':
                Obstacle(self, tile_object.x, tile_object.y, tile_object.width, tile_object.height)

    def blit_text_box(self, x, y, width, height, text, rect=None, font=None, text_color=BLACK, fill=GRAY, border=WHITE, hover=None):
        # create rectangle if not provided
        if rect == None:
            rect_display = pygame.Rect(x, y, width, height)  
        else:
            rect_display = rect
        
        # determine color
        if hover != None:
            mouse_pos = pygame.mouse.get_pos()
            fill = hover if rect_display.collidepoint(mouse_pos) else fill

        # color rectangle
        pygame.draw.rect(self.screen, fill, rect_display, 0, 5) 
        pygame.draw.rect(self.screen, border, rect_display, 2, 5) 

        # add font
        font = self.font if font == None else font
        lbl_surf = font.render(text, True, text_color)
        lbl_rect = lbl_surf.get_rect(center=rect_display.center)

        # render text box to screen
        self.screen.blit(lbl_surf, lbl_rect)

        # return button rect if needed
        return rect_display

    def display_use_button(self):
        # reset use button every time
        self.use_button = None
        # iterate through each task
        for task, loc in self.current_task_locs.items():
            # if close enough to task, display use button
            if vec(loc).distance_to(self.player.pos) <= 100:
                self.near_task = task
                self.use_button = self.blit_text_box(1100, 500, 100, 100, "Use", fill=GRAY, hover=DARK_GRAY)

    def update(self):
        # check for key press or click events
        self.checkEvents()

        # update camera and displays
        self.all_sprites.update()
        self.camera.update(self.player)
        pygame.sprite.spritecollide(self.player, self.items, False)

        # render screen
        self.render()

    def checkEvents(self):
        # iterate through all events from pygame
        for event in pygame.event.get():
            # stop game if user quits
            if event.type == QUIT:
                exit()
            # check if click
            elif event.type == pygame.MOUSEBUTTONDOWN: 
                # button 1 is left click
                if event.button == 1:  
                    # if player is currently not doing a task, check if pressed use button
                    if self.current_task == None:
                        if self.use_button != None and self.use_button.collidepoint(event.pos):
                            # if use button pressed, set current task
                            self.current_task = self.near_task
                    # otherwise, call object methods based on current task
                    elif self.current_task == OXYGEN:              
                        if self.oxygen_task.check_close(event):
                            self.current_task = None
                        else:
                            self.oxygen_task.check_digit(event)
                    elif self.current_task == UNLOCK_MANIFOLDS:
                        if self.unlock_manifolds_task.check_close(event):
                            self.current_task = None
                        else:
                            self.unlock_manifolds_task.check_digit(event)
                    elif self.current_task == START_REACTOR:
                        if self.start_reactor_task.check_close(event):
                            self.current_task = None
                        else:
                            self.start_reactor_task.check_digit(event)
                    elif self.current_task == DOWNLOAD or self.current_task == UPLOAD:
                        if self.download_task.check_close(event):
                            self.current_task = None
                        else: 
                            self.download_task.check_start(event, True if self.current_task == DOWNLOAD else False)
                    elif self.current_task == ASTEROIDS:
                        if self.asteroids_task.check_close(event):
                            self.current_task = None
                        else:
                            self.asteroids_task.check_hit(event)
        
    def render(self):
        # render the map with the current camera rectangle
        self.screen.blit(self.map_img, self.camera.apply_rect(self.map_rect))

        # render all sprites
        for sprite in self.all_sprites:
            self.screen.blit(sprite.image, self.camera.apply(sprite))

        # render use button if no current task 
        if self.current_task == None:
            self.display_use_button()
        # otherwise, render appropriate task
        elif self.current_task == OXYGEN:
            self.oxygen_task.render()
            if self.oxygen_task.complete and pygame.time.get_ticks() >= self.oxygen_task.close_time:
                self.current_task = None
                self.current_task_locs.pop(OXYGEN, None)
                self.completed_tasks += 1
        elif self.current_task == UNLOCK_MANIFOLDS:
            self.unlock_manifolds_task.render()
            if self.unlock_manifolds_task.complete and pygame.time.get_ticks() >= self.unlock_manifolds_task.close_time:
                self.current_task = None
                self.current_task_locs.pop(UNLOCK_MANIFOLDS, None)
                self.completed_tasks += 1
        elif self.current_task == START_REACTOR:
            self.start_reactor_task.render()
            if self.start_reactor_task.complete and pygame.time.get_ticks() >= self.start_reactor_task.close_time:
                self.current_task = None
                self.current_task_locs.pop(START_REACTOR, None)
                self.completed_tasks += 1
        elif self.current_task == DOWNLOAD:
            self.download_task.render_download_or_upload(True)
            if self.download_task.download_complete and pygame.time.get_ticks() >= self.download_task.download_close_time:
                self.current_task = None
                self.current_task_locs.pop(DOWNLOAD, None)
                self.completed_tasks += 1 
        elif self.current_task == UPLOAD:
            self.download_task.render_download_or_upload(False)
            if self.download_task.upload_complete and pygame.time.get_ticks() >= self.download_task.upload_close_time:
                self.current_task = None
                self.current_task_locs.pop(UPLOAD, None)
                self.completed_tasks += 1   
        elif self.current_task == ASTEROIDS:
            if not self.asteroids_task.started:
                self.asteroids_task.new_asteroid_time = pygame.time.get_ticks() + 100
                self.asteroids_task.started = True
            self.asteroids_task.render(self.dt)
            if self.asteroids_task.complete and pygame.time.get_ticks() >= self.asteroids_task.close_time:
                self.current_task = None
                self.current_task_locs.pop(ASTEROIDS, None)
                self.completed_tasks += 1   

        # render tasks display
        small_font = pygame.font.SysFont("comic sans", 20)
        self.blit_text_box(20, 20, 300, 50, f"Tasks Completed: {self.completed_tasks}", font=small_font)
        self.blit_text_box(20, 70, 300, 50, f"Download from {self.download_task.download_loc}", font=small_font)
        self.blit_text_box(20, 120, 300, 50, f"Upload to {self.download_task.upload_loc}", font=small_font)

        pygame.display.update()

if __name__ == "__main__":
    game = GameController()
    while True:
        game.dt = game.clock.tick(FPS) / 1000
        game.update()