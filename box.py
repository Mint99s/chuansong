#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
箱子类
"""
import pygame
from settings import (
    BOX_IMG, GRAVITY, TILE_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT, BOX_GRAVITY
)

class Box(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.image = pygame.image.load(BOX_IMG).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.vx = 0
        self.vy = 0
        
        self.on_ground = False
        self.teleport_cooldown = 0
    
    def apply_gravity(self):
        self.vy += BOX_GRAVITY
        if self.vy > 10:
            self.vy = 10
    
    def check_collision(self, walls, boxes=None):
        all_obstacles = walls
        if boxes:
            all_obstacles = walls + [b for b in boxes if b != self]
        
        self.rect.x += self.vx
        for wall in all_obstacles:
            if self.rect.colliderect(wall.rect):
                if self.vx > 0:
                    self.rect.right = wall.rect.left
                elif self.vx < 0:
                    self.rect.left = wall.rect.right
                self.vx = 0
        
        self.apply_gravity()
        self.rect.y += self.vy
        
        self.on_ground = False
        for wall in all_obstacles:
            if self.rect.colliderect(wall.rect):
                if self.vy > 0:
                    self.rect.bottom = wall.rect.top
                    self.on_ground = True
                elif self.vy < 0:
                    self.rect.top = wall.rect.bottom
                self.vy = 0
        
        if self.vx != 0:
            self.vx *= 0.9
            if abs(self.vx) < 0.1:
                self.vx = 0
    
    def check_portal_collision(self, portals):
        if self.teleport_cooldown > 0:
            self.teleport_cooldown -= 1
            return
        
        for portal in portals:
            if not portal.active:
                continue
            
            if self.rect.colliderect(portal.rect):
                other_portal = portals.get_other_portal(portal)
                if other_portal and other_portal.active:
                    self.teleport(other_portal)
                    break
    
    def teleport(self, target_portal):
        offset_x = 10 if self.vx >= 0 else -10
        
        self.rect.centerx = target_portal.rect.centerx + offset_x
        self.rect.centery = target_portal.rect.centery
        
        if target_portal.orientation == "right":
            self.vx = abs(self.vx) if self.vx != 0 else 3
        elif target_portal.orientation == "left":
            self.vx = -abs(self.vx) if self.vx != 0 else -3
        elif target_portal.orientation == "down":
            self.vy = abs(self.vy) if self.vy != 0 else 5
        elif target_portal.orientation == "up":
            self.vy = -abs(self.vy) if self.vy != 0 else -5
        
        self.teleport_cooldown = 30
    
    def update(self, walls, portals, boxes=None):
        self.check_collision(walls, boxes)
        self.check_portal_collision(portals)
        
        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.vx = 0
        
        if self.rect.top > SCREEN_HEIGHT:
            return "fall"
        
        return None
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
    
    def get_pos(self):
        return self.rect.centerx, self.rect.centery
