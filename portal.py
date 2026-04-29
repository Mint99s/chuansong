#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
传送门类和传送门管理器
"""
import pygame
from settings import (
    PORTAL_BLUE_IMG, PORTAL_ORANGE_IMG, TILE_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT
)

class Portal(pygame.sprite.Sprite):
    def __init__(self, portal_type, x, y, orientation="right"):
        super().__init__()
        
        self.portal_type = portal_type
        self.orientation = orientation
        
        if portal_type == "blue":
            self.original_image = pygame.image.load(PORTAL_BLUE_IMG).convert_alpha()
        else:
            self.original_image = pygame.image.load(PORTAL_ORANGE_IMG).convert_alpha()
        
        self.orientation = orientation
        self.image = self.original_image.copy()
        self.adjust_image_orientation()
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.active = True
        self.anim_frame = 0
    
    def adjust_image_orientation(self):
        if self.orientation == "left":
            self.image = pygame.transform.flip(self.original_image, True, False)
        elif self.orientation == "up":
            self.image = pygame.transform.rotate(self.original_image, 90)
        elif self.orientation == "down":
            self.image = pygame.transform.rotate(self.original_image, -90)
        else:
            self.image = self.original_image.copy()
        
        self.rect = self.image.get_rect()
    
    def update_animation(self):
        self.anim_frame += 0.1
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)

class PortalManager:
    def __init__(self):
        self.blue_portal = None
        self.orange_portal = None
    
    def place_portal(self, portal_type, x, y, walls, player):
        orientation = self.find_portal_orientation(x, y, walls, player)
        
        if orientation is None:
            return None
        
        adjusted_x, adjusted_y = self.adjust_portal_position(x, y, orientation, walls)
        
        if adjusted_x is None or adjusted_y is None:
            return None
        
        if portal_type == "blue":
            self.blue_portal = Portal("blue", adjusted_x, adjusted_y, orientation)
            return self.blue_portal
        else:
            self.orange_portal = Portal("orange", adjusted_x, adjusted_y, orientation)
            return self.orange_portal
    
    def find_portal_orientation(self, x, y, walls, player):
        player_center_x, player_center_y = player.get_pos()
        
        dx = x - player_center_x
        dy = y - player_center_y
        
        tile_x = x // TILE_SIZE
        tile_y = y // TILE_SIZE
        
        orientations = ["right", "left", "down", "up"]
        
        for orient in orientations:
            check_x, check_y = tile_x, tile_y
            
            if orient == "right":
                check_x -= 1
            elif orient == "left":
                check_x += 1
            elif orient == "down":
                check_y -= 1
            elif orient == "up":
                check_y += 1
            
            for wall in walls:
                wall_tile_x = wall.rect.x // TILE_SIZE
                wall_tile_y = wall.rect.y // TILE_SIZE
                
                if wall_tile_x == check_x and wall_tile_y == check_y:
                    return orient
        
        return None
    
    def adjust_portal_position(self, x, y, orientation, walls):
        tile_x = x // TILE_SIZE
        tile_y = y // TILE_SIZE
        
        wall_tile_x = tile_x
        wall_tile_y = tile_y
        
        if orientation == "right":
            wall_tile_x -= 1
        elif orientation == "left":
            wall_tile_x += 1
        elif orientation == "down":
            wall_tile_y -= 1
        elif orientation == "up":
            wall_tile_y += 1
        
        wall_found = False
        for wall in walls:
            wt_x = wall.rect.x // TILE_SIZE
            wt_y = wall.rect.y // TILE_SIZE
            if wt_x == wall_tile_x and wt_y == wall_tile_y:
                wall_found = True
                break
        
        if not wall_found:
            return None, None
        
        if orientation in ["left", "right"]:
            portal_x = wall_tile_x * TILE_SIZE
            if orientation == "right":
                portal_x += TILE_SIZE - 20
            portal_y = tile_y * TILE_SIZE - 10
            if portal_y < 0:
                portal_y = 0
            if portal_y + 60 > SCREEN_HEIGHT:
                portal_y = SCREEN_HEIGHT - 60
            return portal_x, portal_y
        else:
            portal_x = tile_x * TILE_SIZE - 10
            if portal_x < 0:
                portal_x = 0
            if portal_x + 60 > SCREEN_WIDTH:
                portal_x = SCREEN_WIDTH - 60
            portal_y = wall_tile_y * TILE_SIZE
            if orientation == "down":
                portal_y += TILE_SIZE - 20
            return portal_x, portal_y
    
    def get_other_portal(self, portal):
        if portal == self.blue_portal:
            return self.orange_portal
        elif portal == self.orange_portal:
            return self.blue_portal
        return None
    
    def clear_portals(self):
        self.blue_portal = None
        self.orange_portal = None
    
    def update(self):
        if self.blue_portal:
            self.blue_portal.update_animation()
        if self.orange_portal:
            self.orange_portal.update_animation()
    
    def draw(self, screen):
        if self.blue_portal:
            self.blue_portal.draw(screen)
        if self.orange_portal:
            self.orange_portal.draw(screen)
    
    def get_all_portals(self):
        portals = []
        if self.blue_portal and self.blue_portal.active:
            portals.append(self.blue_portal)
        if self.orange_portal and self.orange_portal.active:
            portals.append(self.orange_portal)
        return portals
    
    def __iter__(self):
        return iter(self.get_all_portals())
