#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
关卡数据
注意：所有坐标使用 tile 索引（0-19 for x, 0-14 for y）
每个 tile = 40 像素
屏幕：800x600 = 20x15 tiles
"""
from settings import TILE_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT

LEVELS = [
    {
        "name": "Level 1: Basics",
        "description": "Learn movement and jumping",
        "player_start": (100, 480),
        "walls": [
            (0, 13, 20, 2, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (5, 11, 4, 1, True),
            (12, 9, 4, 1, True),
        ],
        "boxes": [],
        "buttons": [],
        "lasers": [],
        "exit": (720, 460),
        "required_buttons": [],
    },
    {
        "name": "Level 2: Portals",
        "description": "Learn to place and use portals",
        "player_start": (100, 480),
        "walls": [
            (0, 13, 20, 2, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (8, 5, 4, 8, False),
        ],
        "boxes": [],
        "buttons": [],
        "lasers": [],
        "exit": (720, 460),
        "required_buttons": [],
    },
    {
        "name": "Level 3: Boxes",
        "description": "Learn to push boxes",
        "player_start": (100, 480),
        "walls": [
            (0, 13, 20, 2, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (10, 8, 5, 1, True),
            (14, 10, 3, 3, False),
        ],
        "boxes": [
            (300, 480),
        ],
        "buttons": [],
        "lasers": [],
        "exit": (480, 260),
        "required_buttons": [],
    },
    {
        "name": "Level 4: Buttons",
        "description": "Use box to press button and open exit",
        "player_start": (100, 480),
        "walls": [
            (0, 13, 20, 2, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (8, 8, 4, 1, True),
        ],
        "boxes": [
            (300, 480),
        ],
        "buttons": [
            (600, 500),
        ],
        "lasers": [],
        "exit": (360, 260),
        "required_buttons": [0],
    },
    {
        "name": "Level 5: Lasers",
        "description": "Avoid or disable lasers",
        "player_start": (100, 480),
        "walls": [
            (0, 13, 20, 2, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (5, 10, 4, 1, True),
            (12, 8, 4, 1, True),
        ],
        "boxes": [],
        "buttons": [],
        "lasers": [
            (400, 500, "horizontal", 8, True),
        ],
        "exit": (720, 460),
        "required_buttons": [],
    },
    {
        "name": "Level 6: Challenge",
        "description": "Use all skills you learned",
        "player_start": (100, 480),
        "walls": [
            (0, 13, 20, 2, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (6, 10, 3, 1, True),
            (12, 8, 3, 1, True),
            (8, 6, 4, 1, True),
            (4, 4, 4, 1, True),
            (10, 5, 1, 3, False),
        ],
        "boxes": [
            (400, 480),
        ],
        "buttons": [
            (200, 500),
        ],
        "lasers": [
            (560, 500, "horizontal", 4, True),
        ],
        "exit": (200, 100),
        "required_buttons": [0],
    },
]

def get_level(level_index):
    if 0 <= level_index < len(LEVELS):
        return LEVELS[level_index]
    return None

def get_total_levels():
    return len(LEVELS)
