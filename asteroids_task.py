import pygame
from constants import *
from asteroids import *
from math import cos, sin, pi
import random

class AsteroidsTask(object):
    def __init__(self, screen : pygame.Surface, font : pygame.font):
        self.name = ASTEROIDS
        self.screen = screen
        self.width = self.screen.get_size()[0] // 3
        self.font = font
        self.complete = False
        self.done = False
        self.curr_asteroids = []
        self.num_destroyed = 0
        self.started = False

        self.asteroid_img = pygame.image.load('Assets/Images/Tasks/Clear Asteroids/asteroid3.png')
        self.asteroid_img = pygame.transform.scale(self.asteroid_img, (70, 70))

    def init_asteroid(self):
        start_y = random.randint(90, 550)
        vel_x = random.randint(-300, -100)
        if start_y <= 320: 
            vel_y = -vel_x
        else:
            vel_y = vel_x
        ang = random.randint(3, 6)
        vel = (vel_x*cos(pi/ang), vel_y*sin(pi/ang))

        new_asteroid = {"pos" : (915, start_y), "vel" : vel}
        self.curr_asteroids.append(new_asteroid)

    def render(self, dt):
        # render task outline boxes
        pygame.draw.rect(self.screen, LIGHT_GREEN, (330, 50, 620, 540))

        # if .75 seconds has passed since last ateroid, render a new asteroid
        if pygame.time.get_ticks() >= self.new_asteroid_time:
            self.new_asteroid_time += 750
            self.init_asteroid()

        # iterate through all the current asteroids
        for asteroid in self.curr_asteroids:
            # call student position update function
            asteroid["pos"] = update_position(asteroid["pos"], asteroid["vel"], dt)
            # remove the asteroid if it is off screen
            if self.check_off_screen(asteroid["pos"]):
                self.curr_asteroids.remove(asteroid)
            else:
                self.screen.blit(self.asteroid_img, asteroid["pos"])

        # render number of destroyed asteroids
        lbl_surf = self.font.render(f"{self.num_destroyed}", True, BLACK)
        lbl_rect = lbl_surf.get_rect(center=(350, 70))
        self.screen.blit(lbl_surf, lbl_rect)

        # render close button
        mouse_pos = pygame.mouse.get_pos()
        lbl_surf = self.font.render("X", True, BLACK)
        self.close_rect = lbl_surf.get_rect(center=(950, 50))
        color = DARK_GRAY if self.close_rect.collidepoint(mouse_pos) else GRAY
        pygame.draw.circle(self.screen, BLACK, (950, 50), 21)
        pygame.draw.circle(self.screen, color, (950, 50), 20) 
        self.screen.blit(lbl_surf, self.close_rect)
        
    def check_off_screen(self, pos):
        # left bound
        if pos[0]-10 <= 330:
            return True
        # top bound
        elif pos[1]-10 <= 50:
            return True
        # bottom bound
        elif pos[1]+65 >= 590:
            return True
        
        return False

    def check_hit(self, event):
        # iterate through each asteroid currently on screen
        for asteroid in self.curr_asteroids:
            # call student check collision function
            if check_collision(event.pos, asteroid["pos"], 70):
                # remove destroyed asteroid if clicked
                self.curr_asteroids.remove(asteroid)
                self.num_destroyed += 1

                # if 10 were destroyed, start close sequence
                if self.num_destroyed >= 10:
                    self.complete = True
                    self.close_time = pygame.time.get_ticks() + 500

    def check_close(self, event):
        return self.close_rect.collidepoint(event.pos)

