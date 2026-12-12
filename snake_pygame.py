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
        rand_cap=sarpe[0][0]
        col_cap=sarpe[0][1] + 1
        cap=[rand_cap, col_cap]
        sarpe.insert(0, cap)
        sarpe.pop()

    ecran.fill("purple")
    for bucata in sarpe:
        pygame.draw.rect(ecran, "green", (bucata[1]*40, bucata[0]*40, 40, 40))
    pygame.display.flip()
    ceas.tick(8)

pygame.quit()
