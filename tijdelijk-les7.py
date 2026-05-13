# Alle prijzen die in de winkel worden gebruikt, worden hier gedefinieerd.
# Op deze manier kunnen we gemakkelijk de prijzen aanpassen zonder dat we door de hele code hoeven te gaan.
# Dit doen we met een dictionary, waarbij de sleutel de naam van het product is en de waarde de prijs is.

# opdracht 1.2
# Prijzen van de verschillende smaken ijs in een dictionary
prijzen = {
    "aardbei": 3,
    "vanille": 4,
    "chocolade": 5
}

# opdracht 1.3
aanbieding = prijzen["aardbei"] * 0.8; 

# opdracht 1.4
reclameTekst = f"Vandaag in de aanbieding: vanille-ijs, 1 liter - slechts € {aanbieding}";
print(reclameTekst);

# opdracht 1.5
# oplossing 1 - voor het afronden van de prijs op 2 decimalen
# Opzoeken van de index van het €-teken in de reclameTekst, de rest tel ik zelf vanaf die index op.
print(reclameTekst.index("€"));
reclameTekst2 = reclameTekst[:63];
print(reclameTekst2);

# oplossing 2 - voor het afronden van de prijs op 2 decimalen
reclameTekstFix2 = f"Vandaag in de aanbieding: vanille-ijs, 1 liter - slechts € {aanbieding:.2f}";
print(reclameTekstFix2);

# opdracht 1.6
# Maakt de huidige ReclameTekst2 allemaal in hoofdletters voor het sportvliegtuigje. 
reclameTekst3 = reclameTekst2.upper();
print(reclameTekst3);

# opdracht 1.7
# Maak een lijst van de ReclameTekst2 zodat de drukker van het spandoek de tekst makkelijker kan drukken.
reclameTekst4 = reclameTekst3.split();
print(reclameTekst4);

# opdracht 1.8
# Maak van de ReclameTekst4 een lijst van woorden onder elkaar. 
for el in reclameTekst4:
    print(el);

# opdracht 1.9
# Maak de ReclameTekst4 weer kleine letters.
for el in reclameTekst4:
    print(el.lower());

# opdracht 1.10
# Maak alleen de elementen die vijf of meer karakters hebben in hoofdletters, bij 4 of minder in kleine letters.
for el in reclameTekst4:
    if len(el) >= 5:
        print(el.upper());
    else:
        print(el.lower());




