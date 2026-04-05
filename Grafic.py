import pygame
pygame.init()

pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mi juego")

ejecutando = True

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    pantalla.fill((0, 0, 0))  # limpiar pantalla (negro)

    pygame.display.flip()  # actualizar pantalla

pygame.quit()
