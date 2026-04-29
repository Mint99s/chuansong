#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
关卡数据
"""
from settings import TILE_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT

LEVELS = [
    {
        "name": "Level 1: Basics",
        "description": "Learn movement and jumping",
        "player_start": (100, 480),
        "walls": [
            (0, 520, 20, 1, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (5, 440, 4, 1, True),
            (12, 360, 4, 1, True),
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
            (0, 520, 20, 1, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (8, 200, 4, 8, False),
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
            (0, 520, 20, 1, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (10, 320, 5, 1, True),
            (14, 400, 3, 3, False),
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
            (0, 520, 20, 1, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (8, 320, 4, 1, True),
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
            (0, 520, 20, 1, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (5, 400, 4, 1, True),
            (12, 320, 4, 1, True),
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
            (0, 520, 20, 1, True),
            (0, 0, 1, 13, False),
            (19, 0, 1, 13, False),
            (0, 0, 20, 1, False),
            (6, 400, 3, 1, True),
            (12, 320, 3, 1, True),
            (8, 240, 4, 1, True),
            (4, 160, 4, 1, True),
            (10, 200, 1, 3, False),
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
