"""DC-001 R07. Digitalna provera ravne ploče i spuštenih sedala, sve mere u mm.

Python 3.9+ bez dodataka. Ne povezuje se sa upravljačem. Opcija --check
poredi postojeću tabelu sa novim proračunom bez upisa na disk.
"""
import argparse
import csv
import io
from pathlib import Path

P, DEB, DNO, TRAKA = 1590, 20, 80, 800
K, E, H_RAD = 390, 220, 450
HOD, REZ = 500, 10
S = HOD + 2 * REZ
J0 = 80 + (85 + S + 59) + 38.5 + 60  # M16 uračunat u poslednjih 60
P_MIN = DEB + DNO + J0 + S + 40 + 40
CSV = Path(__file__).with_name("Hod_R07.csv")


def zahtev(uslov, opis):
    if not uslov:
        raise ValueError(opis)


def polozaj(d, z, h, p=P, k=K, e=E, duzina=H_RAD):
    """d spušta PG, z izdiže DC, h otvara bloker. Putanja šine je fiksna."""
    jaram = p - DEB - J0 - REZ - d
    sina = 1837 - d
    prihvat = sina + k
    n05 = sina - 55
    vrh = n05 - duzina + z - h
    zadnji_zid = e - 75 - 60
    return {
        "d": d, "z_glave": z, "h_blokera": h,
        "Z_jaram": jaram, "Z_prihvat": prihvat, "Z_sina": sina,
        "Z_N05": n05, "Z_vrh": vrh,
        "Razmak_prihvat_jaram": prihvat - jaram,
        "Zazor_jaram_dno": jaram - 40 - DNO,
        "Zazor_jaram_caura": p - DEB - 310 - 50 - jaram - 40,
        "Mesto_za_meh": prihvat - 38 - (p + 9),
        "Rezerva_meha": prihvat - 38 - (p + 9) - 60,
        "Y_krak_ploca": zadnji_zid - 15 - 60,
        "Y_greda_ploca": zadnji_zid - 60,
        "Y_kanister_kuciste": e - 150 - 60,
        "Z_vrh_iznad_trake": vrh - TRAKA,
    }


def tabela():
    zahtev(P_MIN == 1542.5 and P - P_MIN == 47.5, "Visinski lanac IMT")
    # Namerno loše konfiguracije. Isključivo numerička kontrola.
    zahtev(1200 - P_MIN == -342.5, "Prekratko kućište")
    zahtev(polozaj(510, 0, 0, k=0)["Rezerva_meha"] == -370, "Direktni prihvat")
    zahtev(polozaj(510, 0, 12, duzina=460)["Z_vrh_iznad_trake"] == 0, "Dodir trake")
    zahtev(polozaj(500, 0, 12)["Z_vrh_iznad_trake"] == 20, "Radna donja tačka")
    redovi = []
    for d in range(-REZ, HOD + REZ + 1):
        baza = polozaj(d, 0, 0)
        for z in (0, 2, 50):
            for h in (0, 10, 12):
                r = polozaj(d, z, h)
                zahtev(r["Z_jaram"] == 717.5 - d and r["Z_prihvat"] == 2227 - d,
                       f"Greška PG na d={d}")
                zahtev(r["Razmak_prihvat_jaram"] == 1509.5, f"Veza PG i NC na d={d}")
                zahtev(r["Z_vrh"] == 1332 - d + z - h, f"Pomeraj vrha na {(d,z,h)}")
                zahtev(all(r[n] == baza[n] for n in r if n not in
                           ("z_glave", "h_blokera", "Z_vrh", "Z_vrh_iznad_trake")),
                       f"Uticaj glave na nosač na {(d,z,h)}")
                redovi.append(r)
    zahtev(len(redovi) == 4689, "Broj kombinacija")
    for polje, cilj in {
        "Zazor_jaram_dno": 87.5, "Zazor_jaram_caura": 442.5,
        "Mesto_za_meh": 80, "Rezerva_meha": 20, "Y_krak_ploca": 10,
        "Y_greda_ploca": 25, "Y_kanister_kuciste": 10, "Z_vrh_iznad_trake": 10,
    }.items():
        zahtev(min(r[polje] for r in redovi) == cilj, f"Minimum {polje}")
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, delimiter=";", lineterminator="\n")
    writer.writerow(redovi[0].keys())
    writer.writerows([str(x).replace(".", ",") for x in r.values()] for r in redovi)
    return buf.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Uporedi CSV bez upisa")
    args = parser.parse_args()
    t = tabela()
    if args.check:
        zahtev(CSV.read_text(encoding="utf-8-sig") == t, "CSV odstupa od proračuna")
    else:
        CSV.write_bytes(t.encode("utf-8-sig"))
    print("R07 OK | 521 x 3 x 3 = 4689 | 3 negativna testa | " + CSV.name)
