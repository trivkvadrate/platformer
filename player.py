import pygame as pg
from settings import *
import time as t
import os

def skin_generator():
    result=dict()
    result_2 = dict()
    for filename in os.listdir('character'):
        temp_pic = pg.image.load(f'character/{filename}').convert_alpha()
        filename = filename[:-4]
        prop = temp_pic.get_height()
        proportion = round(temp_pic.get_width()/prop)
        result[filename] = []
        result_2[filename] = []

        for x in range(proportion):
            pic = temp_pic.subsurface((x*prop, 0, prop, prop))
            result[filename].append(pg.transform.scale(pic, (TILES ,TILES)))
            pic = pg.transform.flip(pic, flip_x=True, flip_y=False)
            result_2[filename].append(pg.transform.scale(pic, (TILES ,TILES)))




    return result, result_2


def coords(x, y):
    return int(x), int(y)

class Player:
    def __init__(self, game):
        self.game = game
        self.platforms = self.game.map.map
        self.x = 2
        self.y=2
        self.dx=0
        self.dy=0
        self._left, self._right, self._top, self._bottom = 0,0,0,0
        self.l_direction=0
        self.r_direction=0
        self.jump=0
        self.jump_cooldown=0
        self.strife_cooldown=0
        self.strife_activator=[True, t.time()]
        self.skin_right, self.skin_left = skin_generator()
        self.d = 0
        self.pic_i=0
        self.regime = 'Idle'
        self.timer = 0
        self.skin = self.skin_right

    @property
    def coords(self):
        return int(self.x), int(self.y)

    @property
    def top(self):
        self._top=self.y-HALF_PLAYER_HEIGHT
        return self._top

    @top.setter
    def top(self, num):
        self.y=num-HALF_PLAYER_HEIGHT
        self._top=num

    @property
    def bottom(self):
        self._bottom = self.y + HALF_PLAYER_HEIGHT
        return self._bottom

    @bottom.setter
    def bottom(self, num):
        self.y=num+HALF_PLAYER_HEIGHT
        self._bottom=num

    @property
    def left(self):
        self._left = self.x - HALF_PLAYER_WIDTH
        return self._left

    @left.setter
    def left(self, num):
        self.x=num+HALF_PLAYER_WIDTH
        self._left=num

    @property
    def right(self):
        self._right = self.x + HALF_PLAYER_WIDTH
        return self._right

    @right.setter
    def right(self, num):
        self.x =num-HALF_PLAYER_WIDTH
        self._right = num


    def horizontal(self, direction, dt):
        print(self.jump)
        if not direction or (direction * self.dx < 0) or (abs(self.dx) > SPEED):
            if abs(self.dx) > 0.05:
                self.dx *= FRICTION
            else:
                self.dx = 0
                if not self.jump:
                    self.regime='Idle'
        else:
            self.dx += direction * dt * ACCEL





        self.x += self.dx*dt*ACCEL
        if self.collision():
            if self.dx<0:
                self.left= int(self.left)+1.0001

            else:
                self.right = int(self.right)-0.0001
            self.dx = 0

    def collision(self):
        for x in [self.left, self.right]:
            for y in [self.top, self.bottom, self.y]:
                if coords(x,y) in self.platforms:
                    return True
        return False


    def vertical(self, dt):
        prev_y = self.y
        self.dy += GRAVITY*dt
        self.y += self.dy
        print(self.dy)
        if self.dy > 0.03:
            self.jump=1
            self.regime = 'Fall'
        if self.collision():
            if self.dy>0:
                self.jump = 0
                self.regime = 'Idle'
            self.dy=0
            self.y=prev_y







    def update(self, dt):
        self.horizontal(self.l_direction + self.r_direction, dt)
        self.vertical(dt)
        if not self.strife_activator[0]:
            self.strife_activator[0] = t.time()>self.strife_activator[1]

        #print(self.x, self.left, self.right, self.bottom, self.top)



    def event_handler(self, events):
        for event in events:
            if event.type == pg.KEYDOWN:
                self.on_key_press(event.dict['key'])
            if event.type == pg.KEYUP:
                self.on_key_release(event.dict['key'])

    def on_key_press(self, key):
        if key == pg.K_LEFT:
            self.l_direction = -1
            if t.time()<self.strife_cooldown and self.strife_activator[0]:
                self.strife_activator[0]=False
                self.strife_activator[1] = t.time()+0.6
                self.dx=-9
            self.strife_cooldown=t.time()+0.2
        if key == pg.K_RIGHT:
            self.r_direction = 1
            if t.time()<self.strife_cooldown and self.strife_activator[0]:
                self.strife_activator[0]=False
                self.strife_activator[1] = t.time()+0.6
                self.dx=9
            self.strife_cooldown=t.time()+0.2
        if key == pg.K_SPACE and t.time()<self.jump_cooldown:
            self.dy -=0.2
            self.jump_cooldown=0
            self.regime = 'Double_Jump'
        if key == pg.K_SPACE and not self.jump:
            self.jump = 1
            self.regime = 'Jump'
            self.dy = -0.12
            self.jump_cooldown=t.time()+0.5


    def on_key_release(self, key):
        if key == pg.K_LEFT:
            self.l_direction = 0
        if key == pg.K_RIGHT:
            self.r_direction = 0


    def draw(self, dt):
        '''
        pg.draw.line(self.game.screen, 'red', (self.x*TILES, self.y*TILES), (self.x*TILES, self.bottom*TILES), width=5)
        pg.draw.line(self.game.screen, 'red', (self.x*TILES, self.y*TILES), (self.x*TILES, self.top*TILES), width=5)
        pg.draw.line(self.game.screen, 'red', (self.x*TILES, self.y*TILES), (self.left*TILES, self.y*TILES), width=5)
        pg.draw.line(self.game.screen, 'red', (self.x*TILES, self.y*TILES), (self.right*TILES, self.y*TILES), width=5)
        '''
        #pg.draw.rect(self.game.screen, 'yellow', (self.left*TILES, self.top*TILES, PLAYER_WIDTH*TILES, PLAYER_HEIGHT*TILES))
        d = self.l_direction+self.r_direction
        if d==-1:
            self.skin = self.skin_left
        if d==1:
            self.skin = self.skin_right
        if not self.jump and abs(self.dx) > 0:
            self.regime = "Run"

        if self.pic_i>=len(self.skin[self.regime]):
            self.pic_i=0
        self.game.screen.blit(self.skin[self.regime][self.pic_i], ((self.left-HALF_PLAYER_WIDTH)*TILES, self.top*TILES))
        self.timer += dt
        if self.timer >= ANIMATION_SPEED:
            self.timer = 0
            self.pic_i += 1



