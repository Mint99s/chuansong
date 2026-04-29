#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
墙壁类
"""
import pygame
from settings import (
    WALL_IMG, FLOOR_IMG, TILE_SIZE
)

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, is_floor=False):
        super().__init__()
        
        if is_floor:
            self.image = pygame.image.load(FLOOR_IMG).convert_alpha()
        else:
            self.image = pygame.image.load(WALL_IMG).convert_alpha()
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.is_floor = is_floor
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
