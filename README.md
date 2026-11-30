# projekt_due_2026
# Fitnesz és BMI Kalkulátor

## Hallgató
ABNGJX - Berta Tibor

## leírás
Grafikus asztali alkalmazás testtömegindex (BMI) számítására magyar besorolás szerint, valamint az alapanyagcsere (BMR) és a napi becsült kalóriaigény kiszámítására.

## Modulok és a modulokban használt függvények
- `tkinter` / `tkinter.ttk`: grafikus felület és eseménykezelés (`Tk`, `StringVar`, `Frame`, `Label`, `Entry`, `Combobox`, `Button`).
- `math`: matematikai műveletek (`pow`, `ceil`, `floor`).
- `datetime`: aktuális dátum kezelése (`date.today`, `strftime`).
- `bt_fitness` (saját modul): `bt_kaloria_szamitas`.

## Osztály(ok)
- `BTFitnessKalkulator` (a `bt_fitness` modulban): a BMI-érték (`bmi_ertek`) és a magyar besorolás (`magyar_bmi_kategoria`) kiszámításáért felel.
- `BTApp` (a `main.py` fájlban): a felhasználói felület felépítését és a `szamol` eseménykezelőt valósítja meg.