import pygame
sarpe = [[10,10]]
pygame.init()

ecran=pygame.display.set_mode((800,800))
pygame.display.set_caption("Snake")
ruleaza=True

ceas = pygame.time.Clock()
while ruleaza:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            ruleaza=False

    ecran.fill("purple")
    pygame.draw.rect(ecran, "green", (sarpe[0][1]*40, sarpe[0][0]*40, 40, 40))
    pygame.display.flip()
    ceas.tick(60)

pygame.quit()
