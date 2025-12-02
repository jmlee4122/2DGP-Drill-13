from pico2d import *

import common
import game_world
import game_framework
import random

class Ball:
    image = None

    def __init__(self, x = None, y = None):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x = x if x else random.randint(100, 1180)
        self.y = y if y else random.randint(100, 924)
        self.screen_x = self.x
        self.screen_y = self.y

    def draw(self):
        self.image.draw(self.screen_x, self.screen_y)
        draw_rectangle(*self.get_bb())

    def update(self):
        self.screen_x = self.x - common.court.window_left
        self.screen_y = self.y - common.court.window_bottom

    def get_bb(self):
        return self.screen_x - 10, self.screen_y - 10, self.screen_x + 10, self.screen_y + 10

    def handle_collision(self, group, other):
        if group == 'boy:ball':
            game_world.remove_object(self)