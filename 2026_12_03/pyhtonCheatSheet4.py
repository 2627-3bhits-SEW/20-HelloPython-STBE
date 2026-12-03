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
    # dict mit Werten initalisieren
    einDictionary = {
        "key1" : "value1",
        "key2" : 2,
        "key3" : [ None, "blabla"]
    }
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

    # Forsttzung am 2026-12-03:
    # Ziel: schreibe ein Dictionary in eine Datei 
    # im JSON-Format

    import json
    # erweiter das Dictionary um boolean
    einJSONString["bool"]= True
    einJSONString = json.dumps(einDictionary)
    # testweise ausgeben
    print("Dictionary in JSON-Notation:", einJSONString)

    # schreibe den json string in eine Datei
    jsonDatei = "JSONDatei.json"

    # TODO:
    # 1. datei zum schreiben oeffnen
    with open (jsonDatei, "w", encoding="utf-8") as datei3:
        # 2. json string hineinschreiben
        #datei3.writelines(einJONString)

        datei3.write(einJSONString)

    # lese die selbe datei wieder ein
    # konvertiere das JSON-Objekt in ein Pyhton-Dictionary

    # 1. oeffnen zum lesen
    with open(jsonDatei, "r", encoding="utf-8") as datei4:
        # 2. datei auslesen
        inhalt = datei4.readline() # gibt nur 1 Zeile
        # 3. format konvertieren
        neuesDictionary = json.loads(inhalt)
        print("gelesener JSON-Inhalt",neuesDictionary)
        if neuesDictionary["bool"]:
            print("Der Boolsches-Wert ist WAHR!")

    # nun sehen wir uns das Datenformat CSV an
    # CSV  :  Comma Seperated Values

    # importiere neue bibliothek
    import csv
    csvDatei = "CSVDatei.csv1"

    # TODO: film im CSV-Format speichern
    ueberschriftsZeile = ("id", "titel", "jahr", "land")
    # 1. datei zum schreiben offnen
    with open(csvDatei, "w", encoding="utf-8") as datei5:
        # 2. Format konvertieren
        # 3. in datei schreiben

        # der Writer erfuellt beide Schritte (2+3) gemeinsam
        writer = csv.writer(datei5)

        # erwartet ueberschrift am anfang
        writer.writerow(ueberschriftsZeile)
        # schreibe einen Datensatz
        writer.writerow(einTupel)
        # erzeuge noch einen Film
        barbie = (2, "Barbie", 2007, "USA-Wyoming")
        writer.writerow(barbie)

        #pass

    # nun lesen wir die CSV-Datei wieder aus
    # diesmal konvertieren wir die Zeilen in Tupel
    # 1. open
    with open(csvDatei, "r", encoding="utf-8") as datei6:
        # 2. reader erzeugen
        leser = csv.DictReader(datei6)
        # 3. ueber reader iterierren
        for zeile in leser:
            print("Ein Film:", zeile)


if __name__ == "__main__":
    main()