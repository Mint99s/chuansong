#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
出口门类
"""
import pygame
from settings import (
    EXIT_IMG, TILE_SIZE
)

class ExitDoor(pygame.sprite.Sprite):
    def __init__(self, x, y, required_buttons=None):
        super().__init__()
        
        self.original_image = pygame.image.load(EXIT_IMG).convert_alpha()
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.required_buttons = required_buttons if required_buttons else []
        self.unlocked = len(self.required_buttons) == 0
        
        self.anim_frame = 0
    
    def check_buttons(self, buttons):
        if not self.required_buttons:
            self.unlocked = True
            return True
        
        all_pressed = True
        for button in buttons:
            if button in self.required_buttons and not button.is_pressed():
                all_pressed = False
                break
        
        self.unlocked = all_pressed
        return self.unlocked
    
    def check_player_enter(self, player):
        if not self.unlocked:
            return False
        
        if player.rect.colliderect(self.rect):
            return True
        return False
    
    def update(self, buttons, player):
        self.check_buttons(buttons)
        self.anim_frame += 0.1
        
        if self.unlocked:
            pass
        else:
            pass
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
    
    def is_unlocked(self):
        return self.unlocked
