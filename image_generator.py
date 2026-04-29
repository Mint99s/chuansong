#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
游戏图片生成器
使用PIL生成所有游戏所需的PNG素材
"""
import os
from PIL import Image, ImageDraw, ImageFilter

from settings import (
    ASSETS_DIR, TILE_SIZE,
    BLUE, ORANGE, GRAY, LIGHT_GRAY, DARK_GRAY, 
    RED, GREEN, YELLOW, WHITE, BLACK, LIGHT_BLUE, DARK_BLUE
)

def ensure_assets_dir():
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR)

def draw_rounded_rect(draw, x, y, w, h, radius, color):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=color)

def generate_player():
    size = (30, 40)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    body_color = (255, 180, 100)
    outline_color = (150, 100, 50)
    cloth_color = (0, 120, 200)
    
    draw_rounded_rect(draw, 8, 15, 14, 20, 3, cloth_color)
    draw.rectangle([8, 30, 22, 35], fill=cloth_color)
    
    draw.ellipse([8, 2, 22, 16], fill=body_color, outline=outline_color)
    
    draw.ellipse([11, 6, 15, 10], fill=WHITE)
    draw.ellipse([18, 6, 22, 10], fill=WHITE)
    draw.ellipse([13, 8, 15, 10], fill=BLACK)
    draw.ellipse([20, 8, 22, 10], fill=BLACK)
    
    draw.rectangle([8, 35, 13, 40], fill=(50, 50, 50))
    draw.rectangle([17, 35, 22, 40], fill=(50, 50, 50))
    
    img.save(os.path.join(ASSETS_DIR, 'player.png'))

def generate_portal_blue():
    size = (20, 60)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for i in range(6):
        alpha = int(200 - i * 30)
        color = (0, 150, 255, alpha)
        draw.ellipse([i, i, 20 - i, 60 - i], fill=color)
    
    draw.ellipse([6, 6, 14, 54], fill=(0, 50, 150, 255))
    
    img.save(os.path.join(ASSETS_DIR, 'portal_blue.png'))

def generate_portal_orange():
    size = (20, 60)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for i in range(6):
        alpha = int(200 - i * 30)
        color = (255, 150, 0, alpha)
        draw.ellipse([i, i, 20 - i, 60 - i], fill=color)
    
    draw.ellipse([6, 6, 14, 54], fill=(150, 80, 0, 255))
    
    img.save(os.path.join(ASSETS_DIR, 'portal_orange.png'))

def generate_box():
    size = (40, 40)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    box_color = (180, 140, 100)
    highlight = (220, 180, 140)
    shadow = (140, 100, 60)
    outline = (100, 70, 40)
    
    draw.rectangle([2, 2, 38, 38], fill=box_color, outline=outline)
    
    draw.line([2, 2, 38, 2], fill=highlight, width=2)
    draw.line([2, 2, 2, 38], fill=highlight, width=2)
    draw.line([2, 38, 38, 38], fill=shadow, width=2)
    draw.line([38, 2, 38, 38], fill=shadow, width=2)
    
    draw.line([10, 10, 10, 30], fill=outline, width=1)
    draw.line([30, 10, 30, 30], fill=outline, width=1)
    draw.line([10, 10, 30, 10], fill=outline, width=1)
    draw.line([10, 30, 30, 30], fill=outline, width=1)
    
    draw.line([10, 10, 30, 30], fill=outline, width=1)
    draw.line([30, 10, 10, 30], fill=outline, width=1)
    
    img.save(os.path.join(ASSETS_DIR, 'box.png'))

def generate_button():
    size = (40, 20)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    base_color = (100, 100, 100)
    button_color = (200, 50, 50)
    highlight = (255, 100, 100)
    
    draw.rectangle([5, 15, 35, 20], fill=base_color)
    
    draw_rounded_rect(draw, 5, 5, 30, 10, 3, button_color)
    
    draw.line([8, 5, 32, 5], fill=highlight, width=2)
    
    img.save(os.path.join(ASSETS_DIR, 'button.png'))

def generate_button_pressed():
    size = (40, 20)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    base_color = (100, 100, 100)
    button_color = (150, 50, 50)
    
    draw.rectangle([5, 15, 35, 20], fill=base_color)
    
    draw_rounded_rect(draw, 5, 12, 30, 8, 3, button_color)
    
    img.save(os.path.join(ASSETS_DIR, 'button_pressed.png'))

def generate_laser_h():
    size = (40, 6)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for i in range(3):
        alpha = int(255 - i * 50)
        draw.rectangle([0, i, 40, 6 - i], fill=(255, 0, 0, alpha))
    
    draw.rectangle([0, 2, 40, 4], fill=(255, 255, 255, 255))
    
    img.save(os.path.join(ASSETS_DIR, 'laser_h.png'))

def generate_laser_v():
    size = (6, 40)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for i in range(3):
        alpha = int(255 - i * 50)
        draw.rectangle([i, 0, 6 - i, 40], fill=(255, 0, 0, alpha))
    
    draw.rectangle([2, 0, 4, 40], fill=(255, 255, 255, 255))
    
    img.save(os.path.join(ASSETS_DIR, 'laser_v.png'))

def generate_laser_emitter():
    size = (40, 40)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    body_color = (80, 80, 80)
    highlight = (120, 120, 120)
    
    draw.rectangle([5, 5, 35, 35], fill=body_color, outline=highlight)
    draw.rectangle([10, 10, 30, 30], fill=body_color)
    
    draw.ellipse([15, 15, 25, 25], fill=RED)
    
    img.save(os.path.join(ASSETS_DIR, 'laser_emitter.png'))

def generate_laser_receiver():
    size = (40, 40)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    body_color = (80, 80, 80)
    highlight = (120, 120, 120)
    
    draw.rectangle([5, 5, 35, 35], fill=body_color, outline=highlight)
    draw.rectangle([10, 10, 30, 30], fill=body_color)
    
    draw.ellipse([15, 15, 25, 25], fill=GREEN)
    
    img.save(os.path.join(ASSETS_DIR, 'laser_receiver.png'))

def generate_exit():
    size = (40, 60)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    frame_color = (150, 150, 150)
    door_color = (50, 150, 50)
    inner_color = (100, 255, 100)
    
    draw.rectangle([5, 5, 35, 55], fill=frame_color)
    draw.rectangle([10, 10, 30, 50], fill=door_color)
    
    for i in range(5):
        alpha = int(150 + i * 20)
        color = (50 + i * 30, 150 + i * 20, 50 + i * 30, alpha)
        draw.rectangle([12 + i, 12 + i, 28 - i, 48 - i], fill=color)
    
    draw.ellipse([18, 25, 22, 29], fill=inner_color)
    
    img.save(os.path.join(ASSETS_DIR, 'exit.png'))

def generate_wall():
    size = (40, 40)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    wall_color = (80, 80, 80)
    mortar_color = (60, 60, 60)
    
    draw.rectangle([0, 0, 40, 40], fill=mortar_color)
    
    draw.rectangle([1, 1, 19, 19], fill=wall_color, outline=mortar_color)
    draw.rectangle([21, 1, 39, 19], fill=wall_color, outline=mortar_color)
    draw.rectangle([1, 21, 19, 39], fill=wall_color, outline=mortar_color)
    draw.rectangle([21, 21, 39, 39], fill=wall_color, outline=mortar_color)
    
    draw.line([1, 1, 19, 1], fill=(100, 100, 100), width=1)
    draw.line([1, 1, 1, 19], fill=(100, 100, 100), width=1)
    draw.line([21, 1, 39, 1], fill=(100, 100, 100), width=1)
    draw.line([21, 1, 21, 19], fill=(100, 100, 100), width=1)
    draw.line([1, 21, 19, 21], fill=(100, 100, 100), width=1)
    draw.line([1, 21, 1, 39], fill=(100, 100, 100), width=1)
    draw.line([21, 21, 39, 21], fill=(100, 100, 100), width=1)
    draw.line([21, 21, 21, 39], fill=(100, 100, 100), width=1)
    
    img.save(os.path.join(ASSETS_DIR, 'wall.png'))

def generate_floor():
    size = (40, 40)
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    floor_color = (100, 100, 100)
    highlight = (120, 120, 120)
    shadow = (80, 80, 80)
    outline = (60, 60, 60)
    
    draw.rectangle([0, 0, 40, 40], fill=floor_color, outline=outline)
    
    draw.line([0, 0, 40, 0], fill=highlight, width=2)
    draw.line([0, 0, 0, 40], fill=highlight, width=2)
    draw.line([0, 38, 40, 38], fill=shadow, width=2)
    draw.line([38, 0, 38, 40], fill=shadow, width=2)
    
    draw.rectangle([5, 5, 15, 15], fill=shadow)
    draw.rectangle([25, 25, 35, 35], fill=shadow)
    
    img.save(os.path.join(ASSETS_DIR, 'floor.png'))

def generate_background():
    size = (800, 600)
    img = Image.new('RGBA', size, (20, 30, 40, 255))
    draw = ImageDraw.Draw(img)
    
    for i in range(0, 800, 40):
        draw.line([i, 0, i, 600], fill=(30, 40, 50, 100), width=1)
    for i in range(0, 600, 40):
        draw.line([0, i, 800, i], fill=(30, 40, 50, 100), width=1)
    
    for i in range(5):
        x = 100 + i * 150
        y = 100 + (i % 3) * 150
        draw.rectangle([x, y, x + 60, y + 40], fill=(40, 50, 60), outline=(60, 70, 80))
        draw.rectangle([x + 5, y + 5, x + 25, y + 30], fill=(0, 50, 100))
        draw.rectangle([x + 30, y + 5, x + 55, y + 30], fill=(100, 50, 0))
    
    light_color = (255, 255, 200)
    for i in range(3):
        x = 200 + i * 200
        draw.rectangle([x, 10, x + 30, 20], fill=light_color)
        draw.ellipse([x, 10, x + 30, 30], fill=light_color)
    
    for i in range(4):
        x = 50 + i * 200
        draw.line([x, 0, x, 600], fill=(100, 100, 100), width=1)
    
    img.save(os.path.join(ASSETS_DIR, 'background.png'))

def generate_all_images():
    print("正在生成游戏图片素材...")
    ensure_assets_dir()
    
    generate_player()
    print("  [OK] 角色图片")
    
    generate_portal_blue()
    print("  [OK] 蓝色传送门")
    
    generate_portal_orange()
    print("  [OK] 橙色传送门")
    
    generate_box()
    print("  [OK] 箱子")
    
    generate_button()
    print("  [OK] 按钮")
    
    generate_button_pressed()
    print("  [OK] 按下的按钮")
    
    generate_laser_h()
    print("  [OK] 水平激光")
    
    generate_laser_v()
    print("  [OK] 垂直激光")
    
    generate_laser_emitter()
    print("  [OK] 激光发射器")
    
    generate_laser_receiver()
    print("  [OK] 激光接收器")
    
    generate_exit()
    print("  [OK] 出口门")
    
    generate_wall()
    print("  [OK] 墙壁")
    
    generate_floor()
    print("  [OK] 地板")
    
    generate_background()
    print("  [OK] 背景")
    
    print("\n所有图片素材生成完成！")

if __name__ == "__main__":
    generate_all_images()
