import random
rand=random.randint(1,18)
coloana=random.randint(1,18)
mar=[rand, coloana]

sarpe=[[10,10]]

inaltime=20
latime=20

def tabla():
    for i in range(inaltime):
        for j in range(latime):
            if [i,j] == mar: print('@', end=' ')

            elif [i,j] in sarpe: print('O', end=' ')
                        
            elif i == 0 or i == 19 or j == 0 or j == 19:
                print('*', end=' ')
            else: print(' ', end=' ')
        print()
        

tabla()