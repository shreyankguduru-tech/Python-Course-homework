import pygame 
import random

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Custom Event")

sprite1 = pygame.Rect(100, 150, 80, 80)
sprite2 = pygame.Rect(400, 150, 80, 80)

color1 = (255, 0, 0)
color2 = (0, 0, 255)

changeColor = pygame.USEREVENT + 1
pygame.time.set_timer(changeColor, 1000)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == changeColor:
            color1 = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            color2 = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    screen.fill((255, 255, 255))

    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)

    pygame.display.update()

pygame.quit()