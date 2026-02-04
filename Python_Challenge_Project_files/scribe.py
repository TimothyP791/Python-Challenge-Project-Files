import time
import os
import math

scribes = {
    'name': ['scribe_square', 'scribe_compass'],
    'starting_position': [[0, 0], [5, 5]],
    'direction0': [math.sin(math.radians(0)), -math.cos(math.radians(0))],
    'direction45': [math.sin(math.radians(45)), -math.cos(math.radians(45))],
    'direction90': [math.sin(math.radians(90)), -math.cos(math.radians(90))],
    'direction135': [math.sin(math.radians(135)), -math.cos(math.radians(135))],
    'direction180': [math.sin(math.radians(180)), -math.cos(math.radians(180))],
    'direction225': [math.sin(math.radians(225)), -math.cos(math.radians(225))],
    'direction270': [math.sin(math.radians(270)), -math.cos(math.radians(270))],
    'direction315': [math.sin(math.radians(315)), -math.cos(math.radians(315))],
    'up_direction': [0, -1],
    'down_direction': [0, 1],
    'left_direction': [-1, 0],
    'right_direction': [1, 0]

}

class Canvas:
    def __init__(self, width, height):
        self._x = width
        self._y = height
        self._canvas = [[' ' for y in range(self._y)] for x in range(self._x)]

    def hitsWall(self, point):
        return round(point[0]) < 0 or round(point[0]) >= self._x or round(point[1]) < 0 or round(point[1]) >= self._y

    def setPos(self, pos, mark):
        if 0 <= pos[0] < self._x and 0 <= pos[1] < self._y:
            self._canvas[round(pos[0])][round(pos[1])] = mark

    def clear(self): 
        os.system('cls' if os.name == 'nt' else 'clear')

    def print(self):
        self.clear()
        for y in range(self._y):
            print(' '.join([col[y] for col in self._canvas]))

class TerminalScribe:
    def __init__(self, canvas, scribes):
        self.canvas = canvas
        self.scribes = scribes
        self.pos = [0, 0]
        self.direction = [0, 1]

        self.mark = '*'
        self.trail = '.'

    def forward(self):

        next_pos = [self.pos[0] + self.direction[0], self.pos[1] + self.direction[1]]

        if self.canvas.hitsWall(next_pos):
            if next_pos[0] <= 0 or next_pos[0] >= self.canvas._x - 1:
                self.direction[0] *= -1
            if next_pos[1] <= 0 or next_pos[1] >= self.canvas._y - 1:
                self.direction[1] *= -1
        # recompute next_pos after direction flip
        next_pos = [self.pos[0] + self.direction[0], self.pos[1] + self.direction[1]]  
        
        if not self.canvas.hitsWall(next_pos):
            self.draw(next_pos)
            return True
        return False

        

    def create_scribe(self, name, size, degree=scribes['direction0']):
        
        if name == 'scribe_compass':
            self.direction = degree[:]
            self.pos = scribes['starting_position'][1]
            
            steps = 0
            while steps < size:
                if self.forward():
                    steps += 1

        elif name == 'scribe_square':
            self.direction = scribes['right_direction']
            self.pos = scribes['starting_position'][0]
            self.square(size)
        else:
            print('Unknown scribe type')

    def draw(self,pos):
        self.canvas.setPos(self.pos, self.trail)
        self.pos = pos
        self.canvas.setPos(self.pos, self.mark)
        self.canvas.print()
        time.sleep(0.2)

    def square(self, size):
        i = 0
        while i < size-1:
            self.direction = scribes['right_direction']
            if self.forward():
                i += 1
        i = 0
        while i < size-1:
            self.direction = scribes['down_direction']
            if self.forward():
                i += 1
        i = 0
        while i < size-1:
            self.direction = scribes['left_direction']
            if self.forward():
                i += 1
        i = 0
        while i < size-1:
            self.direction = scribes['up_direction']
            if self.forward():
                i += 1

canvas = Canvas(10, 10)
my_scribe = TerminalScribe(canvas, scribes)

my_scribe.create_scribe('scribe_square', 12)
'''def up(self):
        self.direction = scribes['up_direction']
        self.forward()

    def down(self):
        self.direction = scribes['down_direction']
        self.forward()

    def left(self):
        self.direction = scribes['left_direction']
        self.forward()

    def right(self):
        self.direction = scribes['right_direction']
        self.forward()'''

'''def setDegrees(self, degrees):
        radians = (degrees/180) * math.pi
        self.direction = [math.sin(radians), -math.cos(radians)]'''