from datetime import date
import math
import tkinter as tk
from tkinter import ttk

from bt_fitness import BTFitnessKalkulator, bt_kaloria_szamitas


class BTApp:
    def __init__(self, abl):
        self.abl = abl
        self.abl.title("BT Fitnesz Kalkulátor")
        self.abl.geometry("440x400")

        self.aktivitas_szorzok = {
            "Ülő (1.2)": 1.2,
            "Könnyű (1.375)": 1.375,
            "Közepes (1.55)": 1.55,
            "Intenzív (1.725)": 1.725,
        }

        keret = ttk.Frame(self.abl, padding=15)
        keret.pack(fill="both", expand=True)

        ma = date.today().strftime("%Y-%m-%d")
        ttk.Label(keret, text=f"Dátum: {ma}").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 10)
        )

        ttk.Label(keret, text="Testsúly (kg):").grid(
            row=1, column=0, sticky="w", pady=4
        )
        self.suly_input = ttk.Entry(keret, width=20)
        self.suly_input.grid(row=1, column=1, sticky="w", pady=4)

        ttk.Label(keret, text="Magasság (cm):").grid(
            row=2, column=0, sticky="w", pady=4
        )
        self.magassag_input = ttk.Entry(keret, width=20)
        self.magassag_input.grid(row=2, column=1, sticky="w", pady=4)

        ttk.Label(keret, text="Életkor:").grid(
            row=3, column=0, sticky="w", pady=4
        )
        self.kor_input = ttk.Entry(keret, width=20)
        self.kor_input.grid(row=3, column=1, sticky="w", pady=4)

        ttk.Label(keret, text="Nem:").grid(row=4, column=0, sticky="w", pady=4)
        self.nem_val = tk.StringVar(value="Férfi")
        nem_box = ttk.Combobox(
            keret,
            textvariable=self.nem_val,
            values=["Férfi", "Nő"],
            state="readonly",
            width=17,
        )
        nem_box.grid(row=4, column=1, sticky="w", pady=4)

        ttk.Label(keret, text="Aktivitás:").grid(
            row=5, column=0, sticky="w", pady=4
        )
        self.akt_val = tk.StringVar(value="Könnyű (1.375)")
        akt_box = ttk.Combobox(
            keret,
            textvariable=self.akt_val,
            values=list(self.aktivitas_szorzok.keys()),
            state="readonly",
            width=20,
        )
        akt_box.grid(row=5, column=1, sticky="w", pady=4)

        gomb = ttk.Button(keret, text="Számol", command=self.kiszamol)
        gomb.grid(row=6, column=0, columnspan=2, pady=12)

        self.kiiras = ttk.Label(keret, text="", justify="left")
        self.kiiras.grid(row=7, column=0, columnspan=2, sticky="w")

    def kiszamol(self):
        try:
            suly = float(self.suly_input.get().replace(",", "."))
            magassag = float(self.magassag_input.get().replace(",", "."))
            kor = int(self.kor_input.get())
            if suly <= 0 or magassag <= 0 or kor <= 0:
                self.kiiras.config(text="Adj meg pozitív számokat.")
                return
        except ValueError:
            self.kiiras.config(text="Rossz adat, számot adj meg.")
            return

        calc = BTFitnessKalkulator(suly, magassag)
        bmi = calc.bmi_szamol()
        kat = calc.magyar_kategoria()

        szorzo = self.aktivitas_szorzok[self.akt_val.get()]
        eredmeny = bt_kaloria_szamitas(
            suly, magassag, kor, self.nem_val.get(), szorzo
        )
        bmr_le = math.floor(eredmeny[0])
        napi_fel = math.ceil(eredmeny[1])

        self.kiiras.config(
            text=(
                f"BMI: {bmi:.1f} ({kat})\n"
                f"BMR: {bmr_le} kcal\n"
                f"Napi kalória: {napi_fel} kcal"
            )
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = BTApp(root)
    root.mainloop()