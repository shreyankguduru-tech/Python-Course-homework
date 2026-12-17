import pygame
import random



pygame.init()
screen = pygame.display.set_mode((600, 400))
CHANGE_COLOR = pygame.USEREVENT + 1






red = pygame.Color("red")
blue = pygame.Color("blue")
black = pygame.Color("black")

colors = [red, blue, black]

sprite1 = pygame.Rect(150, 150, 100, 100)
sprite2 = pygame.Rect(350, 150, 100, 100)
color1 = red
color2 = blue
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                pygame.event.post(pygame.event.Event(CHANGE_COLOR))
        if event.type == CHANGE_COLOR:
            color1 = random.choice(colors)
            color2 = random.choice(colors)


            




    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)

    pygame.display.flip()
pygame.quit()
