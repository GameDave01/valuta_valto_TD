# Készítette:

**név: Tóth Dávid**

**neptun kód: B3U5IO**

**kurzus: DUEN-ISR-116-HU_2025-2026-1**

 ---

- A projekt egy valuta váltó program ami váltáskor lekéri a legfrisebb napi árfolyamot, és ezt egy adatbázisba elmenti, hogy a felhasználó később ezt naplózhassa,
esetleg adatbázisban használja.

- A program 5 valutát tud kezelni, ezek a Magyar Forint, USD, Euro, Svájci Frank, illetve az Angol Font.

---

## Modulok és a modulokban használt függvények
1. main.py (Főprogram és GUI)
Ez a modul felelős a grafikus felületért és a program vezérléséért.



- Használt külső modul: tkinter (GUI elemek: Tk, Label, Button, Entry, Combobox, Listbox, messagebox)

---

- Saját függvények (metódusok):


- felepites(): A grafikus ablak elrendezésének létrehozása.


- kattintas_valtas(): A váltás gomb eseménykezelője (API hívás és mentés indítása).

- kattintas_history(): A korábbi adatok lekérése az adatbázisból és listázása.


---

## 2. valuta_api_TD.py (Saját modul - Hálózat)
Ez a modul végzi az adatok letöltését az internetről. Ez a "Bemutatandó modul" helye.


- Használt külső modul: requests


## Bemutatott függvények:

- requests.get(): HTTP lekérés küldése az API-nak.

- response.raise_for_status(): Hibakezelés (pl. ha nincs internet vagy hibás az URL).

- response.json(): A beérkező válasz átalakítása Python szótárrá.

## Saját függvények:

- arfolyam_letoltes_TD(): Kommunikáció az API-val.

- valtas_szamolas_TD(): A matematikai váltás elvégzése.

---

## 3. adatbazis_TD.py (Saját modul - Adatbázis)
Ez a modul felelős az adatok tartós tárolásáért. Ez a "Tanult modul" (fájl/adatbázis kezelés) helye.

- Használt külső modulok: sqlite3, datetime


- Használt függvények: connect, cursor, execute, commit, fetchall, strftime (időformázás).


## Saját függvények:



-  adatbazis_init_TD(): Létrehozza az SQL táblát, ha még nem létezik.
mentes_sql_TD(): Új rekord beszúrása az adatbázisba (INSERT).

- elozmenyek_lekerese_TD(): Adatok lekérdezése (SELECT).



## Osztály(ok)

- ValutaApp (a main.py fájlban):


Ez az osztály fogja össze a grafikus felületet és példányosítja a segédosztályokat.


- ArfolyamKezelo_TD (a valuta_api_TD.py fájlban):


Ez az osztály felelős az árfolyamok tárolásáért és az API URL kezeléséért.
