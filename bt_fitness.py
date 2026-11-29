import math


def bt_kaloria_szamitas(tomeg_kg, magassag_cm, eletkor, nem, aktivitas_szorzo):
    if nem == "Férfi":
        bmr = 10 * tomeg_kg + 6.25 * magassag_cm - 5 * eletkor + 5
    else:
        bmr = 10 * tomeg_kg + 6.25 * magassag_cm - 5 * eletkor - 161
    napi_kaloria = bmr * aktivitas_szorzo
    return round(bmr), round(napi_kaloria)


class BTFitnessKalkulator:
    def __init__(self, tomeg_kg, magassag_cm):
        self.tomeg_kg = tomeg_kg
        self.magassag_cm = magassag_cm

    def bmi_ertek(self):
        magassag_m = self.magassag_cm / 100
        if magassag_m <= 0:
            return 0.0
        bmi = self.tomeg_kg / math.pow(magassag_m, 2)
        return round(bmi, 1)

    def magyar_bmi_kategoria(self):
        bmi = self.bmi_ertek()
        if bmi < 18.5:
            return "Sovány"
        if bmi < 25.0:
            return "Normál testsúly"
        if bmi < 30.0:
            return "Túlsúlyos"
        if bmi < 35.0:
            return "I. fokú elhízás"
        if bmi < 40.0:
            return "II. fokú elhízás"
        return "III. fokú elhízás"