# Agrochemie · DC-001

Razvoj sklopa za progresivno punjenje kanistera od 5, 10 i 20 L. Revizija **R07** povezuje šest izmenljivih dozirnih cevi, nosač sa ručnim podešavanjem i vertikalni podizač sa jednom ravnom pločom.

**Koncept za konstruktorski pregled.** Pre proizvodnje treba potvrditi komponente, kolizije, sigurnosne funkcije i ponašanje na uzorcima.

## R07.5 • Preuzimanje

[Kompletan paket za drugi računar](https://github.com/aleksandar660-sudo/Agrochemie/raw/refs/heads/main/R07_FINAL/DC001_R07_Kompletan_paket.zip) · [Prijem i testovi](R07_FINAL/DC001_R07_Prijem.pdf) · [Crteži](R07_FINAL/DC001_R07_Crtezi.pdf) · [Proračun](R07_FINAL/IZVESTAJ.md) · [Generator za tri sklopa](R07_FINAL/Inventor/SKLOP.md)

Raspakuj ZIP i pokreni START.cmd. Za nastavak sa Git istorijom koristi klon.

## Pokretanje na Windowsu

Kloniraj repozitorijum jednom. U PowerShell-u iz željenog radnog direktorijuma pokreni sledeće naredbe.

```powershell
git clone https://github.com/aleksandar660-sudo/Agrochemie.git
cd Agrochemie
.\START.cmd
```

Za svaki sledeći pregled dvaput klikni **START.cmd**. Ako je lokalna grana main čista i povezana sa ovim repozitorijumom, pokretač preuzima izmene samo putem fast-forward ažuriranja. Ako nema veze ili postoje lokalne izmene, otvara postojeću kopiju. Ako koristiš ZIP, raspakuj ceo sadržaj i pokreni isti fajl. ZIP radi oflajn, bez automatskog osvežavanja.

Pregled radi i bez Inventora. Možeš i direktno otvoriti [DC001_R07_Pregled.html](R07_FINAL/DC001_R07_Pregled.html) iz lokalnog foldera u pregledaču. GitHub na stranici fajla prikazuje izvorni kod. Ako postoji glavni sklop DC001_R07.iam, pokretač nudi i otvaranje tog sklopa.

## Nastavak rada

- [Integrisani STEP](R07_FINAL/STEP/DC001_R07.stp) sadrži 352 pojave delova. [Uputstvo za model](R07_FINAL/STEP/README_STEP.md) opisuje probe, izvore i razlike u odnosu na skicu.
- [Probni iLogic generator](R07_FINAL/Inventor/README.md) odnosi se na mehanički deo podizača. Izvršavanje u Inventoru ostaje za proveru u birou.

- [HANDOFF.md](HANDOFF.md) opisuje stanje, šta je provereno i šta ostaje.
- [START_CODEX.md](START_CODEX.md) sadrži zadatak za samostalan nastavak i pravila za objavu.
- [01_ZADATAK_R07.md](R07_FINAL/01_ZADATAK_R07.md) definiše tri sklopa i red prvenstva ulaza.
- [PROVERE.md](R07_FINAL/PROVERE.md) sadrži rezultate proračuna i njegova ograničenja.
- [Provera_R07.py](R07_FINAL/Provera_R07.py) proverava tabelu sa 4.689 kontrolnih kombinacija. Iz korena pokreni `python R07_FINAL/Provera_R07.py --check`.

Stari STEP modeli i pregledi u R03–R06 služe kao ulazi. Za položaj pogona važi R07. Komercijalna dokumentacija ostaje izvan javnog projekta.
