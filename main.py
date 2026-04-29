#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
主游戏文件
传送门解谜平台游戏
"""
import pygame
import sys

from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE,
    BACKGROUND_IMG, TILE_SIZE, WHITE, BLACK, GRAY, LIGHT_GRAY, GREEN
)
from player import Player
from portal import PortalManager
from box import Box
from button import Button
from laser import LaserSystem
from exit_door import ExitDoor
from wall import Wall
from levels import get_level, get_total_levels

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        
        self.clock = pygame.time.Clock()
        
        try:
            self.background = pygame.image.load(BACKGROUND_IMG).convert()
        except:
            self.background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            self.background.fill((20, 30, 40))
        
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        self.current_level = 0
        self.max_level = get_total_levels()
        
        self.game_state = "menu"
        
        self.player = None
        self.portal_manager = None
        self.boxes = []
        self.buttons = []
        self.laser_system = None
        self.exit_door = None
        self.walls = []
        
        self.required_buttons_for_exit = []
    
    def load_level(self, level_index):
        level_data = get_level(level_index)
        if not level_data:
            return False
        
        self.walls = []
        for wall_data in level_data["walls"]:
            x, y, count_x, count_y, is_floor = wall_data
            for i in range(count_x):
                for j in range(count_y):
                    wall = Wall(
                        (x + i) * TILE_SIZE,
                        (y + j) * TILE_SIZE,
                        is_floor
                    )
                    self.walls.append(wall)
        
        self.player = Player(
            level_data["player_start"][0],
            level_data["player_start"][1]
        )
        
        self.portal_manager = PortalManager()
        
        self.boxes = []
        for box_pos in level_data["boxes"]:
            box = Box(box_pos[0], box_pos[1])
            self.boxes.append(box)
        
        self.laser_system = LaserSystem()
        for laser_data in level_data["lasers"]:
            x, y, direction, length, active = laser_data
            self.laser_system.add_laser(x, y, direction, length, active)
        
        self.buttons = []
        for i, btn_pos in enumerate(level_data["buttons"]):
            button = Button(btn_pos[0], btn_pos[1])
            self.buttons.append(button)
            
            for laser in self.laser_system.lasers:
                if i < len(level_data["required_buttons"]):
                    if i in level_data["required_buttons"]:
                        button.linked_object = laser
        
        self.exit_door = ExitDoor(
            level_data["exit"][0],
            level_data["exit"][1]
        )
        
        self.required_buttons_for_exit = level_data["required_buttons"]
        
        return True
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == "playing":
                        self.game_state = "paused"
                    elif self.game_state == "paused":
                        self.game_state = "playing"
                
                if event.key == pygame.K_r:
                    if self.game_state == "playing":
                        self.load_level(self.current_level)
                
                if event.key == pygame.K_n:
                    if self.game_state == "level_complete":
                        if self.current_level < self.max_level - 1:
                            self.current_level += 1
                            self.load_level(self.current_level)
                            self.game_state = "playing"
                        else:
                            self.game_state = "game_complete"
                
                if event.key == pygame.K_RETURN:
                    if self.game_state == "menu":
                        self.current_level = 0
                        self.load_level(self.current_level)
                        self.game_state = "playing"
                    elif self.game_state == "game_over":
                        self.load_level(self.current_level)
                        self.game_state = "playing"
                    elif self.game_state == "game_complete":
                        self.current_level = 0
                        self.game_state = "menu"
            
            if event.type == pygame.MOUSEBUTTONDOWN and self.game_state == "playing":
                mouse_x, mouse_y = pygame.mouse.get_pos()
                
                if event.button == 1:
                    self.portal_manager.place_portal(
                        "blue", mouse_x, mouse_y, self.walls, self.player
                    )
                elif event.button == 3:
                    self.portal_manager.place_portal(
                        "orange", mouse_x, mouse_y, self.walls, self.player
                    )
        
        return True
    
    def update(self):
        if self.game_state != "playing":
            return
        
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)
        
        result = self.player.update(self.walls, self.portal_manager)
        if result == "fall":
            self.game_state = "game_over"
            return
        
        for i, box in enumerate(self.boxes):
            remaining_boxes = [b for j, b in enumerate(self.boxes) if j != i]
            box.update(self.walls, self.portal_manager, remaining_boxes)
            
            if box.rect.colliderect(self.player.rect):
                if self.player.vx > 0:
                    box.vx = 1
                elif self.player.vx < 0:
                    box.vx = -1
        
        for button in self.buttons:
            button.update(self.player, self.boxes)
        
        self.laser_system.update()
        laser_hit = self.laser_system.check_collision(self.player, self.boxes)
        if laser_hit == "player":
            self.game_state = "game_over"
            return
        
        exit_buttons = []
        for idx in self.required_buttons_for_exit:
            if idx < len(self.buttons):
                exit_buttons.append(self.buttons[idx])
        
        self.exit_door.update(exit_buttons, self.player)
        
        if self.exit_door.check_player_enter(self.player):
            self.game_state = "level_complete"
            return
        
        self.portal_manager.update()
    
    def draw(self):
        self.screen.blit(self.background, (0, 0))
        
        if self.game_state == "menu":
            self.draw_menu()
        elif self.game_state == "playing" or self.game_state == "paused":
            self.draw_game()
            if self.game_state == "paused":
                self.draw_pause()
        elif self.game_state == "game_over":
            self.draw_game()
            self.draw_game_over()
        elif self.game_state == "level_complete":
            self.draw_game()
            self.draw_level_complete()
        elif self.game_state == "game_complete":
            self.draw_game_complete()
        
        pygame.display.flip()
    
    def draw_menu(self):
        title = self.font_large.render(TITLE, True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        instructions = [
            "Controls:",
            "",
            "Arrow Keys/WASD - Move and Jump",
            "Left Mouse - Place Blue Portal",
            "Right Mouse - Place Orange Portal",
            "R - Restart Level",
            "ESC - Pause Game",
            "",
            "Press Enter to Start"
        ]
        
        for i, text in enumerate(instructions):
            line = self.font_small.render(text, True, LIGHT_GRAY)
            line_rect = line.get_rect(center=(SCREEN_WIDTH // 2, 250 + i * 30))
            self.screen.blit(line, line_rect)
    
    def draw_game(self):
        for wall in self.walls:
            wall.draw(self.screen)
        
        self.exit_door.draw(self.screen)
        
        for button in self.buttons:
            button.draw(self.screen)
        
        self.laser_system.draw(self.screen)
        
        for box in self.boxes:
            box.draw(self.screen)
        
        self.portal_manager.draw(self.screen)
        
        self.player.draw(self.screen)
        
        self.draw_hud()
    
    def draw_hud(self):
        level_text = f"Level {self.current_level + 1}/{self.max_level}"
        text = self.font_small.render(level_text, True, WHITE)
        self.screen.blit(text, (10, 10))
        
        level_data = get_level(self.current_level)
        if level_data:
            name_text = level_data["name"]
            text = self.font_small.render(name_text, True, LIGHT_GRAY)
            self.screen.blit(text, (10, 40))
            
            desc_text = level_data["description"]
            text = self.font_small.render(desc_text, True, GRAY)
            self.screen.blit(text, (10, 65))
        
        mouse_x, mouse_y = pygame.mouse.get_pos()
        pygame.draw.circle(self.screen, (100, 200, 255), (mouse_x, mouse_y), 5, 1)
    
    def draw_pause(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        text = self.font_large.render("PAUSED", True, WHITE)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(text, text_rect)
        
        subtext = self.font_medium.render("Press ESC to Continue", True, LIGHT_GRAY)
        subtext_rect = subtext.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(subtext, subtext_rect)
    
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        text = self.font_large.render("GAME OVER", True, (255, 100, 100))
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(text, text_rect)
        
        subtext = self.font_medium.render("Press Enter to Retry", True, LIGHT_GRAY)
        subtext_rect = subtext.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(subtext, subtext_rect)
    
    def draw_level_complete(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        text = self.font_large.render("LEVEL COMPLETE!", True, GREEN)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(text, text_rect)
        
        if self.current_level < self.max_level - 1:
            subtext = self.font_medium.render("Press N for Next Level", True, LIGHT_GRAY)
        else:
            subtext = self.font_medium.render("Press N to Complete Game", True, LIGHT_GRAY)
        subtext_rect = subtext.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(subtext, subtext_rect)
    
    def draw_game_complete(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((20, 40, 60))
        self.screen.blit(overlay, (0, 0))
        
        lines = [
            ("CONGRATULATIONS!", self.font_large, (100, 255, 150)),
            ("", self.font_medium, WHITE),
            ("You have completed all levels!", self.font_medium, WHITE),
            ("", self.font_medium, WHITE),
            ("Press Enter to Return to Menu", self.font_medium, LIGHT_GRAY)
        ]
        
        start_y = SCREEN_HEIGHT // 2 - len(lines) * 25
        
        for i, (text, font, color) in enumerate(lines):
            rendered = font.render(text, True, color)
            rect = rendered.get_rect(center=(SCREEN_WIDTH // 2, start_y + i * 50))
            self.screen.blit(rendered, rect)
    
    def run(self):
        running = True
        
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
