# 🎮 俄罗斯方块 (Tetris)

一个使用 Pygame 开发的经典俄罗斯方块游戏，采用模块化架构设计，支持键盘和鼠标操作，包含完整的音效系统和流畅的游戏体验。

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ 功能特性

- 🎯 **经典玩法**：完整的俄罗斯方块核心机制（旋转、消行、计分）
- 🎵 **音效系统**： procedurally generated 柔和音效与背景音乐
- 🖱️ **双模控制**：支持键盘操作和鼠标点击界面按钮
- ⏸️ **暂停功能**：游戏可随时暂停/恢复，BGM 同步控制
- 📊 **等级系统**：随消行数增加速度逐渐提升
- 🎨 **视觉反馈**：网格线、预览区、分数统计、操作提示
- 🌍 **跨平台**：支持 Windows、macOS、Linux

## 🚀 快速开始

### 环境要求

- Python 3.7 或更高版本
- Pygame 2.0 或更高版本
- NumPy（用于音效生成）

### 安装步骤

1. **克隆仓库**
   ```bash
   git clone https://github.com/yourusername/tetris-pygame.git
   cd tetris-pygame
```

2. **安装依赖**

   ```bash
   pip install pygame numpy
   ```
3. **运行游戏**

   ```bash
   python main.py
   ```

## 🎮 操作指南

### 键盘控制


| 按键                    | 功能              |
| ----------------------- | ----------------- |
| `←` `→`               | 左右移动方块      |
| `↑`                    | 旋转方块          |
| `↓`                    | 加速下落          |
| `Space`                 | 硬降（直接落底）  |
| `P` / `Esc`             | 暂停/恢复游戏     |
| `R`                     | 重新开始          |
| `Space` (菜单/结束界面) | 开始游戏/重新开始 |

### 鼠标控制

- **主菜单**：点击"开始游戏"按钮
- **暂停界面**：点击"继续游戏"或"返回菜单"
- **结束界面**：点击"重新开始"或"返回菜单"

## 📁 项目结构

```
tetris_project/
├── main.py              # 程序入口，负责初始化与主循环
├── config.py            # 游戏常量配置（尺寸、颜色、方块形状）
├── enums.py             # 游戏状态枚举（菜单、游戏中、暂停、结束）
├── utils.py             # 工具函数（字体加载等）
├── models.py            # 数据模型（Tetromino 类）
├── managers.py          # 资源管理器（SoundManager 音效管理）
├── ui.py                # 用户界面（Button 类、UIRenderer 渲染器）
├── core.py              # 核心游戏逻辑（TetrisGame 主类）
└── README.md            # 项目说明文档
```

### 架构说明

- **config.py**: 集中管理所有游戏参数，便于调整难度和外观
- **models.py**: 纯数据结构，负责方块状态管理和旋转计算
- **managers.py**: 封装音效生成与播放控制，支持 BGM 暂停/恢复
- **ui.py**: 分离渲染逻辑，包含按钮组件和各类界面绘制方法
- **core.py**: 游戏主循环、状态管理、碰撞检测、计分系统

## 🛠️ 技术细节

### 音效生成

使用 NumPy 实时生成正弦波音效，无需外部音频文件：

- 移动音效：220Hz 短促低音
- 旋转音效：330Hz 中音
- 消除音效：440Hz 中高音
- BGM：C大调和弦进行（C-G-Am-F），80BPM 舒缓节奏

### 游戏算法

- **碰撞检测**：基于坐标映射的网格验证
- **旋转系统**：矩阵转置实现顺时针旋转
- **消行算法**：扫描全满行后整体下移
- **计分系统**：基础分 × 等级 + 四行消除奖励（Tetris）

## 📝 开发计划

- [ ]  添加高分榜本地存储
- [ ]  实现幽灵方块（预览落点）
- [ ]  增加音效音量调节
- [ ]  支持自定义按键映射
- [ ]  添加 AI 对战模式
- [ ]  实现 Hold 功能（暂存方块）

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目基于 MIT 许可证开源 - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- 音效合成参考 Pygame 音频文档
- 字体渲染支持跨平台中文字体自动检测

---

**享受游戏！** 🎉 如有问题请在 Issues 中反馈。