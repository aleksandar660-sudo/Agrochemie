"""R07. Poređenje pretpostavki iz ODLUKE.md. Python 3.9+, bez upisa."""
from math import pi, sqrt, isclose

RHO, E, G, A = 8e-6, 193000, 9.81, 3  # kg/mm³, N/mm², m/s², m/s²
K = 390
DS = 2 * K * 9.91 / 1000


def area(d):
    return pi * d**2 / 4


def glava():
    # R04 loads.py, funkcija station(), bez obujmice, ploče i creva
    steel = 513 * (area(32) - area(29)) + 1410.039 + 600 * area(6) + 9902.918 + 4953.144
    wet = 513 * (area(29) - area(6)) * 1e-6 + 0.020
    return steel * RHO + 0.003 + wet + 2.5


def krak(b, t):
    """Dutina b × t u simetričnom preseku 98 × 15. Savijanje oko X."""
    S = 98 * 15 - b * t
    I = (98 * 15**3 - b * t**3) / 12
    return 2 * K * S * RHO, I, 20 * K**3 / (3 * E * I)


def pogon(masa):
    F = masa * (G + A) + 120
    M = F * 0.010 / (2 * pi * 0.90)
    return masa, F, 1.5 * F, M, 1.5 * M, F * 0.3 / 0.90


def report():
    def prikaz(label, *args):
        print(label, *(f"{x:.4f}" for x in args))

    m = glava()
    prikaz("DC kg, Fz N, Mx Nm, N/kg, Nm/kg", m, m * (G + A),
           m * (G + A) * 0.0587, G + A, (G + A) * 0.0587)
    fp = 0.6 * area(32)
    fz = fp - 0.6 * area(12)
    for d in (25.63, 30):
        prikaz("D mm, proizvod N, razlika N", d, 0.3 * area(d), fz - 0.3 * area(d))
    c = pi**2 * E * (pi * 6**4 / 64)
    prikaz("potisak N, povlacenje N, Euler N, L za Fp i 1.5Fp mm",
           fp, fz, c / 602**2, sqrt(c / fp), sqrt(c / (1.5 * fp)))
    prikaz("obe osovine dodatak kg, vreteno o/min", DS, 60 * 300 / 10)
    prikaz("P04 kg, N, 1.5N, Nm, 1.5Nm, W", *pogon(105))
    for naziv, otvor in [("S1", (0, 0)), ("S2", (92, 9))]:
        dm, I, w = krak(*otvor)
        prikaz(naziv + " dva kraka kg, I mm4, w mm", dm, I, w)
        prikaz(naziv + " kg, N, 1.5N, Nm, 1.5Nm, W", *pogon(105 + DS + dm))
    if not (isclose(pogon(105)[1], 1465.05) and isclose(DS, 7.7298)
            and isclose(krak(0, 0)[0], 9.1728) and isclose(krak(92, 9)[0], 4.00608)
            and krak(0, 0)[2] < krak(92, 9)[2] and 334 < c / 602**2 < 336 < fp):
        raise ValueError("Odstupanje od referentnih vrednosti R07")


if __name__ == "__main__":
    report()
