inaltime = 20
latime = 20

def tabla():
    for i in range(inaltime):
        for j in range(latime):
            if i == 0 or i == 19 or j == 0 or j == 19:
                print('*', end=' ')
            else: print(' ', end=' ')
        print()
        

tabla()