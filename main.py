import pygame
pygame.init()

window = pygame.display.set_mode((640,480))
pygame.display.set_caption("My first game")
font = pygame.font.SysFont(None, 50)


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    window.fill((0,0,0))
    surface = font.render("My cool game", True, (123, 32, 123))
    window.blit(surface, (250, 150))

    text_surface = font.render("Game", True, (0, 0, 0))
    pygame.draw.rect(window, (0, 125, 255), pygame.Rect(270,210,90,60))
    pygame.display.flip()
pygame.quit()