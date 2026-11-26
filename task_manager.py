ukoly = []


def pridat_ukol():
    while True:
        nazev = input("Zadejte název úkolu: ")
        popis = input("Zadejte popis úkolu: ")

        if nazev == "" or popis == "":
            print("Název ani popis nesmí být prázdný. Zadejte oba údaje znovu.")
            print()
        else:
            ukol = {"nazev": nazev, "popis": popis}
            ukoly.append(ukol)
            print(f"Úkol '{nazev}' byl přidán.")
            break


def zobrazit_ukoly():
    if ukoly == []:
        print("Seznam úkolů je prázdný.")
        return
    
    print("Seznam úkolů:")
    cislo = 1

    for ukol in ukoly:
        print(f"{cislo}. {ukol['nazev']} - {ukol['popis']}")
        cislo += 1  


def odstranit_ukol():
    if ukoly == []:
        print("Seznam úkolů je prázdný.")
        return

    zobrazit_ukoly()
    print()
    volba = input("Zadejte číslo úkolu, který chcete odstranit: ")

    cislo = 1
    for ukol in ukoly:
        if volba == str(cislo):
            ukoly.pop(cislo - 1)
            print(f"Úkol '{ukol['nazev']}' byl odstraněn.")
            return
    
        cislo += 1
    
    print("Úkol s tímto číslem neexistuje.")


def hlavni_menu():
    while True:
        print("Správce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")
        volba = input("Vyberte možnost (1-4): ")
        print()  # Přidání prázdného řádku pro lepší čitelnost

        if volba == "1":
            pridat_ukol()
        elif volba == "2":
            zobrazit_ukoly()
        elif volba == "3":
            odstranit_ukol()
        elif volba == "4":
            print("Konec programu.")
            break
        else:
            print("Neplatná volba. Zadejte číslo od 1 do 4.")

        print()  # Přidání prázdného řádku pro lepší čitelnost

hlavni_menu()
