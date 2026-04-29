#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
激光障碍类
"""
import pygame
from settings import (
    LASER_H_IMG, LASER_V_IMG, TILE_SIZE,
    LASER_EMITTER_IMG, LASER_RECEIVER_IMG, SCREEN_WIDTH, SCREEN_HEIGHT, RED
)

class Laser(pygame.sprite.Sprite):
    def __init__(self, start_x, start_y, direction="horizontal", length=1, active=True):
        super().__init__()
        
        self.direction = direction
        self.length = length
        self.active = active
        
        self.emitter_image = pygame.image.load(LASER_EMITTER_IMG).convert_alpha()
        self.receiver_image = pygame.image.load(LASER_RECEIVER_IMG).convert_alpha()
        
        if direction == "horizontal":
            self.laser_segment = pygame.image.load(LASER_H_IMG).convert_alpha()
            self.rect = pygame.Rect(start_x, start_y, length * TILE_SIZE, 6)
        else:
            self.laser_segment = pygame.image.load(LASER_V_IMG).convert_alpha()
            self.rect = pygame.Rect(start_x, start_y, 6, length * TILE_SIZE)
        
        self.start_x = start_x
        self.start_y = start_y
        self.anim_frame = 0
    
    def set_active(self, active):
        self.active = active
    
    def toggle(self):
        self.active = not self.active
    
    def update(self):
        self.anim_frame += 0.2
    
    def check_collision(self, player, boxes):
        if not self.active:
            return None
        
        laser_rect = self.rect.copy()
        
        if player.rect.colliderect(laser_rect):
            return "player"
        
        for box in boxes:
            if box.rect.colliderect(laser_rect):
                return "box"
        
        return None
    
    def draw(self, screen):
        if not self.active:
            return
        
        if self.direction == "horizontal":
            emitter_rect = pygame.Rect(
                self.start_x - TILE_SIZE,
                self.start_y - 17,
                TILE_SIZE,
                TILE_SIZE
            )
            screen.blit(self.emitter_image, emitter_rect)
            
            receiver_rect = pygame.Rect(
                self.start_x + self.length * TILE_SIZE,
                self.start_y - 17,
                TILE_SIZE,
                TILE_SIZE
            )
            screen.blit(self.receiver_image, receiver_rect)
            
            for i in range(self.length):
                segment_rect = pygame.Rect(
                    self.start_x + i * TILE_SIZE,
                    self.start_y,
                    TILE_SIZE,
                    6
                )
                screen.blit(self.laser_segment, segment_rect)
        else:
            emitter_rect = pygame.Rect(
                self.start_x - 17,
                self.start_y - TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )
            screen.blit(self.emitter_image, emitter_rect)
            
            receiver_rect = pygame.Rect(
                self.start_x - 17,
                self.start_y + self.length * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )
            screen.blit(self.receiver_image, receiver_rect)
            
            for i in range(self.length):
                segment_rect = pygame.Rect(
                    self.start_x,
                    self.start_y + i * TILE_SIZE,
                    6,
                    TILE_SIZE
                )
                screen.blit(self.laser_segment, segment_rect)

class LaserSystem:
    def __init__(self):
        self.lasers = []
    
    def add_laser(self, start_x, start_y, direction="horizontal", length=1, active=True):
        laser = Laser(start_x, start_y, direction, length, active)
        self.lasers.append(laser)
        return laser
    
    def update(self):
        for laser in self.lasers:
            laser.update()
    
    def check_collision(self, player, boxes):
        for laser in self.lasers:
            result = laser.check_collision(player, boxes)
            if result == "player":
                return "player"
            elif result == "box":
                pass
        return None
    
    def draw(self, screen):
        for laser in self.lasers:
            laser.draw(screen)
    
    def clear(self):
        self.lasers = []
    
    def set_all_active(self, active):
        for laser in self.lasers:
            laser.set_active(active)
