import random
rand=random.randint(1,18)
coloana=random.randint(1,18)
mar=[rand, coloana]

mar2=[rand, coloana]

sarpe=[[10,10]]
obstacole = [[4,4], [4,5], [4,6], [4,15], [5,15], [6,15], [13,4], [14,4], [15,4], [15,14], [15,15], [15,16]]
while mar in sarpe or mar in obstacole:
    rand=random.randint(1,18)
    coloana=random.randint(1,18)
    mar=[rand, coloana]
cnt = 0
inaltime=20
latime=20

def tabla():
     for i in range(inaltime):
        for j in range(latime):
             if [i,j] == mar: print('@', end=' ')
             if [i,j] == mar2: print('$', end=' ')

             elif [i,j]==sarpe[0]: print('O', end=' ')
             elif [i,j] in sarpe[1:] :print('o', end=' ')
             elif [i,j] in obstacole: print('#', end=' ')
                            
             elif i == 0 or i == 19 or j == 0 or j == 19:
                print('*', end=' ')
             else: print(' ', end=' ')
        print()
        
while True:
    print(f"Scor: {cnt}")
    tabla()
    rand_cap=sarpe[0][0]
    col_cap=sarpe[0][1]

    tasta=input('Introduceti directia (w,a,s,d): ')
    if tasta=='w' or tasta=='W': rand_cap=rand_cap-1
    elif tasta=='s' or tasta=='S': rand_cap=rand_cap+1
    elif tasta=='a' or tasta=='A': col_cap=col_cap-1
    elif tasta=='d' or tasta=='D': col_cap=col_cap+1
    elif tasta=='q' or tasta=='Q':
        print(f"Ai ieşit din joc. Scor final: {cnt}")
        break
    else:continue


    cap=[rand_cap, col_cap]
    sarpe.insert(0, cap) 
    sarpe.pop()

    if cap==mar:
        cnt += 1
        while mar in sarpe or mar in obstacole:
            rand=random.randint(1,18)
            coloana=random.randint(1,18)
            mar=[rand, coloana]
    else:sarpe.pop()

    
    if cap[0]==0 or cap[0]==19 or cap[1]==0 or cap[1]==19 or cap in sarpe[1:] or cap in obstacole:
        print (f"GAME OVER! Scor final: {cnt}")
        break
