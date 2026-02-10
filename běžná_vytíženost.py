from pypdf import PdfReader
import funkce
# zadefinování konstant + nahrání dat z pdf





soubor = PdfReader("D:/Maty/Programovani/Python/volné učebny/rozvtrid.pdf")
text = soubor.pages[0].extract_text()
text = text.splitlines()


# odstranění zbytečných věcí ze začátku stránky
text = text[24:]

# úprava poslední položky v seznamu (odstranění BKALÁŘI)
bc = text[-1]
text.pop(-1)
bc = bc[0 : 9]
text.append(bc)

print(text)

# vytvoření výsledné tabulky se dny a hodinami
výsledek = []
for i in range(0,5):
    i = []
    for l in range(0,11):
        l = []
        i.append(l)
    výsledek.append(i)




# nahrání dat z .txt souboru (může mít chyby dělán ručně)
with open("D:/Maty/Programovani/Python/volné učebny/hodiny.txt", "r", encoding="utf-8") as f:
    data = f.read().splitlines()

hodiny = data[1:6]
print(hodiny)

# zjištovaní tříd v klasickém rozvrhu
for i in hodiny:
    i = i.split(" ")
    den = i[0]
    i.pop(0)
    print (den)

    # převedení dne na číslo
    if den == "po":
        den = 0
    elif den == "ut":
        den = 1
    elif den == "st":
        den = 2
    elif den == "ct":
        den = 3
    elif den == "pa":
        den = 4
    
    pocet_hodin = list(map(int, i))

    # dny s nultou hodinou
    if pocet_hodin[0] == -1:
        pocet_hodin.pop(0)

        funkce.nultá(pocet_hodin, text, den, výsledek)
    
    #klasické dny
    else:
        funkce.běžná(pocet_hodin, text, den, výsledek)


       
#funkce.běžná([1], [ ' S S1', 'Bi NM (421)', ' S S2', 'Ch Jak (D320)', ' L S1', 'Ch Jak (D320)', ' L S2', 'Bi NM (D421)', ' S S2', 'Fy', 'Mt (312)', ' L S1', 'Fy', 'Mt (312)'], 0, výsledek)

# semináře označit v tom .txt a pak obejít jinou cestou



# co je potřeba dodělat - další kombinace hodin odpoledek atd. + nevím jak bude fungovat výsledek[den][hodina].append(třída) řádek 95
