from threading import Thread
from math import *
import socket,json
import pygame as pg
import numpy as np
import random as rnd
PI2 = 3.141592*2/3
W = 64
H = 2*W

x=0

pg.init()
screen = pg.display.set_mode((W,H),pg.FULLSCREEN | pg.SCALED,16)
pg.display.set_caption("Hello World")
p = pg.Surface((3,3))

FPS = 60
clock = pg.time.Clock()
t=0

def colo3(c):
    lp=0
    for ii in (0,31,63,95,127,159,191,223,255,999):
        if c>ii:
            lp=ii
        if c<ii:
            return lp
def colo2(c):
    lp=0
    for ii in (0,63,127,191,255,999):
        if c>ii:
            lp=ii
        if c<ii:
            return lp

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
    
    
    
    t = pg.time.get_ticks()
    screen.fill((0,0,0))
    for i in range(0,256):
        r=colo2((i<<6)%256)
        g=colo3((i<<3)%256)
        b=colo3((i)%256) #3bits
        if(True):
            p.fill((r,g,b))
            screen.blit(p,((i%16)*4,(i//16)*4))
    
    pg.display.update()
    clock.tick(FPS)

    