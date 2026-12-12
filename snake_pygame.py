import pygame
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
    pygame.display.flip()
    ceas.tick(60)

pygame.quit()
