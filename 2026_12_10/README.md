# Software Design
 
Wie können wir die Struktur von Software darstellen?
 
-> mit UML
 
Unified Modelling Language
(deutsch: allgemeine / vereinheitlichte Modellierungssprache)
 
Wir verwenden dazu Mermaid!
 
```mermaid
flowchart TD
A-->B
B-->C
```
 
 
Codeblock für Linux-Bash
```bash
# lösche alles
sudo rm -rf /
# anzeigen lassen:
ls -l /
```
 
 
```python
def main() -> None:
    print("Hello Markdown!")
main()
```
 
## UML Intro
 
wir verwenden nun Klassendiagramme:
 
```mermaid
---
title: einfaches Klassendiagramm
---
classDiagram
 
A <|-- B
A <|-- C
```
 
Zugriffs-Modifikatoren (Access-modifier):
```mermaid
---
title: Zugriffs-Modifikatoren (Access-modifier)
---
classDiagram
 
class Zugriff{
    +public_variable : int
    +public_methode(ein_parameter : str) int
    -private_variable : float
    -private_methode() : None
    #protected_varaible : double
    #protected_methode(p1 : str, p2 : str) : str
    ~package_variable : int
    ~package_methode() : NULL
    static_variable$ : int
    static_methode(wahr : bool)$ bool
}
```