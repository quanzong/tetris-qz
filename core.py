# 核心游戏逻辑
import pygame
import random
import sys
from config import *
from enums import GameState
from models import Tetromino
from managers import SoundManager
from ui import Button, UIRenderer
from utils import get_font

class TetrisGame:
    def __init__(self):
        pygame.init()
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("俄罗斯方块 - 鼠标点击操作或键盘")
        self.clock = pygame.time.Clock()
        
        self.ui = UIRenderer(self.screen)
        self.sound = SoundManager()
        self._create_buttons()
        self.reset_game()

    def _create_buttons(self):
        """创建UI按钮"""
        center_x = SCREEN_WIDTH // 2
        btn_width = 200
        btn_height = 45
        
        self.start_btn = Button(
            center_x - btn_width//2, 280, btn_width, btn_height, 
            "开始游戏", self.ui.font, self.start_game
        )
        
        self.restart_btn = Button(
            center_x - btn_width//2, 360, btn_width, btn_height, 
            "重新开始", self.ui.font, self.restart_game
        )
        self.menu_btn1 = Button(
            center_x - btn_width//2, 420, btn_width, btn_height, 
            "返回菜单", self.ui.font, self.goto_menu
        )
        
        self.resume_btn = Button(
            center_x - btn_width//2, 300, btn_width, btn_height, 
            "继续游戏", self.ui.font, self.resume_game
        )
        self.menu_btn2 = Button(
            center_x - btn_width//2, 360, btn_width, btn_height, 
            "返回菜单", self.ui.font, self.goto_menu
        )

    def goto_menu(self):
        self.state = GameState.MENU
        self.sound.stop_bgm()
        
    def start_game(self):
        self.reset_game()
        self.state = GameState.PLAYING
        self.sound.play_bgm()
        
    def restart_game(self):
        self.reset_game()
        self.state = GameState.PLAYING
        self.sound.play_bgm()
        
    def resume_game(self):
        self.state = GameState.PLAYING
        self.sound.resume_bgm()

    def reset_game(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.fall_time = 0
        self.fall_speed = 0.5
        self.state = GameState.MENU
        self.soft_drop_timer = 0
        
    def new_piece(self):
        x = GRID_WIDTH // 2 - 2
        return Tetromino(x, 0, random.randint(0, len(SHAPES) - 1))

    def valid_move(self, piece, x_offset=0, y_offset=0, rotation=0):
        test_piece = Tetromino(piece.x + x_offset, piece.y + y_offset, piece.shape_index)
        test_piece.rotation = piece.rotation + rotation
        
        for x, y in test_piece.get_positions():
            if x < 0 or x >= GRID_WIDTH or y >= GRID_HEIGHT:
                return False
            if y >= 0 and self.grid[y][x]:
                return False
        return True

    def lock_piece(self, piece):
        for x, y in piece.get_positions():
            if y >= 0:
                self.grid[y][x] = piece.color
        
        lines = self.clear_lines()
        if lines > 0:
            self.lines_cleared += lines
            self.score += lines * 100 * self.level
            if lines == 4:
                self.score += 400
                self.sound.play('tetris')
            else:
                self.sound.play('clear')
            
            self.level = self.lines_cleared // 10 + 1
            self.fall_speed = max(0.05, 0.5 - (self.level - 1) * 0.05)
        else:
            self.sound.play('drop')

        self.current_piece = self.next_piece
        self.next_piece = self.new_piece()
        
        if not self.valid_move(self.current_piece):
            self.game_over()

    def game_over(self):
        self.state = GameState.GAME_OVER
        self.sound.stop_bgm()
        self.sound.play('gameover')

    def clear_lines(self):
        lines_to_clear = []
        for i, row in enumerate(self.grid):
            if all(row):
                lines_to_clear.append(i)
        
        for line in sorted(lines_to_clear, reverse=True):
            del self.grid[line]
            self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
        
        return len(lines_to_clear)

    def rotate_piece(self):
        if self.valid_move(self.current_piece, rotation=1):
            self.current_piece.rotation += 1
            self.sound.play('rotate')

    def move_piece(self, dx, dy):
        if self.valid_move(self.current_piece, dx, dy):
            self.current_piece.x += dx
            self.current_piece.y += dy
            if dx != 0:
                self.sound.play('move')
            return True
        return False

    def hard_drop(self):
        drop_distance = 0
        while self.move_piece(0, 1):
            drop_distance += 1
            self.score += 2

    def toggle_pause(self):
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED
            self.sound.pause_bgm()
        elif self.state == GameState.PAUSED:
            self.state = GameState.PLAYING
            self.sound.resume_bgm()

    def update(self, dt):
        if self.state != GameState.PLAYING:
            return
            
        self.fall_time += dt
        if self.fall_time > self.fall_speed:
            self.fall_time = 0
            if not self.move_piece(0, 1):
                self.lock_piece(self.current_piece)

    def draw(self):
        self.screen.fill(BLACK)
        
        if self.state == GameState.MENU:
            self.ui.draw_menu(self.start_btn, SCREEN_WIDTH, SCREEN_HEIGHT)
        else:
            self.ui.draw_grid(self.grid, BLOCK_SIZE, GRID_WIDTH, GRID_HEIGHT)
            if self.current_piece:
                self.ui.draw_piece(self.current_piece, BLOCK_SIZE)
            self.ui.draw_sidebar(
                self.next_piece, self.score, self.level, 
                self.lines_cleared, self.fall_speed,
                SCREEN_WIDTH, GRID_WIDTH, BLOCK_SIZE
            )
            
            if self.state == GameState.PAUSED:
                self.ui.draw_pause(self.resume_btn, self.menu_btn2, SCREEN_WIDTH, SCREEN_HEIGHT)
            elif self.state == GameState.GAME_OVER:
                self.ui.draw_game_over(
                    self.restart_btn, self.menu_btn1, 
                    self.score, self.level, SCREEN_WIDTH, SCREEN_HEIGHT
                )
        
        pygame.display.flip()

    def handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
        
        # 更新按钮悬停状态
        if self.state == GameState.MENU:
            self.start_btn.update(mouse_pos)
        elif self.state == GameState.PAUSED:
            self.resume_btn.update(mouse_pos)
            self.menu_btn2.update(mouse_pos)
        elif self.state == GameState.GAME_OVER:
            self.restart_btn.update(mouse_pos)
            self.menu_btn1.update(mouse_pos)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # 鼠标点击处理
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.state == GameState.MENU:
                    self.start_btn.handle_event(event)
                elif self.state == GameState.PAUSED:
                    self.resume_btn.handle_event(event)
                    self.menu_btn2.handle_event(event)
                elif self.state == GameState.GAME_OVER:
                    self.restart_btn.handle_event(event)
                    self.menu_btn1.handle_event(event)
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.state == GameState.MENU:
                        self.start_game()
                    elif self.state == GameState.PLAYING:
                        self.hard_drop()
                    elif self.state == GameState.GAME_OVER:
                        self.restart_game()
                
                elif event.key == pygame.K_r:
                    if self.state in [GameState.GAME_OVER, GameState.PLAYING]:
                        self.restart_game()
                
                elif event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                    if self.state in [GameState.PLAYING, GameState.PAUSED]:
                        self.toggle_pause()
                
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_LEFT:
                        self.move_piece(-1, 0)
                    elif event.key == pygame.K_RIGHT:
                        self.move_piece(1, 0)
                    elif event.key == pygame.K_UP:
                        self.rotate_piece()
                    elif event.key == pygame.K_DOWN:
                        self.soft_drop_timer = 5

    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0
            
            self.handle_events()
            self.update(dt)
            self.draw()