import random

if int(input("Vill du spela spel 1 eller spel 2? ")) == 1:
    print("Du valde spel 1")

    nummer = random.randint(1, 200)  # slumpmässigt numemr mellan 1 - 200
    guesses = []               # här är en lista som kommer sammla alla spelarens gissningar      
    attempts = 0               # lägger på 1 till attempts       

    while attempts < 10:             
        try:
            du = int(input(f"Gissa nummret mellan 1 och 200, du har {10 - attempts} försök\n"))
        except ValueError:    # om användaren inte matar in ett nummer
            print("Vänligen mata in ett giltigt nummer.")
            continue          #Den fortsätter efter att ha fått ett giltigt nummer

        guesses.append(du)

        if du < nummer:
            print("För lågt!")
            attempts += 1
        elif du > nummer:
            print("För högt!")
            attempts += 1
        else:
            print(f"Du gissade rätt! {nummer} var det rätta numret")
            print(f"du gissade rätt på {attempts} försök")
            print(f"Dina gissningar: {guesses}")
            break
    else:
        print(f"Du har slut på försök det rätta numret var {nummer}")

else:
    print("Du valde spel 2")
    
    mina_lista = []

    for i in range(7):  # Gör 7 random nummer
        mina_tal = random.randint(1, 50) 
        mina_lista.append(mina_tal)  #Lägger dessa nummer i listan
    
    spelarens_lista = []

    for i in range (7):
        while True:
            try:
                tal = int(input(f"Mata in ett tal mellan 1 och 50 ({7 - i} kvar):"))
                if 1 <= tal <= 50 and tal not in spelarens_lista:
                    break
                elif tal in spelarens_lista:
                    print("Talet finns redan i listan.")
                else:
                    print("Talet måste vara mellan 1 och 50.")
            except ValueError:
                print("Vänligen mata in ett giltigt nummer.")

        spelarens_lista.append(tal)

    
    
    
    print(f"\nDina gissningar: {sorted(spelarens_lista)}")

    print(f"Slumpmässiga tal: {sorted(mina_lista)}\n")

    rätta_tal = sorted(list(set(spelarens_lista).intersection(set(mina_lista)))) #vissar rätta gissade tal  i en sorterad lista

    print(f"Korrekt gissade tal: {rätta_tal}")

    print(f"Antal korrekt gissade tal: {len(rätta_tal)}")




