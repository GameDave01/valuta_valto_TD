import tkinter as tk
from tkinter import messagebox, ttk

import valuta_api_TD
import adatbazis_TD


class ValutaApp:
    def __init__(self, master):
        self.master = master
        self.master.title("ValutaNapló - TD")
        self.master.geometry("520x600")  # Kicsit megnöveltem az ablakot, hogy kényelmesen elférjen a gomb


        adatbazis_TD.adatbazis_init_TD()


        self.api = valuta_api_TD.ArfolyamKezelo_TD()


        self.felepites()

    def felepites(self):

        lbl_cim = tk.Label(self.master, text="Valuta Váltó és Napló (TD)", font=("Arial", 16, "bold"))
        lbl_cim.pack(pady=10)


        frame_top = tk.Frame(self.master)
        frame_top.pack(pady=5)

        tk.Label(frame_top, text="Erről:").grid(row=0, column=0, padx=5)
        self.valutak = ["HUF", "EUR", "USD", "CHF", "GBP"]
        self.combo_forras = ttk.Combobox(frame_top, values=self.valutak, state="readonly", width=10)
        self.combo_forras.current(0)
        self.combo_forras.grid(row=0, column=1, padx=5)

        tk.Label(frame_top, text="Összeg:").grid(row=0, column=2, padx=5)
        self.entry_osszeg = tk.Entry(frame_top, width=10)
        self.entry_osszeg.grid(row=0, column=3, padx=5)


        frame_mid = tk.Frame(self.master)
        frame_mid.pack(pady=5)

        tk.Label(frame_mid, text="Erre:").grid(row=0, column=0, padx=5)
        self.combo_cel = ttk.Combobox(frame_mid, values=self.valutak, state="readonly", width=10)
        self.combo_cel.current(1)
        self.combo_cel.grid(row=0, column=1, padx=5)


        btn_valtas = tk.Button(self.master, text="Árfolyam lekérése és Váltás", command=self.kattintas_valtas,
                               bg="#4CAF50", fg="white")
        btn_valtas.pack(pady=15)


        self.lbl_eredmeny = tk.Label(self.master, text="Eredmény: -", font=("Arial", 12))
        self.lbl_eredmeny.pack(pady=5)


        tk.Label(self.master, text="--- Adatbázis ---").pack(pady=5)
        btn_history = tk.Button(self.master, text="Korábbi váltások listázása", command=self.kattintas_history)
        btn_history.pack(pady=5)

        self.lista = tk.Listbox(self.master, width=70, height=8)
        self.lista.pack(pady=5)

        btn_kilepes = tk.Button(self.master, text="Kilépés", command=self.master.destroy, bg="red", fg="white",
                                font=("Arial", 10, "bold"), width=15)
        btn_kilepes.pack(pady=20)

    def kattintas_valtas(self):
        """Eseménykezelés: Váltás gomb"""
        forras = self.combo_forras.get()
        cel = self.combo_cel.get()

        try:
            osszeg_str = self.entry_osszeg.get()
            if not osszeg_str:
                messagebox.showwarning("Figyelem", "Írj be egy összeget!")
                return
            osszeg = float(osszeg_str)
        except ValueError:
            messagebox.showerror("Hiba", "Kérlek, számot adj meg összegnek!")
            return

        siker = self.api.arfolyam_letoltes_TD(forras)

        if siker:
            eredmeny, rata = self.api.valtas_szamolas_TD(cel, osszeg)
            if eredmeny is not None:
                szoveg = f"{osszeg} {forras} = {eredmeny} {cel} (Árfolyam: {rata})"
                self.lbl_eredmeny.config(text=szoveg, fg="blue")


                adatbazis_TD.mentes_sql_TD(forras, cel, osszeg, eredmeny)
                messagebox.showinfo("Siker", "Váltás sikeres és mentve az adatbázisba!")
            else:
                messagebox.showerror("Hiba", "A kiválasztott valutapár nem elérhető.")
        else:
            messagebox.showerror("Hiba", "Nem sikerült letölteni az árfolyamokat (Ellenőrizd az internetet!).")

    def kattintas_history(self):
        """Eseménykezelés: Lista frissítése adatbázisból"""
        self.lista.delete(0, tk.END)
        sorok = adatbazis_TD.elozmenyek_lekerese_TD()
        if not sorok:
            self.lista.insert(tk.END, "Még nincs mentett adat az adatbázisban.")
        for sor in sorok:
            kiiras = f"[{sor[0]}] {sor[3]} {sor[1]} -> {sor[4]} {sor[2]}"
            self.lista.insert(tk.END, kiiras)


if __name__ == "__main__":
    root = tk.Tk()
    app = ValutaApp(root)
    root.mainloop()