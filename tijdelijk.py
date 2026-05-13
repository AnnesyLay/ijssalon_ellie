from helper import decoreer;
decoreer("Aanbieding");
def print_aanbieding():
    prijzen = {
        "aardbei": 3,
        "vanille": 4,
        "chocolade": 5
}

    aanbieding = prijzen["aardbei"] * 0.8; 

    reclameTekst = f"Vandaag in de aanbieding: vanille-ijs, 1 liter - slechts € {aanbieding}";

    reclameTekst2 = reclameTekst[:63];

    reclameTekst3 = reclameTekst2.upper();

    reclameTekst4 = reclameTekst3.split();

    for el in reclameTekst4:
        if len(el) >= 5:
            print(el.upper());
        else:
            print(el.lower());
print_aanbieding();