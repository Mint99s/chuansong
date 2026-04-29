#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
游戏配置文件
"""
import os

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Portal Puzzle Platformer"

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 100, 255)
ORANGE = (255, 150, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
DARK_BLUE = (0, 50, 100)
LIGHT_BLUE = (100, 200, 255)

GRAVITY = 0.5
PLAYER_SPEED = 4
JUMP_FORCE = -12
BOX_SPEED = 2
BOX_GRAVITY = 0.5

TILE_SIZE = 40

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")

PLAYER_IMG = os.path.join(ASSETS_DIR, "player.png")
PORTAL_BLUE_IMG = os.path.join(ASSETS_DIR, "portal_blue.png")
PORTAL_ORANGE_IMG = os.path.join(ASSETS_DIR, "portal_orange.png")
BOX_IMG = os.path.join(ASSETS_DIR, "box.png")
BUTTON_IMG = os.path.join(ASSETS_DIR, "button.png")
BUTTON_PRESSED_IMG = os.path.join(ASSETS_DIR, "button_pressed.png")
LASER_H_IMG = os.path.join(ASSETS_DIR, "laser_h.png")
LASER_V_IMG = os.path.join(ASSETS_DIR, "laser_v.png")
EXIT_IMG = os.path.join(ASSETS_DIR, "exit.png")
WALL_IMG = os.path.join(ASSETS_DIR, "wall.png")
FLOOR_IMG = os.path.join(ASSETS_DIR, "floor.png")
BACKGROUND_IMG = os.path.join(ASSETS_DIR, "background.png")
LASER_EMITTER_IMG = os.path.join(ASSETS_DIR, "laser_emitter.png")
LASER_RECEIVER_IMG = os.path.join(ASSETS_DIR, "laser_receiver.png")
