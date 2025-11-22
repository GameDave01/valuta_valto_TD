import requests



class ArfolyamKezelo_TD:
    def __init__(self):
        self.bazis_url = "https://api.exchangerate-api.com/v4/latest/"
        self.arfolyamok = {}

    def arfolyam_letoltes_TD(self, bazis_valuta="HUF"):
        """
        Letölti az árfolyamokat az internetről.
        Bemutatandó modul: requests
        """
        try:

            teljes_url = f"{self.bazis_url}{bazis_valuta}"
            valasz = requests.get(teljes_url, timeout=5)


            valasz.raise_for_status()


            adatok = valasz.json()
            self.arfolyamok = adatok["rates"]
            return True
        except requests.exceptions.RequestException as e:
            print(f"Hiba az API lekérésnél: {e}")
            return False

    def valtas_szamolas_TD(self, cel_valuta, osszeg):

        if cel_valuta in self.arfolyamok:
            rata = self.arfolyamok[cel_valuta]
            eredmeny = osszeg * rata
            return round(eredmeny, 2), rata
        return None, 0