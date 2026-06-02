# from helper import onderstreep

def presenteer(invoer_dict: dict, totaal: float): # geeft een overzicht dict met totaal voorraad terug
    mijn_dict = invoer_dict.items();
    totaal_voorraad = totaal;
    
    for k,v in mijn_dict: # geeft een overzicht van de keys en values van de dict met opmaak
        print(k, ":", v, "euro");
    
    print(len("mijn_dict") * "=") # print decoratie '=' met de lengte van het aantal karakters van de variabel
    
    return f"totaal : {totaal_voorraad} euro"
