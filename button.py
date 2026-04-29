#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
按钮机关类
"""
import pygame
from settings import (
    BUTTON_IMG, BUTTON_PRESSED_IMG, TILE_SIZE
)

class Button(pygame.sprite.Sprite):
    def __init__(self, x, y, linked_object=None):
        super().__init__()
        
        self.normal_image = pygame.image.load(BUTTON_IMG).convert_alpha()
        self.pressed_image = pygame.image.load(BUTTON_PRESSED_IMG).convert_alpha()
        
        self.image = self.normal_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.pressed = False
        self.linked_object = linked_object
        self.was_pressed = False
    
    def check_pressed(self, player, boxes):
        player_on_button = False
        box_on_button = False
        
        button_hit_rect = pygame.Rect(
            self.rect.x + 5,
            self.rect.y,
            self.rect.width - 10,
            self.rect.height
        )
        
        player_bottom_rect = pygame.Rect(
            player.rect.x + 5,
            player.rect.bottom - 5,
            player.rect.width - 10,
            10
        )
        
        if player_bottom_rect.colliderect(button_hit_rect):
            player_on_button = True
        
        for box in boxes:
            box_bottom_rect = pygame.Rect(
                box.rect.x + 5,
                box.rect.bottom - 5,
                box.rect.width - 10,
                10
            )
            if box_bottom_rect.colliderect(button_hit_rect):
                box_on_button = True
                break
        
        was_pressed = self.pressed
        self.pressed = player_on_button or box_on_button
        
        if self.pressed != was_pressed:
            if self.linked_object:
                self.trigger_linked_object()
        
        return self.pressed
    
    def trigger_linked_object(self):
        if hasattr(self.linked_object, 'set_active'):
            self.linked_object.set_active(not self.pressed)
        elif hasattr(self.linked_object, 'toggle'):
            self.linked_object.toggle()
    
    def update(self, player, boxes):
        self.was_pressed = self.pressed
        self.check_pressed(player, boxes)
        
        if self.pressed:
            self.image = self.pressed_image
        else:
            self.image = self.normal_image
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
    
    def is_pressed(self):
        return self.pressed
