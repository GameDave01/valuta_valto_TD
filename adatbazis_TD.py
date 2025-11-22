import sqlite3
import datetime


def adatbazis_init_TD():
    """Létrehozza a táblát, ha még nem létezik."""
    conn = sqlite3.connect("valuta_naplo.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS valtasok (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            datum TEXT,
            forras_valuta TEXT,
            cel_valuta TEXT,
            osszeg REAL,
            eredmeny REAL
        )
    ''')
    conn.commit()
    conn.close()


def mentes_sql_TD(forras, cel, osszeg, eredmeny):
    """Eltárol egy váltást az adatbázisban."""
    conn = sqlite3.connect("valuta_naplo.db")
    cursor = conn.cursor()


    most = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("INSERT INTO valtasok (datum, forras_valuta, cel_valuta, osszeg, eredmeny) VALUES (?, ?, ?, ?, ?)",
                   (most, forras, cel, osszeg, eredmeny))
    conn.commit()
    conn.close()


def elozmenyek_lekerese_TD():
    """Visszaadja az összes korábbi váltást."""
    conn = sqlite3.connect("valuta_naplo.db")
    cursor = conn.cursor()
    cursor.execute("SELECT datum, forras_valuta, cel_valuta, osszeg, eredmeny FROM valtasok ORDER BY id DESC")
    adatok = cursor.fetchall()
    conn.close()
    return adatok