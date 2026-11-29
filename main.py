from datetime import date
import math
import tkinter as tk
from tkinter import ttk

from bt_fitness import BTFitnessKalkulator, bt_kaloria_szamitas


class BTApp:
    def __init__(self, master):
        self.master = master
        self.master.title("BT Fitnesz és BMI Kalkulátor")
        self.master.geometry("460x430")

        self.aktivitasok = {
            "Ülő életmód (1.2)": 1.2,
            "Könnyű mozgás (1.375)": 1.375,
            "Közepes mozgás (1.55)": 1.55,
            "Intenzív edzés (1.725)": 1.725,
        }

        fo_keret = ttk.Frame(self.master, padding=16)
        fo_keret.pack(fill="both", expand=True)

        mai_datum = date.today().strftime("%Y-%m-%d")
        datum_cimke = ttk.Label(fo_keret, text=f"Dátum: {mai_datum}")
        datum_cimke.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        ttk.Label(fo_keret, text="Testsúly (kg):").grid(
            row=1, column=0, sticky="w", pady=4
        )
        self.tomeg_mezo = ttk.Entry(fo_keret, width=20)
        self.tomeg_mezo.grid(row=1, column=1, sticky="w", pady=4)

        ttk.Label(fo_keret, text="Magasság (cm):").grid(
            row=2, column=0, sticky="w", pady=4
        )
        self.magassag_mezo = ttk.Entry(fo_keret, width=20)
        self.magassag_mezo.grid(row=2, column=1, sticky="w", pady=4)

        ttk.Label(fo_keret, text="Életkor (év):").grid(
            row=3, column=0, sticky="w", pady=4
        )
        self.eletkor_mezo = ttk.Entry(fo_keret, width=20)
        self.eletkor_mezo.grid(row=3, column=1, sticky="w", pady=4)

        ttk.Label(fo_keret, text="Nem:").grid(
            row=4, column=0, sticky="w", pady=4
        )
        self.nem_valtozo = tk.StringVar(value="Férfi")
        nem_valaszto = ttk.Combobox(
            fo_keret,
            textvariable=self.nem_valtozo,
            values=["Férfi", "Nő"],
            state="readonly",
            width=17,
        )
        nem_valaszto.grid(row=4, column=1, sticky="w", pady=4)

        ttk.Label(fo_keret, text="Aktivitás:").grid(
            row=5, column=0, sticky="w", pady=4
        )
        self.aktivitas_valtozo = tk.StringVar(value="Könnyű mozgás (1.375)")
        aktivitas_valaszto = ttk.Combobox(
            fo_keret,
            textvariable=self.aktivitas_valtozo,
            values=list(self.aktivitasok.keys()),
            state="readonly",
            width=25,
        )
        aktivitas_valaszto.grid(row=5, column=1, sticky="w", pady=4)

        szamol_gomb = ttk.Button(
            fo_keret, text="Számítás", command=self.szamol
        )
        szamol_gomb.grid(row=6, column=0, columnspan=2, pady=14)

        self.eredmeny_cimke = ttk.Label(fo_keret, text="", justify="left")
        self.eredmeny_cimke.grid(row=7, column=0, columnspan=2, sticky="w")

    def szamol(self):
        try:
            tomeg = float(self.tomeg_mezo.get().replace(",", "."))
            magassag = float(self.magassag_mezo.get().replace(",", "."))
            eletkor = int(self.eletkor_mezo.get())
            if tomeg <= 0 or magassag <= 0 or eletkor <= 0:
                self.eredmeny_cimke.config(
                    text="Kérlek, pozitív számokat adj meg."
                )
                return
        except ValueError:
            self.eredmeny_cimke.config(
                text="Hibás bemenet. Kérlek, számokat adj meg."
            )
            return

        kalkulator = BTFitnessKalkulator(tomeg, magassag)
        bmi = kalkulator.bmi_ertek()
        kategoria = kalkulator.magyar_bmi_kategoria()

        szorzo = self.aktivitasok[self.aktivitas_valtozo.get()]
        kaloria_adatok = bt_kaloria_szamitas(
            tomeg, magassag, eletkor, self.nem_valtozo.get(), szorzo
        )
        kerek_bmr = math.floor(kaloria_adatok[0])
        egesz_kaloria = math.ceil(kaloria_adatok[1])

        szoveg = (
            f"BMI: {bmi:.1f} ({kategoria})\n"
            f"Alapanyagcsere (BMR): {kerek_bmr} kcal\n"
            f"Napi becsült kalóriaigény: {egesz_kaloria} kcal"
        )
        self.eredmeny_cimke.config(text=szoveg)


if __name__ == "__main__":
    root = tk.Tk()
    app = BTApp(root)
    root.mainloop()