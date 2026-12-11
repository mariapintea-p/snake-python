import pygame
pygame.init()

ecran=pygame.display.set_mode((800,800))
pygame.display.set_caption("Snake")
ruleaza=True

while ruleaza:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            ruleaza=False

    ecran.fill("purple")

pygame.quit()
