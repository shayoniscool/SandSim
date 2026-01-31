import pygame, sys
from simulation import Simulation
pygame.init()

WINDOW_WIDTH= 800
WINDOW_HEIGTH= 600
CELL_SIZE = 5
FPS=120
GREY = (35, 38, 52)

window=pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGTH))
pygame.display.set_caption("Falling Sand")

clock = pygame.time.Clock()
simulation = Simulation(WINDOW_WIDTH,WINDOW_HEIGTH, CELL_SIZE)
simulation.addParticle(0,0)
simulation.addParticle(5,3)
simulation.addParticle(20,10)
simulation.removeParticle(0,0)
while True:
    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    button = pygame.mouse.get_pressed()
    if button[0]:
        pos = pygame.mouse.get_pos()
        simulation.addParticle(pygame.mouse.get_pos()[1]//CELL_SIZE,pygame.mouse.get_pos()[0]//CELL_SIZE)
        # Updating State
    simulation.update()
        #3 Drawing
    window.fill(GREY)
    simulation.draw(window)
    pygame.display.flip()
    clock.tick(FPS)