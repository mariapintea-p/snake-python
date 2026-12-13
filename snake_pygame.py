import pygame
sarpe = [[10,10]]
pygame.init()

ecran=pygame.display.set_mode((800,800))
pygame.display.set_caption("Snake")
ruleaza=True

ceas = pygame.time.Clock()
dir_rand = 0
dir_col = 1

import random
rand=random.randint(1,18)
coloana=random.randint(1,18)
mar=[rand, coloana]

while ruleaza:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ruleaza = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                dir_rand = -1
                dir_col = 0
            elif event.key == pygame.K_DOWN:
                dir_rand = 1
                dir_col = 0
            elif event.key == pygame.K_LEFT:
                dir_rand = 0
                dir_col = -1
            elif event.key == pygame.K_RIGHT:
                dir_rand = 0
                dir_col = 1

    rand_cap=sarpe[0][0] + dir_rand
    col_cap=sarpe[0][1] + dir_col
    cap=[rand_cap, col_cap]
    sarpe.insert(0, cap)
    sarpe.pop()

    ecran.fill("black")
    for bucata in sarpe:
        pygame.draw.rect(ecran, "green", (bucata[1]*40, bucata[0]*40, 40, 40))

    pygame.draw.circle(ecran, "red", (mar[1]*40+20, mar[0]*40+20), 20 )

    pygame.display.flip()
    ceas.tick(4)

pygame.quit()
