from algemene_functies import mijn_functie2

def aanbieding_1(smaak: str, prijs: float, korting: float):
    kortings_prijs = prijs * (1 - korting); # korting is omgezet naar decimalen
    aanbieding = f"Vandaag in de aanbieding: emmertje ijs (1 liter) in de smaak {smaak}, van {prijs} euro voor {kortings_prijs} euro.";

    return aanbieding;
print(aanbieding_1("aardbei", 4, 0.1));

inkomsten = [220, 430, 125, 160, 205, 90, 345]; #test waarde voor de opdracht
def inkomsten_totaal(inkomsten: int, btw: float):
    totaal = 0;
    # telt al de items in de lijst bij elkaar op en geeft de totaal som van de lijst
    for item in inkomsten:
        totaal = totaal + item;
    
    # rekent de btw uit over het totaal van inkomsten lijst
    bedrag = totaal / 100 * btw;

    totaal_inkomsten = f"Het totaal van alle inkomsten van deze week is {totaal} euro, waarover {bedrag} euro btw betaald dient te worden.";
    return totaal_inkomsten;
print(inkomsten_totaal(inkomsten, 21)); 
      
mijn_lijst = [220, 430, 125, 160, 205, 90, 345]; #test waarde voor de opdracht
def laag_en_hoog(mijn_lijst):
    # interne functie in Python die de laagste waarde teruggeeft
    mijn_lijst_laag = min(mijn_lijst);
    # interne functie in Python die de hoogste waarde teruggeeft
    mijn_lijst_hoog = max(mijn_lijst);

    laag_en_hoog = [mijn_lijst_hoog] + [mijn_lijst_laag];
    return laag_en_hoog;
print(laag_en_hoog(mijn_lijst));

mijn_lijst = [220, 430, 125, 160, 205, 90, 345]; #test waarde voor de opdracht
def gemiddelde(mijn_lijst):
    totaal = 0;
    # telt al de items in de lijst bij elkaar op en geeft de totaal som van de lijst
    for i in mijn_lijst:
        totaal = totaal + i;
    print(totaal); #laat totaal som van de lijst zien op beeld

    '''Vraagt de lengte van de lijst op en geeft het terug in een getal.
    Op deze manier kan de gemiddelde van de getallen in de lijst worden berekend.
    '''
    lengte_lijst = len(mijn_lijst); #Vraagt de lengte van de lijst op en geeft het terug in een getal.
    print(lengte_lijst);

    # geeft de gemiddelde van de lijst terug met de round functie om af te ronden naar een een heel getal
    gemiddelde_bedrag_lijst = round(totaal / lengte_lijst);

    gemiddelde = f"De gemiddelde inkomsten deze week zijn {gemiddelde_bedrag_lijst} euro."
    return gemiddelde;
print(gemiddelde(mijn_lijst));

invoer_lijst = [10,3,5,9,2,5,7]; #test waarde voor de opdracht
def meervoudig(invoer_lijst: list):
    meervoudig_laag_en_hoog = laag_en_hoog(invoer_lijst); # geeft de laagste en de hoogste waarde terug van een lijst

    return meervoudig_laag_en_hoog;
print(meervoudig(invoer_lijst));

# invoer_lijst2 = [500, 100, 20, 3, 5000]; #test waarde voor de opdracht
# Deze functie geeft een combinatie terug van een laagste en hoogste waarde van een korte lijst.
def combinatie(invoer_lijst2: list):
    korte_lijst = laag_en_hoog(invoer_lijst2);

    return korte_lijst;
# print(combinatie(invoer_lijst2)); # test of de fucntie werkt

