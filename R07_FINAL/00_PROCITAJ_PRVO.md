# DC-001 R07.5 • Primopredaja za drugi računar

**KONCEPT – NIJE ZA IZRADU.** Raspakovati ceo paket u kratak folder i otvoriti [START.cmd](../START.cmd) na Windowsu ili [samostalni pregled](DC001_R07_Pregled.html) u pregledaču. Windows pokretač u čistom klonu proverava main, u paketu radi lokalno. START.cmd --check ispituje putanju bez otvaranja prozora.

1. [Prijem i 60 testova](DC001_R07_Prijem.pdf) i [šest listova sa presecima](DC001_R07_Crtezi.pdf) daju pregled za biro. [Izveštaj](IZVESTAJ.md) i [CAD dokazi](CAD.md) sadrže pretpostavke, otvorene odluke i granice važenja.
2. [Osnovni STEP](STEP/DC001_R07.stp) u mm prikazuje jednu ravnu ploču, d500, h12 na svih šest, z0. HTML menja ventil samo izabrane glave. [Probni STEP sa usklađenim bokovima](Varijante/REF_Bokovi.stp) ima h10 i N08 višu za 0,5. Obe datoteke su pojedinačni kompletni sklopovi. Ne sabirati ih.
3. [Parametri](02_Parametri_R07.csv), [70 pozicija](03_BOM_R07.csv), [352 pojave](BOM.csv), [spojevi](04_Spojevi_R07.md), [matrica](05_Testovi_R07.csv) i [bilans](Bilans.csv). U registru je nagib U03 prema horizontali 67,7665°, prema vertikali 22,2335°. PG_Mstub je kataloški par, BOM koristi geometriju. Za razliku od radnog bilansa, BOM ne uključuje korekcije kupljenih delova i dodatne rezerve. Tačka ili zarez u ulaznim registrima su decimalni znaci. Razdvajač je ;.
4. [Inventor 2026](Inventor/SKLOP.md) sadrži pravilo za IPT, IAM i poglede. Nije izvršeno u Inventoru. [Zadatak](01_ZADATAK_R07.md), [primopredaja](../HANDOFF.md) i [nastavak](../START_CODEX.md) čuvaju red prvenstva. Starije procene su istorijski ulazi. Važe IZVESTAJ.md, CAD.md i 05_Testovi_R07.csv.
5. U pregledu izabrati Gnezdo, +2, +50, Izvadi. Uključiti Ventil i menjati h. Posle resetovanja izabrati raster 240 za upozorenje na alat. Pomeriti pojedinačni X. Povratak na 300 vraća početne ose.

## Obnova u zasebnoj radnoj kopiji

Python 3.12 na Windowsu. Za nezavisni CAD korišćeni su cadquery-ocp 7.8.1.1.post1, vtk 9.3.1 i numpy 2.3.5. Za slike koristiti Playwright sa Edge, za PDF reportlab 4.4.9 i Windows Arial. Skripte obnavljaju istoimene rezultate, pa izmene čuvati odvojeno. Iz R07_FINAL redom pokrenuti sledeće.

~~~text
python -B Provera_R07.py --check
python -B Inventor/provera.py
python -B cad_ref.py
python -B putanje.py
python -B r03_ref.py
python -B servis.py
python -B racun.py
python -B registar.py
python -B html_test.py
python -B crtezi.py
python -B prijem.py
python -B var_qa.py
~~~

STEP se obnavlja prema [uputstvu](STEP/README_STEP.md) i CAD.md. Primer promene je python -B var_step.py --parallel --h 10 --flag 0.5. Za proveru bez izmene pokrenuti python -B paket.py --check iz klona ili raspakovanog paketa. Za novu arhivu koristiti python -B paket.py --build iz čistog klona sa istom strukturom. SHA256SUMS.txt u korenu arhive pokriva sadržaj. Spoljna suma stoji uz arhivu u repozitorijumu.
