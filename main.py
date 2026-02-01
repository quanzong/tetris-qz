# 程序入口
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 确保能导入本地模块
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from core import TetrisGame

def main():
    """游戏入口函数"""
    try:
        game = TetrisGame()
        game.run()
    except Exception as e:
        print(f"游戏运行出错: {e}")
        import traceback
        traceback.print_exc()
        input("按回车键退出...")

if __name__ == "__main__":
    main()