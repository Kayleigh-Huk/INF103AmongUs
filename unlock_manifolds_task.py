import pygame
from constants import *
from unlock_manifolds import *
from math import cos, sin, pi

class UnlockManifoldsTask(object):
    def __init__(self, screen : pygame.Surface, font : pygame.font):
        self.name = UNLOCK_MANIFOLDS
        self.screen = screen
        self.font = font
        self.buttons = self.init_buttons()
        self.entered_order = []
        self.complete = False
        self.reset = False
    
    def init_buttons(self):
        # init keypad buttons
        buttons = []
        # call student function to choose order of buttons
        button_order = choose_order()
        button_labels = [
                    button_order[:5],
                    button_order[5:] 
                ]

        # button locations
        start_x, start_y = 330, 200
        btn_w, btn_h = 120, 120
        gap = 5

        # iterate through all buttons and create pygame rects for them
        for row_idx, row in enumerate(button_labels):
            for col_idx, label in enumerate(row):
                x = start_x + col_idx * (btn_w + gap)
                y = start_y + row_idx * (btn_h + gap)
                buttons.append({"label": label, "rect": pygame.Rect(x, y, btn_w, btn_h), "pressed" : False})

        return buttons

    def render(self):
        # render keypad buttons
        for btn in self.buttons:
            mouse_pos = pygame.mouse.get_pos()
            if self.reset:
                color = RED
                if pygame.time.get_ticks() >= self.reset_time:
                    self.reset = False
            else:
                color = GREEN if btn["pressed"] else BLUE if btn["rect"].collidepoint(mouse_pos) else LIGHT_BLUE
            
            pygame.draw.rect(self.screen, color, btn["rect"], 0, 5) 
            pygame.draw.rect(self.screen, WHITE, btn["rect"], 2, 5)
            
            # Render text on button
            lbl_surf = self.font.render(btn["label"], True, BLACK)
            lbl_rect = lbl_surf.get_rect(center=btn["rect"].center)
            self.screen.blit(lbl_surf, lbl_rect)

        # render close button
        lbl_surf = self.font.render("X", True, BLACK)
        self.close_rect = lbl_surf.get_rect(center=(950, 200))
        color = DARK_GRAY if self.close_rect.collidepoint(mouse_pos) else GRAY
        pygame.draw.circle(self.screen, BLACK, (950, 200), 21)
        pygame.draw.circle(self.screen, color, (950, 200), 20) 
        self.screen.blit(lbl_surf, self.close_rect)

    def reset_task(self):
        for btn in self.buttons:
            btn["pressed"] = False
        self.entered_order = []
        self.reset = True
        self.reset_time = pygame.time.get_ticks() + 500

    def check_digit(self, event):
        # check if any buttons were pressed
        for btn in self.buttons:
            if btn["rect"].collidepoint(event.pos):
                self.entered_order.append(btn["label"])
                # call student function to check if order is correct
                if check_order(self.entered_order):
                    btn["pressed"] = True
                    if len(self.entered_order) == 10:
                        self.complete = True
                        self.close_time = pygame.time.get_ticks() + 500
                else:
                    self.reset_task()
                return True
        return False

    def check_close(self, event):
        return self.close_rect.collidepoint(event.pos)