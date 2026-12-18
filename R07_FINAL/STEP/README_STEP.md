# DC-001 R07 · Probni STEP sklop

**KONCEPT ZA PREGLED · NIJE ZA IZRADU**  
Otvori **DC001_R07.stp** kao sklop u milimetrima. AP214 sadrži celu geometriju u jednoj datoteci. Delovi su zasebni i imaju imena po instanci. Oznake NC, DC i PG označavaju pripadnost u jednom nivou sklopa. Izvoz nema izvorno stablo operacija, mehaničke veze ili tolerancije Inventora.

| Datoteka | Šta sadrži | Definicije | Instance |
|---|---|---:|---:|
| DC001_R07.stp | PG, NC i šest referentnih dozirnih mesta | 70 | 352 |
| DC001_PG_R07.stp | Podizač, ravna ploča i dva spuštena zadnja sedla | 32 | 61 |
| DC001_NC_R07.stp | Greda, klizači, stege i šest otvorenih gnezda | 15 | 141 |
| DC001_DC01_R07.stp | Izvadljiva glava prve stanice sa papučom i zastavicom | 23 | 25 |

Samostalni STEP podsklopovi koriste isti globalni koordinatni sistem kao glavni sklop. DC01 je na X = 200. Za ostalih pet referentnih glava primenjeno je pomeranje po X u koracima 300. U glavnom sklopu svih šest je već postavljeno. U imeniku Parts je 56 novih pojedinačnih definicija. Četrnaest prethodnih definicija zadržano je u R04_Greda/Parts. Pozicije_R07.csv navodi izvor, naziv instance i translaciju iz lokalnog koordinatnog sistema datoteke.

## Položaj pri izvozu

- Ploča je ravna na 1.590 mm od poda. Za d = 500 osa jarma je na 217,5, šina na 1.337, oslonac N05 na 1.282, gornji prihvat stuba na 1.727 i osovine su na X = 350 i 1.550. Visinska razlika prihvat–šina je 390. Ose svih cevi su na Y = 220.
- Sve glave naležu u gnezdu. Svih šest blokera je otvoreno po 12 mm. Vrh je na Z = 820, odnosno 20 mm iznad trake od 800. Uračunati unutrašnje dno i odstupanja ambalaže pre izbora krajnje tačke. Kanister, traka, vodovi, merači i konačni ram su izvan ovog STEP sklopa.
- N04 je otvoren prema +Z. N06 je na glavi. Probni zahvat pri naleganju je 95, a na +50 ostaje 45. Geometrijski zazori služe za proveru načela. Tržišne modele CPC X01 i geometriju G01–G05 preuzima generator iz R04, zajedno sa zamenom za Zimmer X02. Umesto stare obujmice izrađeni su nova ploča N01 i klizno gnezdo. Zbirni optički snop između senzora N09 na Y = 258 i Z = šina + 62 je zamišljena osa. U STEP-u su samo tela senzora i zastavice. Detekcija celim snopom zahteva proveru optike i tolerancija.
- Donji delovi i osovina preuzeti su iz R04 koji uključuje geometriju R03. Referentni položaj izvoza R04 bio je otvor 10. Zato se pri h = 12 bloker, šipka i prsten dodatno pomeraju za 2 nadole. U zatvorenoj varijanti generator izostavlja slobodni oblik zaptivke. Jedan stvarni prsten po glavi ostaje stavka sastavnice.

## Razlika prema HTML skici

Za STEP je izvedena prolazna račva sa dve poluelipse spoja po površini i prolaznim prečnikom 29. Simbolična grana u HTML-u započinje na +140 od N05 pod 30° prema vertikali. Sa tim presekom i položajem osovinski i kosi kanal se preklapaju do oblasti gornjeg zaptivanja. U probnom STEP rešenju ose se seku na +90, a nagib je **22,2335° od vertikale unazad**. Centar krajnjeg priključka ostaje na Y = 150 i Z = N05 + 261,244. Osa priključka je promenjena. Sedište papuče na rukavcu, prelaz Ø32 na Ø41 i obod Ø50,5 su predlozi za proveru. Potvrditi standard, izvedbu račve, var, zaptivanje i postupak pranja. Ovaj presek ne potvrđuje izbor DN40.

Gornji most, priključci vazduha i cilindar su aproksimacije. Navojni spojevi imaju nominalne omotače. U08 prikazuje samo raspoloživ prostor i osne prihvate. Nisu definisane sve veze mosta, papuče, optike, kućišta i zaštite. Ploča PG, ležajevi, motor, prenos i IMT su probni gabariti sa lokalnim detaljima. Ovaj STEP još zahteva proveru svih spojeva, stvarnih orbitalnih putanja alata, nosećih veza, pritiska, opterećenja, bezbednog zaustavljanja i sudara u CAD-u. Detalji sa oznakom REF ne smeju poslužiti za naručivanje.

## Ponovno generisanje

Iz ovog imenika, nakon preuzimanja celog projekta sa R04_Greda, pokrenuti Python 3.10 ili noviji. Osnovni izvoz koristi samo standardnu biblioteku. Isti poziv obnavlja snimak u ovom imeniku. Drugačiji ulazi stvaraju poseban podimenik.

```text
python -B build07.py
python -B build07.py --d 0 --h 0
python -B build07.py --d 250 --h 0 --head 3 --z 50
python -B build07.py --d 250 --pitch 240
```

Parametar h važi za sve glave. Parametar z utiče samo na odabranu glavu. Dodatna stanja su statički digitalni primeri bez komande za rad mašine. Dopušteni ulazni opseg programa ne potvrđuje bezbedan hod.

**Izvršene provere** su zapisane u STEP_QA_R07.json i STEP_CHECK_R07.txt. Prva proverava oznake, veze, translacije, uparenost ivica i vrhove šest blokera. Dodatna provera iz R04_Greda/check_parts.py uz NumPy za 56 novih delova i glavni STEP proverava povezanost, orijentaciju i uzorkovanu geometriju. Od 70 definicija glavnog sklopa 68 ima analitičku proveru, a kolica i stega imaju samo topološku. Nisu izvršeni uvoz u Inventor i proračun kolizija u CAD jezgru.
