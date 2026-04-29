#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
玩家角色类
"""
import pygame
from settings import (
    PLAYER_SPEED, GRAVITY, JUMP_FORCE, TILE_SIZE,
    PLAYER_IMG, SCREEN_WIDTH, SCREEN_HEIGHT
)

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.image = pygame.image.load(PLAYER_IMG).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.vx = 0
        self.vy = 0
        
        self.on_ground = False
        self.facing_right = True
        
        self.teleport_cooldown = 0
    
    def handle_input(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -PLAYER_SPEED
            self.facing_right = False
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = PLAYER_SPEED
            self.facing_right = True
        else:
            self.vx = 0
        
        if (keys[pygame.K_UP] or keys[pygame.K_w] or keys[pygame.K_SPACE]) and self.on_ground:
            self.vy = JUMP_FORCE
            self.on_ground = False
    
    def apply_gravity(self):
        self.vy += GRAVITY
        if self.vy > 15:
            self.vy = 15
    
    def check_collision(self, walls):
        self.rect.x += self.vx
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if self.vx > 0:
                    self.rect.right = wall.rect.left
                elif self.vx < 0:
                    self.rect.left = wall.rect.right
                self.vx = 0
        
        self.apply_gravity()
        self.rect.y += self.vy
        
        self.on_ground = False
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if self.vy > 0:
                    self.rect.bottom = wall.rect.top
                    self.on_ground = True
                elif self.vy < 0:
                    self.rect.top = wall.rect.bottom
                self.vy = 0
    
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
        offset_x = 10 if self.facing_right else -10
        
        self.rect.centerx = target_portal.rect.centerx + offset_x
        self.rect.centery = target_portal.rect.centery
        
        if target_portal.orientation == "right":
            self.vx = abs(self.vx) if self.vx != 0 else PLAYER_SPEED
            self.facing_right = True
        elif target_portal.orientation == "left":
            self.vx = -abs(self.vx) if self.vx != 0 else -PLAYER_SPEED
            self.facing_right = False
        elif target_portal.orientation == "down":
            self.vy = abs(self.vy) if self.vy != 0 else 5
        elif target_portal.orientation == "up":
            self.vy = -abs(self.vy) if self.vy != 0 else -5
        
        self.teleport_cooldown = 30
    
    def update(self, walls, portals):
        self.check_collision(walls)
        self.check_portal_collision(portals)
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        
        if self.rect.top > SCREEN_HEIGHT:
            return "fall"
        
        return None
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
    
    def get_pos(self):
        return self.rect.centerx, self.rect.centery
