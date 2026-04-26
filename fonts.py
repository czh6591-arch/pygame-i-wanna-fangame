import pygame
import os
import sys


def get_chinese_font(size):
    if sys.platform == "win32":
        font_paths = [
            "C:/Windows/Fonts/simhei.ttf",
            "C:/Windows/Fonts/msyh.ttc",
            "C:/Windows/Fonts/simsun.ttc",
            "C:/Windows/Fonts/msyhbd.ttc",
        ]
        for font_path in font_paths:
            if os.path.exists(font_path):
                try:
                    return pygame.font.Font(font_path, size)
                except pygame.error:
                    continue
    
    try:
        font_paths = pygame.font.get_fonts()
        for font_name in font_paths:
            if "chinese" in font_name.lower() or "cjk" in font_name.lower():
                try:
                    return pygame.font.SysFont(font_name, size)
                except pygame.error:
                    continue
    except:
        pass
    
    return pygame.font.Font(None, size)
