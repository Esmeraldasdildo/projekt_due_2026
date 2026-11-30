import math


def bt_kaloria_szamitas(suly, magassag, kor, nem, szorzo):
    if nem == "Férfi":
        alap = 10 * suly + 6.25 * magassag - 5 * kor + 5
    else:
        alap = 10 * suly + 6.25 * magassag - 5 * kor - 161
    napi = alap * szorzo
    return round(alap), round(napi)


class BTFitnessKalkulator:
    def __init__(self, suly, magassag):
        self.suly = suly
        self.magassag = magassag

    def bmi_szamol(self):
        meter = self.magassag / 100
        if meter <= 0:
            return 0.0
        ertek = self.suly / math.pow(meter, 2)
        return round(ertek, 1)

    def magyar_kategoria(self):
        bmi = self.bmi_szamol()
        if bmi < 18.5:
            return "Sovány"
        elif bmi < 25.0:
            return "Normál testsúly"
        elif bmi < 30.0:
            return "Túlsúlyos"
        elif bmi < 35.0:
            return "I. fokú elhízás"
        elif bmi < 40.0:
            return "II. fokú elhízás"
        else:
            return "III. fokú elhízás"