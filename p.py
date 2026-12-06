import random
rand=random.randint(1,18)
coloana=random.randint(1,18)
mar=[rand, coloana]

sarpe=[[10,10]]
cnt = 0
inaltime=20
latime=20

def tabla():
     for i in range(inaltime):
        for j in range(latime):
             if [i,j] == mar: print('@', end=' ')

             elif [i,j]==sarpe[0]: print('O', end=' ')
             elif [i,j] in sarpe[1:] :print('o', end=' ')
                            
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
    

    if cap==mar:
        cnt += 1
        while mar in sarpe:
            rand=random.randint(1,18)
            coloana=random.randint(1,18)
            mar=[rand, coloana]
    else:sarpe.pop()

    
    if cap[0]==0 or cap[0]==19 or cap[1]==0 or cap[1]==19 or cap in sarpe[1:]: 
        print (f"GAME OVER! Scor final: {cnt}")
        break
