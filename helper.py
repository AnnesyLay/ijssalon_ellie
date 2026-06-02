def decoreer(tekst=""):
    lengte = len(tekst) + 4;
    print();
    print(lengte * "*");
    print(f"* {tekst} *");
    print(lengte * "*");
    print();

def fooi_pp(bedrag: float, personen: int): # Geeft de fooi per persoon terug
    try: # kijkt voor eventuele gekke berekeningen die niet kunnen
        bedrag_pp = round(bedrag / personen, 2) ; # bedrag per persoon afgerond op 2 decimalen
    except: # geeft ?? als de berekening niet kon
        bedrag_pp = "??"
    return f"Het bedrag per persoon is {bedrag_pp} euro";

def onderstreep(tekst: str = ""): # geeft een lijst met tekst op index 0 en decoratie '=' met de lengte van de tekst op index 1
    uit = [];
    uit.append(tekst);
    
    decoratie = len(tekst) * "=";
    uit.insert(1, decoratie);

    return uit

def som(inkomsten: dict):
    if not isinstance(inkomsten, dict) :
        return "Geef een dictonary als invoer"

    inkomsten_waardes = inkomsten.items()
    totaal_inkomsten = 0; 

    for k, v in inkomsten_waardes: # voor iedere value in de dict wordt toaal_inkomsten opgeteld, de key blijft leeg
        totaal_inkomsten += v; # totaal_inkomsten = totaal_inkomsten + v (value from dict) maar dan korter
    
    return float(totaal_inkomsten)
