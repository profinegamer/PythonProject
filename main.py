import sys

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("another test run")


grun = True
while grun:

    if grun == True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

