import pygame as pg
from settings import *

class Static:
    def __init__(self):
        self.x ,self.y ,self.width,self.height = 0,0,0,0
        self.textures = dict()

    def generate(self, textures):

