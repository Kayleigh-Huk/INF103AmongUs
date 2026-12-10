import pygame
from constants import *
from start_reactor import *
from math import cos, sin, pi

class StartReactorTask(object):
    def __init__(self, screen : pygame.Surface, font : pygame.font):
        self.name = START_REACTOR
        self.screen = screen
        self.font = font
        self.buttons = self.init_buttons()
        self.order_display = self.init_order_display()
        self.entered_order = []
        self.complete = False
        self.reset = False
        self.num_buttons = 1
        self.num_buttons_shown = None
        self.user_enter = False
        self.corr_order = None
    
    def init_buttons(self):
        # init keypad buttons
        buttons = []
        button_labels = [
                    [0, 1, 2],
                    [3, 4, 5],
                    [6, 7, 8]
                ]

        # button locations
        start_x, start_y = 680, 200
        btn_w, btn_h = 112, 90
        gap = 5

        # iterate through all buttons and create pygame rects for them
        for row_idx, row in enumerate(button_labels):
            for col_idx, label in enumerate(row):
                x = start_x + col_idx * (btn_w + gap)
                y = start_y + row_idx * (btn_h + gap)
                buttons.append({"label": label, "rect": pygame.Rect(x, y, btn_w, btn_h), "pressed" : False})

        return buttons

    def init_order_display(self):
        # init order display buttons
        buttons = []
        button_labels = [
                    [0, 1, 2],
                    [3, 4, 5],
                    [6, 7, 8]
                ]

        # button locations
        start_x, start_y = 244, 200
        btn_w, btn_h = 112, 90
        gap = 5

        # iterate through all buttons and create pygame rects for them
        for row_idx, row in enumerate(button_labels):
            for col_idx, label in enumerate(row):
                x = start_x + col_idx * (btn_w + gap)
                y = start_y + row_idx * (btn_h + gap)
                buttons.append({"label": label, "rect": pygame.Rect(x, y, btn_w, btn_h), "start" : None, "stop" : None, "shown" : False})

        return buttons

    def begin_order_display(self):
        # call student choose order function
        self.corr_order = choose_order(self.corr_order)
        # each is displayed for 0.75 seconds
        jump = 750
        start_time = pygame.time.get_ticks() + 500
        # set all start and end times for display animations
        for i in self.corr_order:
            self.order_display[i]["start"] = start_time
            self.order_display[i]["stop"] = start_time + jump
            start_time += jump
        self.num_buttons_shown = 0
            
    def render_order_display(self):
        # iterate through each order display button
        for btn in self.order_display:
            curr_time = pygame.time.get_ticks()
            # color the rectangle based on current time for display
            if self.reset:
                color = RED
            elif btn["start"] != None and curr_time >= btn["start"] and curr_time <= btn["stop"]:
                color = BLUE
                if not btn["shown"]:
                    btn["shown"] = True
                    self.num_buttons_shown += 1
            else:
                color = DARK_GRAY
                            
            pygame.draw.rect(self.screen, color, btn["rect"], 0, 5) 
            pygame.draw.rect(self.screen, WHITE, btn["rect"], 2, 5) 

        # if animation over, put into user entry mode
        if not self.reset and pygame.time.get_ticks() >= self.order_display[self.corr_order[-1]]["stop"]:
            self.reset_order_display()
            self.user_enter = True
        
    def render(self):
        # render keypad buttons
        for btn in self.buttons:
            mouse_pos = pygame.mouse.get_pos()
            if self.reset:
                color = RED
                if pygame.time.get_ticks() >= self.reset_time:
                    self.reset = False
            else:
                color = BLUE if btn["rect"].collidepoint(mouse_pos) else DARK_GRAY
            
            pygame.draw.rect(self.screen, color, btn["rect"], 0, 5) 
            pygame.draw.rect(self.screen, WHITE, btn["rect"], 2, 5) 

        # render show buttons animations
        if self.num_buttons_shown == None and not self.reset:
            self.begin_order_display()
        self.render_order_display()

        # render close button
        lbl_surf = self.font.render("X", True, BLACK)
        self.close_rect = lbl_surf.get_rect(center=(1106, 200))
        color = DARK_GRAY if self.close_rect.collidepoint(mouse_pos) else GRAY
        pygame.draw.circle(self.screen, BLACK, (1106, 200), 21)
        pygame.draw.circle(self.screen, color, (1106, 200), 20) 
        self.screen.blit(lbl_surf, self.close_rect)

    def reset_task(self):
        self.entered_order = []
        self.corr_order = []
        self.num_buttons = 1
        self.num_buttons_shown = None
        self.reset = True
        self.user_enter = False
        self.reset_time = pygame.time.get_ticks() + 1000
        self.reset_order_display()

    def reset_order_display(self):
            for btn in self.order_display:
                btn["start"] = None
                btn["end"] = None

    def check_digit(self, event):
        # if in user entry mode
        if self.user_enter:
            # check if each button was pressed
            for btn in self.buttons:
                if btn["rect"].collidepoint(event.pos):
                    self.entered_order.append(btn["label"])
                    num_entered = len(self.entered_order)
                    # call student function check if correct button 
                    if check_order(self.corr_order[:num_entered], self.entered_order):
                        btn["pressed"] = True
                        if len(self.entered_order) == 5:
                            self.complete = True
                            self.close_time = pygame.time.get_ticks() + 500
                        elif len(self.entered_order) == self.num_buttons:
                            self.user_enter = False
                            self.num_buttons_shown = None
                            self.num_buttons += 1
                            self.entered_order = []
                    else:
                        self.reset_task()
                    return True
        return False

    def check_close(self, event):
        return self.close_rect.collidepoint(event.pos)

