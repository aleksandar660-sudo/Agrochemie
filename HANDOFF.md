# Agrochemie DC-001 · Primopredaja R07

**18.12.2026. · Koncept za proveru u mašinskom birou**

## Prvo otvaranje

Pokreni START.cmd iz korena projekta ili otvori [pregled R07](R07_FINAL/DC001_R07_Pregled.html) lokalno u Chrome-u ili Edge-u. Probaj „Dole“, zatim „Veza grede“ i „Bok“. Na „Gnezdo“ pogledaj +2, +50 i vađenje. Na „Ventil“ proveri 12 mm pri donjem radnom položaju. Pokretač ne pokreće mašinu. Iz ZIP-a radi bez mreže. Za osvežavanje koristi klon grane main.

Za nastavak u Codexu otvori ovaj korenski folder i predaj [START_CODEX.md](START_CODEX.md). Kompletan tehnički zadatak je [01_ZADATAK_R07.md](R07_FINAL/01_ZADATAK_R07.md). Sve putanje su relativne.

## R07.5 • Stanje pri predaji

**Koncept za biro.** [Paket](R07_FINAL/DC001_R07_Kompletan_paket.zip) se preuzima sa main. U raspakovanom folderu nema ugnježdene arhive. [Prvo čitanje](R07_FINAL/00_PROCITAJ_PRVO.md) sadrži spisak obnova. Glavni izlazi su [prijem](R07_FINAL/DC001_R07_Prijem.pdf), [crteži](R07_FINAL/DC001_R07_Crtezi.pdf), [osnovni STEP](R07_FINAL/STEP/DC001_R07.stp), [BOM](R07_FINAL/03_BOM_R07.csv), [izveštaj](R07_FINAL/IZVESTAJ.md) i [generator](R07_FINAL/Inventor/SKLOP.md). U Inventoru nije izvršen.

Aleksandre, za sledeću odluku pregledaj [varijantu A sa paralelnim bokovima](R07_FINAL/Varijante/REF_Bokovi.stp), dopunsko vođenje Ø6, graničnik h10, Z03 i nezavisno hvatanje tereta. Prvo rešiti prodor pri prekoračenju h13, silu pri zastoju i ponašanje pri kosom kontaktu. Proveriti namenske uzorke ambalaže i stvarni izlaz U03. Ne izdavati za proizvodnju.

**Prompt za nastavak** • Pročitaj AGENTS.md, HANDOFF.md, START_CODEX.md i zadatak R07. Kreni od 05_Testovi_R07.csv i stvarnih ograničenja iz IZVESTAJ.md. U zasebnom projektu Inventor 2026 pokreni pravilo iz Inventor/SKLOP.md, proveri T-A i veze na sklopu, sačuvaj dokaze i obnavljaj isporuke po etapama. Ostavi jednu ravnu ploču.

## Poreklo i revizije

- a688835 • R03 donji ventil, R04 delovi i geometrija, R05 smernice, R06 registri, loads.py i P04, osnovni STEP R07 i pilot PG.
- 804bc80 • uvoz i prostorne probe. b7a7ce4 • novi bilans. b24953c • iLogic i samostalni HTML. 23a809b • crteži, paralelni bokovi i matrica.
- R07.5 • grupisani BOM, prijemni PDF, uputstvo i ZIP. Tačan sadržaj je u R07_FINAL/Sadrzaj.txt. ZIP sadrži odabrane tehničke izvore, sa uklonjenim komercijalnim referencama u kopijama zadataka i loads.py. Ranije revizije i katalozi sa kontaktima nisu deo paketa. Za sve istorijske putanje koristiti repozitorijum. Spoljna SHA-256 suma uz ZIP, unutrašnja po fajlu.
- Osnovni STEP na d500 h12 sadrži 352 pojave. HTML je shema, sada sa U03 na 22,23° od vertikale i donjom papučom 20. Važe nove provere iz CAD.md i IZVESTAJ.md, ispred istorijskih napomena iz STEP i ODLUKE.md.

## R07.1 · Nezavisna geometrija

[CAD provere](R07_FINAL/CAD.md) obuhvataju uvoz, BOM, parove i dve izvedene konfiguracije. Pregledati graničnik h, N01 na krajevima i prostor za alat pre bilo kakvog zaključavanja.

## R07.2 · Opterećenje i upravljanje

[Izveštaj](R07_FINAL/IZVESTAJ.md) zamenjuje procene 105 i 129,98 kg. Radni REF 126,45 kg, sa faktorom 2609,73 N. Ø6 na 611 mm ne prolazi zastoj. Proveriti dodatno vođenje, h10, N08 +0,5, kosi udar i nezavisno hvatanje tereta.

## R07.3 · Inventor i pregled

[Generator](R07_FINAL/Inventor/SKLOP.md) ima proverene ulaze, bez izvršenja u Inventoru. Samostalni HTML prošao html_test.py u Edge 159.0.4402.55 van mreže. Provereni d −10/0/250/500/510, z 0/2/50/130/620, h 0/10/12, izbor X, E, granična upozorenja, rotacija i presek. Snimci u R07_FINAL/Slike. Slika koristi uprošćena tela.

## R07.4 · Prijem

[Šest listova](R07_FINAL/DC001_R07_Crtezi.pdf), [60 testova](R07_FINAL/05_Testovi_R07.csv) i [provera celog hoda](R07_FINAL/CAD.md). Prošlo 10, nije prošlo 11 uključujući negativne probe, nije izvršeno u celosti 39. Aleksandar treba da pregleda predlog paralelnih bokova, vođenje Ø6, ograničavanje h i uslove zaštite.
