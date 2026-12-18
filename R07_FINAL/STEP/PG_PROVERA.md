# DC-001 R07 · Provera STEP modela podizača i pokretne mase

**KONCEPT – NIJE ZA IZRADU** · 18.12.2026. · PG, ravna ploča, dva spuštena sedla

**Proveriti izbor pogona pre nabavke.** Zbir modelovanih pokretnih čeličnih delova PG daje 78,21 kg pri pretpostavljenih 7.850 kg/m³. Dodavanjem ranije procene od 51,77 kg za NC i šest punih DC dobija se **129,98 kg**. To je oko 25 kg više od početnih 105 kg za ceo sklop. Proračun je orijentacioni. Nova glava, gnezdo, stvarni prihvati, materijali i udeo pokretnih vodova još mogu znatno promeniti masu.

## Obim i metoda

Generator `pg07.py` je izvršen za spuštanje d = −10, 0, 250, 500 i 510 mm. Svaki slučaj ima 32 zasebne definicije delova i 61 pojavljivanje. Rezervni položaji služe isključivo za digitalnu proveru. Ugrađena kontrola je za svaki solid proverila po dve suprotno orijentisane upotrebe ivice.

Na zasebnom izlazu za **d = 500 mm** provera iz `R04_Greda/check_parts.py` ponovo je učitala STEP, proverila reference entiteta, topologiju ljuski, položaje ivica i površina i integrisala zapreminu po granici tela. **Prošlo je 32 od 32 definicije.** Provera se može ponoviti iz korena repozitorijuma uz Python 3.10+ i NumPy. U prazan direktorijum generisati samo PG da ostali sklopovi ne utiču na broj delova.

```powershell
python -B -c "import sys, pathlib; sys.path[:0]=['R04_Greda','R07_FINAL/STEP']; from pg07 import build_pg; v=build_pg(pathlib.Path('Proba_PG_500'),500); print(len(v),'pojava',len({a[0] for a in v}),'delova')"
python -B R04_Greda/check_parts.py Proba_PG_500
```

Spisak pojavljivanja iz generatora daje količinu za svaku definiciju. Za masu u kg pomnožiti zapreminu jednog dela u mm³, količinu i 7,85 × 10⁻⁶. Uključiti samo pozicije u sledećoj tabeli. Vrednosti su zaokružene posle sabiranja.

| Pokretna pozicija | Kom. | mm³ po komadu | kg ukupno |
|---|---:|---:|---:|
| Z01 šuplja osovina Ø50/29,7, L = 1.587,5 | 2 | 2.017.242 | 31,671 |
| Z02 profil jarma | 2 | 586.328 | 9,205 |
| Z02 centralni blok | 1 | 603.115 | 4,734 |
| Z03 gornji prihvat | 2 | 523.891 | 8,225 |
| Z03 spušteni krak | 2 | 797.295 | 12,518 |
| Z03 donja papuča | 2 | 109.966 | 1,726 |
| Z08 prihvat osovine na jarmu | 2 | 462.120 | 7,255 |
| Z10 klipnjača REF | 1 | 284.707 | 2,235 |
| Z11 spojnica REF | 1 | 18.661 | 0,146 |
| Z11 M16 REF | 1 | 6.434 | 0,051 |
| Z19 M8×75 REF | 12 | 4.707 | 0,443 |
| **Ukupno PG u proceni** | **28** | **9.963.087 zbirno** | **78,210** |

Gustina je jedna probna vrednost za poređenje. Pri 8.000 kg/m³ isti geometrijski zbir daje 79,70 kg. Nepokretni limovi, vođenje, kućišta, telo aktuatora i servo su izuzeti. Mehovi su deformabilni prikazi. Njihovu efektivnu pokretnu masu i silu sabijanja, unutrašnje pokretne delove aktuatora, ostali pribor i rotacione inercije treba posebno uneti prema potvrđenim podacima.

## Posledice po izbor pogona

Izvor za 51,77 kg je odeljak 2 u `R04_Greda/proracun.txt`. Ta revizija uključuje staru obujmicu, procenu gornje glave, sadržaj cevi i 0,8 kg po mestu za deo punog creva. Ne dodavati ih dvaput. Pri dovršavanju R07 zameniti ceo stari zbir stvarnim masama NC, šest DC i rezervama za spoljne priključke. Broj 105 kg iz P04 je početna procena celog tereta.

Za ilustrativnih 129,98 kg, ubrzanje 3 m/s² i dodatni otpor 120 N, sila je 129,98 × (9,81 + 3) + 120 ≈ **1.785 N**. Uz probni faktor 1,5 dobija se **2.678 N** prema ranijih 2.198 N. Potvrditi radnu tačku na 1.800 o/min, vršni i efektivni moment, kočenje, izdržljivost, zaštitu od pada, krutost sedala i reakcije čaura pre izbora opreme.

## STEP i pregled u HTML-u

- Oba prikaza koriste istu ravnu ploču na Z = 1.590, K = 390, E = 220, ose X = 350 i 1.550 i istu putanju jarma i šine. STEP dodaje provrte ploče, osovina i prihvata, šuplji jaram, izdvojene čaure i model prenosa.
- Za smeštaj bočnih M8 donja papuča u STEP-u je debela 20 mm. Njena donja ivica je 70 mm ispod ose šine. HTML prikazuje pojednostavljenu papuču 12 mm i ivicu 62 mm ispod ose šine. Na d = 510 STEP daje Z = 1.257, odnosno 37 mm iznad kote 1.220 za ambalažu visine 420. To je vertikalna razlika pre tolerancija. Pristup alatu i stvarni prostorni zazor treba proveriti na svakom formatu.
- Otvori, omotači navoja i prikazi komercijalnih delova su probni. Ostaju otvoreni izbor pričvršćenja osovina i kućišta, sposobnost donje papuče da prenese moment bez klizanja ili gnječenja G01 i kontrola opterećenja spojeva. Provera pojedinačnih tela ne potvrđuje odsustvo kolizija u sklopu, uvoz u Inventor ili ispravnost prototipa.
