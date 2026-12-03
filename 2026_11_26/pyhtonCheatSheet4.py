# file:pyhtonCheatSheet45

# November:
# so gehts nicht!
# class NULL(None):
NULL = None

def main() -> None:
    print("Hello No NULL November")
    pass

    # Tupel:
    # EXKURS INSY: movie-Tabelle: TUPEL (1, 'Titanic', 1998, 'USA')
    einTupel: tuple = (1,"Titanic", 1997, "USA")
    print("Film-Name: ", einTupel[1])
    #einTupel[1] = "Heidi" -> geht nicht
    #einTupel.KEINEMETHODE
    print("Das Tupel:", einTupel)
    # enpacken
    id, titel, jahr, land = einTupel
    print(f"Film mit ID {id} lautet {titel} und wurde {jahr} in {land} produziert")
    # erzeuge fuer den Film ein Dictionary
    einDictionary : dict = { }
    einDictionary["id"] = id
    einDictionary["titel"] = titel
    einDictionary["jahr"] = jahr
    einDictionary["land"] = land
    einDictionary["NULL"] = NULL
    print("Unser Dictionary: ", einDictionary)

    # schreibe und lese in dateien
    DATEIPFAD = "meineDatei.txt"

    # instanziere Datei mit None-Datentyp
    datei = NULL
    # versuche die folgenden Operationen
    try:
        datei = open(DATEIPFAD,"r",encoding="utf-8")
        inhalt = datei.readlines()
        print("Dateiinhalt: ",inhalt)

        # werfe eine Ausnahme
        raise Exception("wir haben einen Fehler produziert!!!!")

        # zuletzt immer: datei schliessen
        datei.close()
    except FileNotFoundError as fehler:
        # an dieser stelle wissen wir, dass ein Fehler aufgetreten ist
        # -> also: Fehlbehandlung
        print("Ein Fehler ist aufgetereten")
        print(fehler)
        # auf jeden Fall: Datei schliessen
        #datei.close()
    except Exception as allgemeinerFehler:
        print("ein allgemeiner Fehler ist aufgetreten")
        print(allgemeinerFehler)

    finally:   
        # DIESER CODE WIRD IMMER AUSGEFUERHT

        # auf jeden Fall: Datei Schliessen
        if datei is not None:
            # nur wenn datei nicht NULL ist
            # haben wir eine offene Verbindung
            # -> daher schliessen
            datei.close()
            print("Datei wurde erfolgreich geschlossen!")

    # pruefe Erfolg mit "echo $?"
    # 0 -> return EXIT_SUCCESS; -> Programm war erfolgreich
    # 1 -> return EXIT_FAILURE; -> Programm ist abgestuerzt
    #raise Expection("haha")
    #pass

    # wir wollen in die Datei schreiben
    # wir testen jeetzt eine Alternative zku try-except-finally
    # stattdessen nehmen wir with, kuemmert sich umd das schliessen der datei
    with open(DATEIPFAD, "a", encoding='utf-8') as datei2:
        # hier kann ich zugriff auf die Datei haben
        datei2.write("Hallo aus dem Python Programm!!!!\n")
        datei2.writelines(["Hallo\n","weitere\n","Zeilen!!\n"])
        datei2.write(str(einDictionary))
        datei2.write(str(einTupel  ))
        pass


    # hier ist die Datei wieder geschlossen

if __name__ == "__main__":
    main()