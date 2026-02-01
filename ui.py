# UI组件（按钮、渲染）
import pygame
from config import BUTTON_COLOR, BUTTON_HOVER, WHITE, BLACK, DARK_GRAY, GRAY, YELLOW, CYAN, RED
from utils import get_font

class Button:
    def __init__(self, x, y, w, h, text, font, callback=None):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font
        self.callback = callback
        self.hovered = False
        
    def draw(self, surface):
        color = BUTTON_HOVER if self.hovered else BUTTON_COLOR
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=8)
        text_surf = self.font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
        
    def update(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.callback:
                self.callback()
                return True
        return False

class UIRenderer:
    """负责所有界面渲染"""
    
    def __init__(self, screen):
        self.screen = screen
        self.font = get_font(22)
        self.small_font = get_font(18)
        self.big_font = get_font(36, bold=True)
        self.title_font = get_font(48, bold=True)
    
    def draw_grid(self, grid, block_size, grid_width, grid_height):
        """绘制游戏网格和已固定的方块"""
        for y, row in enumerate(grid):
            for x, val in enumerate(row):
                if val:
                    pygame.draw.rect(self.screen, val, 
                                   (x * block_size, y * block_size, 
                                    block_size, block_size))
                    pygame.draw.rect(self.screen, WHITE, 
                                   (x * block_size, y * block_size, 
                                    block_size, block_size), 1)
        
        # 网格线
        for i in range(grid_width + 1):
            pygame.draw.line(self.screen, DARK_GRAY, 
                           (i * block_size, 0), 
                           (i * block_size, grid_height * block_size))
        for i in range(grid_height + 1):
            pygame.draw.line(self.screen, DARK_GRAY, 
                           (0, i * block_size), 
                           (grid_width * block_size, i * block_size))
        
        # 边框
        pygame.draw.rect(self.screen, WHITE, 
                        (0, 0, grid_width * block_size, grid_height * block_size), 2)

    def draw_piece(self, piece, block_size, offset_x=0, offset_y=0):
        """绘制方块"""
        shape = piece.get_rotated_shape()
        for i, row in enumerate(shape):
            for j, val in enumerate(row):
                if val:
                    x = (piece.x + j) * block_size + offset_x
                    y = (piece.y + i) * block_size + offset_y
                    if y >= 0:
                        pygame.draw.rect(self.screen, piece.color, 
                                       (x, y, block_size, block_size))
                        pygame.draw.rect(self.screen, WHITE, 
                                       (x, y, block_size, block_size), 1)

    def draw_sidebar(self, next_piece, score, level, lines_cleared, fall_speed, 
                     screen_width, grid_width, block_size):
        """绘制侧边栏"""
        sidebar_x = grid_width * block_size + 15
        sidebar_width = screen_width - grid_width * block_size - 15
        
        # 背景
        pygame.draw.rect(self.screen, DARK_GRAY, 
                        (grid_width * block_size, 0, 
                         screen_width - grid_width * block_size, 
                         grid_width * block_size * 2))  # 使用SCREEN_HEIGHT
        
        # 标题
        title = self.title_font.render("俄罗斯方块", True, YELLOW)
        if title.get_width() > sidebar_width:
            title = self.big_font.render("俄罗斯方块", True, YELLOW)
        title_x = sidebar_x + (sidebar_width - title.get_width()) // 2
        self.screen.blit(title, (title_x, 15))
        
        # 下一个方块预览
        y_offset = 70
        preview_text = self.font.render("下一个:", True, WHITE)
        self.screen.blit(preview_text, (sidebar_x + 10, y_offset))
        
        preview_box_size = 120
        preview_x = sidebar_x + 10
        preview_y = y_offset + 30
        pygame.draw.rect(self.screen, BLACK, 
                        (preview_x, preview_y, preview_box_size, preview_box_size))
        
        # 绘制下一个方块
        if next_piece:
            offset_x = preview_x + 20
            offset_y = preview_y + 20
            for i, row in enumerate(next_piece.shape):
                for j, val in enumerate(row):
                    if val:
                        pygame.draw.rect(self.screen, next_piece.color, 
                                       (offset_x + j * 25, offset_y + i * 25, 24, 24))
                        pygame.draw.rect(self.screen, WHITE, 
                                       (offset_x + j * 25, offset_y + i * 25, 24, 24), 1)
        
        # 分数信息
        y_pos = preview_y + preview_box_size + 20
        infos = [
            f"分数: {score}",
            f"等级: {level}",
            f"消除: {lines_cleared}",
            f"速度: {fall_speed:.2f}s"
        ]
        for info in infos:
            text = self.font.render(info, True, WHITE)
            self.screen.blit(text, (sidebar_x + 10, y_pos))
            y_pos += 30
        
        # 操作说明
        y_pos += 10
        help_title = self.font.render("操作说明:", True, GRAY)
        self.screen.blit(help_title, (sidebar_x + 10, y_pos))
        y_pos += 28
        
        helps = ["← → 移动", "↑ 旋转", "↓ 加速", "空格 下落", "P 暂停", "R 重开"]
        for help_text in helps:
            text = self.small_font.render(help_text, True, GRAY)
            self.screen.blit(text, (sidebar_x + 10, y_pos))
            y_pos += 24

    def draw_menu(self, start_btn, screen_width, screen_height):
        """绘制主菜单"""
        self.screen.fill(BLACK)
        center_x = screen_width // 2
        
        title = self.title_font.render("俄罗斯方块", True, CYAN)
        subtitle = self.big_font.render("TETRIS", True, GRAY)
        
        self.screen.blit(title, (center_x - title.get_width()//2, 120))
        self.screen.blit(subtitle, (center_x - subtitle.get_width()//2, 180))
        
        score_text = self.font.render(f"准备挑战高分吧！", True, YELLOW)
        self.screen.blit(score_text, (center_x - score_text.get_width()//2, 240))
        
        start_btn.draw(self.screen)
        
        hint = self.small_font.render("提示: 点击按钮或按空格键开始", True, GRAY)
        self.screen.blit(hint, (center_x - hint.get_width()//2, 380))
        
        ime_hint = self.small_font.render("中文输入法下请使用鼠标点击", True, DARK_GRAY)
        self.screen.blit(ime_hint, (center_x - ime_hint.get_width()//2, 550))

    def draw_pause(self, resume_btn, menu_btn, screen_width, screen_height):
        """绘制暂停界面"""
        s = pygame.Surface((screen_width, screen_height))
        s.set_alpha(200)
        s.fill(BLACK)
        self.screen.blit(s, (0, 0))
        
        text = self.big_font.render("游戏暂停", True, YELLOW)
        center_x = screen_width // 2
        self.screen.blit(text, (center_x - text.get_width()//2, 220))
        
        mute_text = self.small_font.render("BGM已暂停", True, GRAY)
        self.screen.blit(mute_text, (center_x - mute_text.get_width()//2, 270))
        
        resume_btn.draw(self.screen)
        menu_btn.draw(self.screen)

    def draw_game_over(self, restart_btn, menu_btn, score, level, screen_width, screen_height):
        """绘制游戏结束界面"""
        s = pygame.Surface((screen_width, screen_height))
        s.set_alpha(200)
        s.fill(BLACK)
        self.screen.blit(s, (0, 0))
        
        center_x = screen_width // 2
        
        over_text = self.big_font.render("游戏结束", True, RED)
        score_text = self.font.render(f"最终分数: {score}", True, WHITE)
        level_text = self.font.render(f"到达等级: {level}", True, WHITE)
        
        self.screen.blit(over_text, (center_x - over_text.get_width()//2, 200))
        self.screen.blit(score_text, (center_x - score_text.get_width()//2, 280))
        self.screen.blit(level_text, (center_x - level_text.get_width()//2, 315))
        
        restart_btn.draw(self.screen)
        menu_btn.draw(self.screen)
        
        hint = self.small_font.render("按 R 键或点击按钮", True, GRAY)
        self.screen.blit(hint, (center_x - hint.get_width()//2, 480))