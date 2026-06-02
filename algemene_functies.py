def mijn_functie1(invoer1): #geeft de invoer1 tot de macht 2 terug
    return pow(invoer1, 2); 
print(mijn_functie1(2));
print(mijn_functie1(4));
print(mijn_functie1(10));
print(mijn_functie1(12));


def mijn_functie2(invoer1, invoer2): # voert wiskundige berekeningen uit met twee meegegeven argumenten
    uitvoer_lijst = [];
    uitvoer_lijst.append(invoer1+invoer2);
    uitvoer_lijst.append(invoer1-invoer2);
    uitvoer_lijst.append(invoer1*invoer2);
    uitvoer_lijst.append(invoer1/invoer2);
    return uitvoer_lijst;
print(mijn_functie2(12.3, 2.7));
print(mijn_functie2(12.2, 1.8));
print(mijn_functie2(10.5, 5));
print(mijn_functie2(100.20, 19.8));