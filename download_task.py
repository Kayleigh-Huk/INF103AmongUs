import pygame
from constants import *
from download import *
from math import cos, sin, pi

class DownloadTask(object):
    def __init__(self, screen : pygame.Surface, font : pygame.font):
        self.name = DOWNLOAD
        self.screen = screen
        self.width = self.screen.get_size()[0] // 3
        self.font = font
        self.download_complete = False
        self.upload_complete = False
        self.download_close_time = None
        self.upload_close_time = None
        self.download_running = False
        self.upload_running = False
        self.curr_x = 0
        self.update_time = None

        # call student functions to select locations
        self.download_loc = choose_download_location()
        self.upload_loc = choose_upload_location(self.download_loc)

    def render_download_or_upload(self, download=True):
        # render task boxes
        pygame.draw.rect(self.screen, GRAY, (330, 50, 620, 540))
        pygame.draw.rect(self.screen, YELLOW, (380, 200, 150, 150))
        pygame.draw.rect(self.screen, BLACK, (590, 250, 50, 50))
        pygame.draw.polygon(self.screen, BLACK, ((640, 325), (640, 325), (690, 275), (640, 225)))
        pygame.draw.rect(self.screen, YELLOW, (750, 200, 150, 150))

        if download:
            # render start download
            mouse_pos = pygame.mouse.get_pos()
            self.start_button = pygame.Rect(465, 450, 350, 100)
            # render downloading animation
            if not self.download_running:
                color = DARK_GRAY if self.start_button.collidepoint(mouse_pos) else WHITE
                pygame.draw.rect(self.screen, color, self.start_button, 0, 5) 
                lbl_surf = self.font.render("Start Download", True, BLACK)
                lbl_rect = lbl_surf.get_rect(center=self.start_button.center)
                self.screen.blit(lbl_surf, lbl_rect)
            elif not self.download_complete:
                color = WHITE
                pygame.draw.rect(self.screen, color, self.start_button, 0, 5) 
                self.render_completion_bar(True)
        else:
            if self.download_complete:
                # render start upload
                mouse_pos = pygame.mouse.get_pos()
                self.start_button = pygame.Rect(465, 450, 350, 100)
                # render uploading animation
                if not self.upload_running:
                    color = DARK_GRAY if self.start_button.collidepoint(mouse_pos) else WHITE
                    pygame.draw.rect(self.screen, color, self.start_button, 0, 5)
                    lbl_surf = self.font.render("Start Upload", True, BLACK)
                    lbl_rect = lbl_surf.get_rect(center=self.start_button.center)
                    self.screen.blit(lbl_surf, lbl_rect)
                elif not self.upload_complete:
                    color = WHITE
                    pygame.draw.rect(self.screen, color, self.start_button, 0, 5) 
                    self.render_completion_bar(False)
            else:
                # render that download must be finished first
                pygame.draw.rect(self.screen, GRAY, (330, 50, 620, 540))
                lbl_surf = self.font.render(f"Must complete download first.", True, BLACK)
                lbl_rect = lbl_surf.get_rect(center=(640, 320))
                self.screen.blit(lbl_surf, lbl_rect)

        # render close button
        lbl_surf = self.font.render("X", True, BLACK)
        self.close_rect = lbl_surf.get_rect(center=(950, 50))
        color = DARK_GRAY if self.close_rect.collidepoint(mouse_pos) else GRAY
        pygame.draw.circle(self.screen, BLACK, (950, 50), 21)
        pygame.draw.circle(self.screen, color, (950, 50), 20) 
        self.screen.blit(lbl_surf, self.close_rect)

    def render_completion_bar(self, download):
        pygame.draw.rect(self.screen, GREEN, (465, 450, self.curr_x, 100))
        if pygame.time.get_ticks() >= self.update_time:
            self.curr_x += 35
            self.update_time += 500
        if self.curr_x == 350 and download:
            self.download_complete = True
            self.download_close_time = pygame.time.get_ticks() + 500
            self.curr_x = 0
        elif self.curr_x == 350 and not download:
            self.upload_complete = True
            self.upload_close_time = pygame.time.get_ticks() + 500

    def check_start(self, event, download):
        if self.start_button.collidepoint(event.pos):
            if download:
                self.update_time = pygame.time.get_ticks() + 50
                self.download_running = True
            else:
                self.update_time = pygame.time.get_ticks() + 50
                self.upload_running = True

    def check_close(self, event):
        return self.close_rect.collidepoint(event.pos)

