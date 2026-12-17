```mermaid
---
title: Relation zwischen Klassen
---
classDiagram 

klasseA <|-- klasseB : Vererbung
Unterklasse --|> Oberklasse
klasseC --* klasseD : Komposition
klasseE --o klasseF : Aggregation
klasseG --> klasseH : Assotiation
klasseI -- klasseJ : Verbindung (durchgezogene Linie)
klasseK .. klasseL : Verbindung (gepunktete Linie)
klasseM ..|> klasseN : Realisierung
klasse0 ..> klasseP : Abhängigkeit


```

```mermaid
---
title: Klassen-Beschrftung
---
classDdiagram
class EinInterface{
    <<Interface>>
    eineMethode()
    noch_eineMethode()
}
class EineAbstrakteKlasse{
    <<Abstract>>
    eineVariable
    eineAbstrakteMethode()*
    eine_konkrete_Methode()
}
class Wochentag{
    <<Enumeration>>
    MONTAG
    DIENSTAG
    MITTWOCH
}
note for Wochentag "Ein Enum zur Darstellung der Wochentage"

EineKonkreteKlasse ..|> EineAbstrakteKlasse
classe EineKonkreteKlasse {
    eineVariable
    eineAbstrakteMethode()
    eine_konkrete_Methode()
}
```


### Namensräume (Klassen in "Pakete" gruppieren)
namespace BaseShapes{
    class GeomObj
    class GeomObj <|-- class Rectangle
    class GeomObj <|-- class Circle


}

namespace AdvancedShapes{
    class GeomObj <|-- class Image
    class Image <|-- class Cat
}
```

### VORLAGE MERMAID
