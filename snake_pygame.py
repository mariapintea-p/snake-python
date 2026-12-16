import pygame
sarpe = [[10,10]]
pygame.init()

ecran=pygame.display.set_mode((800,800))
pygame.display.set_caption("Snake")
ruleaza=True
game_over=False

ceas = pygame.time.Clock()
dir_rand = 0
dir_col = 0

import random
rand=random.randint(1,18)
coloana=random.randint(1,18)
mar=[rand, coloana]

font=pygame.font.SysFont(None, 50)
cnt = 0
viteza = 3

obstacole = [[4,4], [4,5], [4,6], [4,15], [5,15], [6,15], [13,4], [14,4], [15,4], [15,14], [15,15], [15,16]]



while mar in sarpe or mar in obstacole:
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

    if not game_over:
        rand_cap=sarpe[0][0] + dir_rand
        col_cap=sarpe[0][1] + dir_col
        cap=[rand_cap, col_cap]
        sarpe.insert(0, cap)

        if cap==mar:
            cnt += 1
            viteza += 1

        
            while mar in sarpe or mar in obstacole:
                        rand=random.randint(1,18)
                        coloana=random.randint(1,18)
                        mar=[rand, coloana]

            obstacole2=[random.randint(1,18), random.randint(1,18)]
            while obstacole2 in sarpe or obstacole2 in obstacole or obstacole==mar:
                obstacole2=[random.randint(1,18), random.randint(1,18)]
            obstacole.append(obstacole2)

            
            
        else:sarpe.pop()

    

    ecran.fill("black")
    scor=font.render(f"Scor: {cnt}", True, "white")
    ecran.blit(scor, (10,10))

    pygame.draw.rect(ecran, "darkgreen", (sarpe[0][1]*40, sarpe[0][0]*40, 40, 40))
    for bucata in sarpe[1:]:
        pygame.draw.rect(ecran, "darkgreen", (bucata[1]*40+2, bucata[0]*40+2, 35, 35))
    pygame.draw.circle(ecran, "darkred", (mar[1]*40+20, mar[0]*40+20), 20 )
    for obs in obstacole:
        pygame.draw.rect(ecran, "white", (obs[1]*40+5, obs[0]*40+5, 30, 30))
    #pygame.draw.rect(ecran, "white", (obstacole2[1]*40+5, obstacole2[0]*40+5, 30, 30))


    if cap[0]<0 or cap[0]>19 or cap[1]<0 or cap[1]>19 or cap in obstacole:
        game_over=True
    if cap in sarpe[1:]:
        game_over=True
    if game_over:
        ecran.fill("black")
        text=font.render(f"GAME OVER", True, "white")
        text2=font.render(f"Scor final: {cnt}", True, "white")
        ecran.blit(text, (300, 300))
        ecran.blit(text2, (300,400))

    pygame.display.flip()
    ceas.tick(viteza)

pygame.quit()
