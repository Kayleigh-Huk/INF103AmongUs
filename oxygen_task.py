import pygame
from constants import *
from oxygen import *
from math import cos, sin, pi

class OxygenTask(object):
    def __init__(self, game : object, screen : pygame.Surface, font : pygame.font):
        self.name = OXYGEN
        self.game = game
        self.screen = screen
        self.width = self.screen.get_size()[0] // 3
        self.font = font
        self.buttons = self.init_buttons()
        self.entered_password = ""
        self.complete = False
        self.done = False

        # call student function to pick the correct password
        self.correct_password = choose_password()
    
    def init_buttons(self):
        # init keypad buttons
        buttons = []
        button_labels = [
                    ['1', '2', '3'],
                    ['4', '5', '6'],
                    ['7', '8', '9'],
                    ['C', '0', 'Done']
                ]

        # button locations
        start_x, start_y = self.width + 40, 200
        btn_w, btn_h = 112, 90
        gap = 5

        # iterate through all buttons and create pygame rects for them
        for row_idx, row in enumerate(button_labels):
            for col_idx, label in enumerate(row):
                x = start_x + col_idx * (btn_w + gap)
                y = start_y + row_idx * (btn_h + gap)
                buttons.append({"label": label, "rect": pygame.Rect(x, y, btn_w, btn_h)})

        return buttons

    def render(self):
        # render task outline boxes
        pygame.draw.rect(self.screen, GRAY, (self.width, 50, self.width, 540))
        pygame.draw.rect(self.screen, BLACK, (self.width + 40, 75, self.width - 80, 100))
    
        # render each keypad button
        for btn in self.buttons:
            self.game.blit_text_box(0, 0, 0, 0, btn["label"], rect=btn["rect"], hover=DARK_GRAY)

        # render close button circle
        mouse_pos = pygame.mouse.get_pos()
        lbl_surf = self.font.render("X", True, BLACK)
        self.close_rect = lbl_surf.get_rect(center=(852, 50))
        color = DARK_GRAY if self.close_rect.collidepoint(mouse_pos) else GRAY
        pygame.draw.circle(self.screen, BLACK, (852, 50), 21)
        pygame.draw.circle(self.screen, color, (852, 50), 20)
        self.screen.blit(lbl_surf, self.close_rect)

        # render entered code or result
        if self.done:
            display_text = "Access Granted" if self.complete else "Access Denied"
        else:
            display_text = self.entered_password
        text_surf = self.font.render(display_text, True, WHITE)
        self.screen.blit(text_surf, (self.width + 55, 115))
            
        # render angled sticky note 
        pygame.draw.polygon(self.screen, YELLOW, (self.rotated_rect(-100, 100), self.rotated_rect(100, 100), self.rotated_rect(100, -100), self.rotated_rect(-100, -100)))
        small_font = pygame.font.SysFont("comic sans", 30)
        msg = small_font.render(f"Today's code:", True, BLACK)
        code = small_font.render(f"{self.correct_password}", True, BLACK)
        # rotate the surfaces 
        angle = 19
        msg_surface = pygame.transform.rotate(msg, angle)
        code_surface = pygame.transform.rotate(code, angle)
        msg_center = (920, 200) 
        msg_rect = msg_surface.get_rect(center=msg_center)
        code_center = (930, 240) 
        code_rect = code_surface.get_rect(center=code_center)
        self.screen.blit(msg_surface, msg_rect)
        self.screen.blit(code_surface, code_rect)

    def check_digit(self, event):
        # iterate through each button
        for btn in self.buttons:
            # check if the button was pressed
            if btn["rect"].collidepoint(event.pos):
                # get the button type (clear, done, or number)
                label = btn["label"]

                # if clear button, reset
                if label == 'C':
                    self.done = False
                    self.entered_password = ""
                # if done button, check the password
                elif label == 'Done':
                    self.done = True
                    # call student function to check if password is correct
                    if check_password(self.correct_password, self.entered_password):
                        self.complete = True
                        self.close_time = pygame.time.get_ticks() + 500
                    # if incorrect, reset 
                    else:
                        self.entered_password = ""
                # if number, add the button as long as character limit not reached
                else:
                    self.done = False
                    if len(self.entered_password) < 8: 
                        self.entered_password += label
                # button was pressed, so return true
                return True
            
        # no buttons pressed, return false
        return False

    def check_close(self, event):
        return self.close_rect.collidepoint(event.pos)

    def rotated_rect(self, x, y):
        """
        Helper for rotating the sticky note
        """
        new_x = (x)*cos(pi/2.5) - (y)*sin(pi/2.5) + 932
        new_y = (x)*sin(pi/2.5) + (y)*cos(pi/2.5) + 240

        return new_x, new_y

