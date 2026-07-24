import pygame


"""
It's mating season and for some unknown reason, your dino prince is the only male on the island
As the princess of the island protect your husband from hands of the other female dinos in the heat

"""

# Basic pygame setup

import pygame

# pygame setup
pygame.init()
myfont = pygame.font.SysFont("monospace", 25)
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Princess Trex")
clock = pygame.time.Clock()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")

    # RENDER YOUR GAME HERE
    label = myfont.render("Some text!", True, "black")
    screen.blit(label, (0, 0))

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()

# Draw two blocks(characters), prince in cage is the NPC and one is the player (dino princess)

