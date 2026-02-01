# 数据模型（方块）
from config import BLOCK_SIZE, SHAPES, SHAPE_COLORS

class Tetromino:
    def __init__(self, x, y, shape_index):
        self.x = x
        self.y = y
        self.shape_index = shape_index
        self.shape = SHAPES[shape_index]
        self.color = SHAPE_COLORS[shape_index]
        self.rotation = 0

    def get_rotated_shape(self):
        shape = self.shape
        for _ in range(self.rotation % 4):
            shape = [list(row) for row in zip(*shape[::-1])]
        return shape

    def get_positions(self):
        positions = []
        shape = self.get_rotated_shape()
        for i, row in enumerate(shape):
            for j, val in enumerate(row):
                if val:
                    positions.append((self.x + j, self.y + i))
        return positions