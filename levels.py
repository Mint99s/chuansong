#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
关卡数据
"""
from settings import TILE_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT

LEVELS = [
    {
        "name": "第一关：入门",
        "description": "学习基本移动和跳跃",
        "player_start": (100, 480),
        "walls": [
            (0, 520, 20, 1, True),
            (0, 520, 1, 13, False),
            (19, 520, 1, 13, False),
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
        "name": "第二关：传送门",
        "description": "学习放置和使用传送门",
        "player_start": (100, 480),
        "walls": [
            (0, 520, 20, 1, True),
            (0, 520, 1, 13, False),
            (19, 520, 1, 13, False),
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
        "name": "第三关：箱子",
        "description": "学习推动箱子",
        "player_start": (100, 480),
        "walls": [
            (0, 520, 20, 1, True),
            (0, 520, 1, 13, False),
            (19, 520, 1, 13, False),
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
        "name": "第四关：按钮机关",
        "description": "用箱子压住按钮打开出口",
        "player_start": (100, 480),
        "walls": [
            (0, 520, 20, 1, True),
            (0, 520, 1, 13, False),
            (19, 520, 1, 13, False),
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
        "name": "第五关：激光障碍",
        "description": "避开或关闭激光",
        "player_start": (100, 480),
        "walls": [
            (0, 520, 20, 1, True),
            (0, 520, 1, 13, False),
            (19, 520, 1, 13, False),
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
        "name": "第六关：综合挑战",
        "description": "使用所有学到的技巧",
        "player_start": (100, 480),
        "walls": [
            (0, 520, 20, 1, True),
            (0, 520, 1, 13, False),
            (19, 520, 1, 13, False),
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
