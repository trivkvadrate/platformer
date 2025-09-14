import pygame as pg
import time as t
from settings import *
import map as m
import player as p

class Game:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode(RES)
        self.running = True
        self.level = 1
        self.map = False
        self.player = False
        self.back_ground = False

        self.new_game()
        self.run()

    def new_game(self):
        self.map = m.Map(self)
        self.player = p.Player(self)

    def update(self, dt):
        self.player.update(dt)

    def draw(self, dt):
        pg.display.flip()
        self.map.draw()
        self.player.draw(dt)

    def event_handler(self):
        events = pg.event.get()
        self.player.event_handler(events)
        for event in events:
            if event.type == pg.QUIT or (event.type==pg.KEYDOWN and event.dict['key'] == pg.K_ESCAPE):
                self.running=False

    def run(self):
        tick = t.time()+DELTA_TIME
        p_time=t.time()
        while self.running:
            c_time = t.time()
            if c_time>=tick:
                dt = c_time-p_time
                p_time = c_time
                tick = c_time+DELTA_TIME
                pg.display.set_caption('fps ' + str(round(1/dt)))
                self.event_handler()
                self.update(dt)
                self.draw(dt)

        pg.quit()




Game()
