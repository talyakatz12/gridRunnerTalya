import pygame
from game.grid_runner_game import GridRunnerGame

game = GridRunnerGame(render=True)

running = True
while running:
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            running = False

        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_LEFT:
                game.move(0)
            elif ev.key == pygame.K_RIGHT:
                game.move(1)
            elif ev.key == pygame.K_UP:
                game.move(2)
            elif ev.key == pygame.K_DOWN:
                game.move(3)
            elif ev.key == pygame.K_r:
                game.reset()

    game.render()
