import random
target0 = [[0,0,0],[0,0,0],[0,0,0]]
visuell_lista0 = [["W", "W", "W"],["W", "W", "W"],["W", "W", "W"]]

target1 = [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
visuell_lista1 = [["W", "W", "W", "W", "W"],["W", "W", "W", "W", "W"],["W", "W", "W", "W", "W"]]

target2 = [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
visuell_lista2 = [["W", "W", "W", "W", "W"],["W", "W", "W", "W", "W"],["W", "W", "W", "W", "W"],["W", "W", "W", "W", "W"],["W", "W", "W", "W", "W"]]
def måltavla0():     #Funktion för att generera botens måltavla

    
    x = random.randrange(0,3)
    y = random.randrange(0,3)

    for i, inuti in enumerate(target0):  
        if i == y:      
            inuti[x] = 1

    print(target0)
    skjuta0()

def skjuta0():       #Funktion för att skjuta mot bot
    counter = 0
    while counter == 0:
        print(*visuell_lista0, sep="\n")
        x = int(input("Vart vill du skjuta? (x- nivån, 0-2)? "))
        y = int(input("Vart vill du skjuta? (y- nivån, 0-2)? "))

        for i, inuti in enumerate(target0):  #Skott och träff
            if i == y:
                if inuti[x] == 1:
                    counter += 1
                    for c, visuell_inuti in enumerate(visuell_lista0):   #visuealisering
                        if c == y:
                            visuell_inuti[x] = "x"
                    print("Träff")
                    print(*visuell_lista0, sep="\n")

                    break                
                elif inuti[x] != 1:
                    inuti[x] = -1             
                    for c, visuell_inuti in enumerate(visuell_lista0):   #visualisering
                        if c == y:
                            visuell_inuti[x] = "m"
                    break

def måltavla1():     #Funktion för att generera botens måltavla

    
    x = random.randrange(0,5)
    y = random.randrange(0,3)

    for i, inuti in enumerate(target1):  
        if i == y:      
            inuti[x] = 1

    print(target1)
    skjuta1()

def skjuta1():       #Funktion för att skjuta mot bot
    counter = 0
    while counter == 0:
        print(*visuell_lista1, sep="\n")
        x = int(input("Vart vill du skjuta? (x- nivån, 0-4)? "))
        y = int(input("Vart vill du skjuta? (y- nivån, 0-2)? "))

        for i, inuti in enumerate(target1):  #Skott och träff
            if i == y:
                if inuti[x] == 1:
                    counter += 1
                    for c, visuell_inuti in enumerate(visuell_lista1):   #visuealisering
                        if c == y:
                            visuell_inuti[x] = "x"
                    print("Träff")
                    print(*visuell_lista1, sep="\n")

                    break                
                elif inuti[x] != 1:
                    inuti[x] = -1             
                    for c, visuell_inuti in enumerate(visuell_lista1):   #visualisering
                        if c == y:
                            visuell_inuti[x] = "m"
                    break

def måltavla2():     #Funktion för att generera botens måltavla

    
    x = random.randrange(0,3)
    y = random.randrange(0,3)

    for i, inuti in enumerate(target2):  
        if i == y:      
            inuti[x] = 1

    print(target2)
    skjuta2()

def skjuta2():       #Funktion för att skjuta mot bot
    counter = 0
    while counter == 0:
        print(*visuell_lista2, sep="\n")
        x = int(input("Vart vill du skjuta? (x- nivån, 0-2)? "))
        y = int(input("Vart vill du skjuta? (y- nivån, 0-2)? "))

        for i, inuti in enumerate(target2):  #Skott och träff
            if i == y:
                if inuti[x] == 1:
                    counter += 1
                    for c, visuell_inuti in enumerate(visuell_lista2):   #visuealisering
                        if c == y:
                            visuell_inuti[x] = "x"
                    print("Träff")
                    print(*visuell_lista2, sep="\n")

                    break                
                elif inuti[x] != 1:
                    inuti[x] = -1             
                    for c, visuell_inuti in enumerate(visuell_lista2):   #visualisering
                        if c == y:
                            visuell_inuti[x] = "m"
                    break


def start():
    bootup = input("Tryck någon knapp för att starta spelet (q för att avsluta): ").lower()
    if bootup == "q":
        print("Tack för att du har spelat! ")
    else:   
        inställningar()
        
                
def inställningar():
    settings = input("""Vilken storlek vill du ha på spelbrädet? 
        Tryck 0 för 3 x 3
        Tryck 1 för 3 x 5
        Tryck 2 för 5 x 5 """)
    co = 0    
    while co ==0:    
        if settings == "0":
            co+=1
            måltavla0()
        elif settings =="1":
           co+=1
           måltavla1()
        elif settings =="2":
            co += 1
            måltavla2()
        else:
            print("Du kan inte skriva det.")
            settings = input("""Vilken storlek vill du ha på spelbrädet? 
        Tryck 0 för 3 x 3
        Tryck 1 för 3 x 5
        Tryck 2 för 5 x 5 """)


            
            
        

start()
