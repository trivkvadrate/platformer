import pygame as pg
from settings import *

def map_generator(num):
    temp = dict()
    with open(f'maps/{num}.map', 'r') as file:
        for y, line in enumerate(file):
            if y < 16:
                for x, symbol in enumerate(line.split(',')):
                    if symbol != '  ' and symbol != "\n":
                        temp[(x,y)]=symbol[:2]
            else:
                tile = pg.image.load(f'Backgrounds/{line[0]}.png').convert_alpha()
                tile = pg.transform.scale(tile, (TILES, TILES))
    textures = set(temp.values())
    textures = {i:None for i in textures}
    for i in textures:
        txtr = pg.image.load(f'Tiles/Tile_{i}.png').convert_alpha()
        textures[i] = pg.transform.scale(txtr, (TILES, TILES))
    return temp, tile, textures

class Map:
    def __init__(self, game):
        self.game = game
        self.map, self.tile, self.textures = map_generator(self.game.level)

    def draw(self):
        for i in range(HEIGHT//TILES):
            for j in range(WIDTH//TILES):
                self.game.screen.blit(self.tile, (j*TILES, i*TILES))
        for pos,pic in self.map.items():
            x,y=pos
            self.game.screen.blit(self.textures[pic], (x*TILES, y*TILES))