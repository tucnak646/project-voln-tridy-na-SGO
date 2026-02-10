
from datetime import datetime

# Create a datetime object
date = datetime(datetime.now().year, datetime.now().month, datetime.now().day)

# Get the ISO calendar representation
iso_calendar = date.isocalendar()

# Extract the week number
week_number = iso_calendar[1]


sudá = False
if week_number % 2 == 0:
    sudá = True

sudá = not(sudá)


def načtení_hodin_sudá_lichá(text, den, výsledek, hodina, kolikrát_ciklus):
    pocet_mezer = text[2].count(" ")
    počet = 0
    půlená_hodina = 0

    # je to pouze jedna půlka třídy
    if pocet_mezer == 1:
        text_sudá = text[0:6]
        for i in text[0:6]:
            text.remove(i)


        # je to sudý týden a je to v sudém týdnu
        if text_sudá[0].count("S ") == 1 and sudá == True:
            while počet != 1:
                if text_sudá[0].count(")") == 0:
                    text_sudá.pop(0)
                #obsahuje třídu
                else:
                    

                    # společná hodina
                    # zjistí jesli je třída na nové nebo staré budově kvůli délce txt
                    if text_sudá[0].count("(D") == 1:
                        třída = text_sudá[0][-5 : -1]
                    else:
                        třída = text_sudá[0][-4 : -1]
                    výsledek[den][hodina].append(třída)
                    kolikrát_ciklus += 1

                    # odstranění hodiny dané
                    text_sudá.pop(0)
                    počet = 1

        # je to sudý týden ale je to v lichém týdnu
        else:
            for i in text_sudá[0:3]:
               text_sudá.remove(i)
        
        #lichá půlka lichý týden
        if text_sudá[0].count("L ") == 1 and sudá == False:
            while počet != 1:
                if text_sudá[0].count(")") == 0:
                    text_sudá.pop(0)
                #obsahuje třídu
                else:
                    

                    # společná hodina

                    if text_sudá[0].count("(D") == 1:
                        třída = text_sudá[0][-5 : -1]    
                    else:
                        třída = text_sudá[0][-4 : -1]
                    výsledek[den][hodina].append(třída)
                    kolikrát_ciklus += 1

                    # odstranění hodiny dané
                    text_sudá.pop(0)
                    počet = 1

        # je to sudý týden ale je to v lichém týdnu
        else:
            for i in text_sudá[0:3]:
               text_sudá.remove(i)
        
        
        #obě půlky mají tu hodinu
    else :
        text_sudá = text[0:8]
        for i in text[0:8]:
            text.remove(i)
       

        if text_sudá[0].count("S ") == 1 and sudá == True:
            while počet != 1:
                if text_sudá[0].count(")") == 0:
                    text_sudá.pop(0)
                #neobsahuje
                if půlená_hodina == 0:
                        
                    if text_sudá[0].count("(D") == 1:
                        třída = text_sudá[0][-5 : -1]    
                    else:
                        třída = text_sudá[0][-4 : -1]
                    výsledek[den][hodina].append(třída)
                    půlená_hodina = 1
                    
                    # druhá část půlená hodina
                else:
                    if text_sudá[0].count("(D") == 1:
                        třída = text_sudá[0][-5 : -1]    
                    else:
                        třída = text_sudá[0][-4 : -1]
                    výsledek[den][hodina].append(třída)
                    půlená_hodina = 0
                    kolikrát_ciklus += 1
                    počet = 1
                    
                        # odstranění hodiny dané
                text_sudá.pop(0)

        # je to lichý týden ale je to v sudém týdnu
        elif text_sudá[0].count("S ") == 1:
            for i in text_sudá[0:4]:
                text_sudá.remove(i)
        
        # je to lichý týden a je to v lichém týdnu
        if text_sudá[0].count("L ") == 1 and sudá == False:
            while počet != 1:
                if text_sudá[0].count(")") == 0:
                    text_sudá.pop(0)
                #neobsahuje
                if půlená_hodina == 0:

                    if text_sudá[0].count("(D") == 1:
                        třída = text_sudá[0][-5 : -1]    
                    else:
                        třída = text_sudá[0][-4 : -1]
                        výsledek[den][hodina].append(třída)
                        půlená_hodina = 1
                    
                    
                    # druhá část půlená hodina
                else:
                    if text_sudá[0].count("(D") == 1:
                        třída = text_sudá[0][-5 : -1]    
                    else:
                        třída = text_sudá[0][-4 : -1]
                    výsledek[den][hodina].append(třída)
                    půlená_hodina = 0
                    kolikrát_ciklus += 1
                    počet = 1
                    
                        # odstranění hodiny dané
                text_sudá.pop(0)

        # je to lichý týden ale je to v sudém týdnu
        elif text_sudá[0].count("L ") == 1:
            for i in text_sudá[0:4]:
                text_sudá.remove(i)

        
    return kolikrát_ciklus

def načtení_hodin(pocet_hodin ,text, den, výsledek, hodina, kolikrát_ciklus):
    počet = 0
    while kolikrát_ciklus < pocet_hodin[0]:
        půlená_hodina = 0
        počet = 0
        if text[0].count("L ") + text[0].count("S ") == 1:
            načtení_hodin_sudá_lichá(text, den, výsledek, hodina, kolikrát_ciklus)
            kolikrát_ciklus += 1
        else:
            while počet != 1: #pocet = kolikrát se má projet daný řetězec

                # neobsahuje třídu
                if text[0].count(")") == 0:
                    text.pop(0)

                #obsahuje třídu
                else:
                    

                    # společná hodina
                    if text[0].count(" ") == 0:
                        
                        půlená_hodina = 0
                        třída = text[0][1 : -1]
                        výsledek[den][hodina].append(třída)
                        kolikrát_ciklus += 1

                        # odstranění hodiny dané
                        text.pop(0)
                        počet = 1

                    # půlená hodina
                    elif text[0].count(" ") == 1:
                        # jedna část půlená hodina
                        if půlená_hodina == 0:
                            třída = text[0].split(" ")
                            třída = třída[1][1 : -1]
                            výsledek[den][hodina].append(třída)
                            půlená_hodina = 1
                        
                        # druhá část půlená hodina
                        else:
                            třída = text[0].split(" ")
                            třída = třída[1][1 : -1]
                            výsledek[den][hodina].append(třída)
                            půlená_hodina = 0
                            kolikrát_ciklus += 1
                            počet = 1
                            
                            # odstranění hodiny dané
                        text.pop(0)
                    

                   

        # přechod na další hodinu            
        hodina += 1
    #přidání hodiny pokud je volná
    hodina += 1
    return hodina
    
# nultá hodina hodiny se indexují od nuly
def nultá(pocet_hodin, text, den, výsledek):
    hodina = 0

    # rozdělení na odpolední a klasickou výuku

    #zjistí jesli je odpoledka nebo není odpoledka
    if len(pocet_hodin) == 2:
        opakovani = 0
        kolikrát_ciklus = 0
        
        #projíždí jednotlivé úseky výuky
        while opakovani < 2:
            kolikrát_ciklus = 0
            hodina = načtení_hodin(pocet_hodin,text, den, výsledek, hodina, kolikrát_ciklus)
            opakovani += 1
    #bez odpoledky
    elif len(pocet_hodin) == 1:
        kolikrát_ciklus = 0
        hodina = načtení_hodin(pocet_hodin,text, den, výsledek, hodina, kolikrát_ciklus)
    print(výsledek)

#první hodina hodiny se indexují od 1
def běžná(pocet_hodin ,text, den, výsledek):
    hodina = 1
    #stejné jako ve funkci předtím
    if len(pocet_hodin) == 2:
        opakovani = 0
        kolikrát_ciklus = 0
        while opakovani < 2:
            kolikrát_ciklus = 0
            hodina = načtení_hodin(pocet_hodin,text, den, výsledek, hodina, kolikrát_ciklus)
            opakovani += 1
    elif len(pocet_hodin) == 1:
        kolikrát_ciklus = 0
        hodina = načtení_hodin(pocet_hodin,text, den, výsledek, hodina, kolikrát_ciklus)
    print(výsledek)


"""def načtení_seminářů(text, den, výsledek, hodina):
   if text[0].count(" ") == 3:
       while text[0].count(" ") == 3:
           
    """

    



           
