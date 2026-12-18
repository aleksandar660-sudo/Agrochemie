# Agrochemie DC-001 · Primopredaja R07

**18.12.2026. · Koncept za proveru u mašinskom birou**

## Prvo otvaranje

Pokreni START.cmd iz korena projekta ili otvori [pregled R07](R07_FINAL/DC001_R07_Pregled.html) lokalno u Chrome-u ili Edge-u. Probaj „Dole“, zatim „Veza grede“ i „Bok“. Na „Gnezdo“ pogledaj +2, +50 i vađenje. Na „Ventil“ proveri 12 mm pri donjem radnom položaju. Pokretač ne pokreće mašinu. Iz ZIP-a radi bez mreže. Za osvežavanje koristi klon grane main.

Za nastavak u Codexu otvori ovaj korenski folder i predaj [START_CODEX.md](START_CODEX.md). Kompletan tehnički zadatak je [01_ZADATAK_R07.md](R07_FINAL/01_ZADATAK_R07.md). Sve putanje su relativne.

## Stanje pri predaji

**Prvo otvori [DC001_R07.stp](R07_FINAL/STEP/DC001_R07.stp) u Inventoru kao sklop, u mm.** Neutralni AP214 koncept ima 352 pojave i 70 definicija. [Uputstvo za STEP](R07_FINAL/STEP/README_STEP.md) opisuje zasebne DC01, NC i PG, otvor 12 mm na svih šest mesta i izvore. [Pilot iLogic](R07_FINAL/Inventor/README.md) priprema parametarske delove podizača. Izvršavanje u Inventoru i izrada celog nativnog modela tek slede.

**Merodavan je STEP za probne detalje.** U HTML skici dovod je 30° od vertikale, u STEP-u 22,23° sa nepromenjenim centrom spoja radi prolaza kanala ispod gornje zaptivke. Donja papuča je probno 20 mm zbog bočnih M8, skica prikazuje 12 mm. Na d = 510 u STEP-u ostaje 37 mm vertikalne razlike prema vrhu ambalaže. To nije izmeren prostorni zazor.

**Pre izbora motora proveri masu.** [Procena iz zapremina](R07_FINAL/STEP/PG_PROVERA.md) daje oko 78,21 kg samo za pokretne delove PG pri pretpostavci gustine čelika. Sa starom procenom NC i DC zajedno je oko 130 kg umesto polaznih 105 kg. Ponoviti prema stvarnim materijalima i komponentama. [Poređenje varijanti](R07_FINAL/ODLUKE.md) obuhvata rizik izvijanja Ø6 pri zaglavljenom blokeru. Ispitati efektivnu dužinu, vođenje i ograničenje sile pre proizvodnje.

- **R07** sadrži interaktivni prikaz, probni proračun i zadatak. Provereno je 4.689 kombinacija položaja i tri namerno neuspešna primera. Rezultati su u [PROVERE.md](R07_FINAL/PROVERE.md). Geometrijski prikaz koristi prethodne CAD elemente i pojednostavljene omotače novih delova. Otvoreni zadaci su potvrda celine u Inventoru, provere stvarnih delova i prototip.
- **PG** ima jednu ravnu ploču iznad kompletnog pogona. Grba ranije označena A1 je odbačena. Transporter ostaje na 800. P = 1.590, K = 390 i E = 220 su vrednosti za probu. Greda ide ispred ploče. Dva nova zadnja sedla povezuju je sa osovinama preko ivice. Ostaje nominalno 10 mm po dubini između kraka i ivice, 20 mm vertikalne rezerve iznad sabijenog meha. Proveriti vijke, ukrućenja, položaj kućišta i odstupanja.
- **NC** zadržava G01 i dva CPC segmenta. Šest nezavisnih X položaja zaključava se pomoću Zimmer stega. Otvoren lastin rep vodi glavu po Z. Nema gornjeg osigurača. Pri udaru cilj je prekid snopa do +2 i vođenje do +50. Za trenutno stanje bez glave potrebno je zasebno potvrditi prisustvo.
- **DC** zadržava R03, šipku Ø6, O-ring 2-118 i konus. Proveriti stvarnu visinu dna, slobodan presek grla, sile i zaptivanje. Minimum je 6 bar vazduha, proizvod do 3 bar. Za 10 L cilj je 300 kom/h sa šest mesta. Aktuelna granica sklopa je kosi Tri-Clamp priključak. Creva, nosač merača i konačni ram slede kasnije.

## Izvori i otvoreni poslovi

1. [R05](R05_Priprema/Zajednicki_zadatak/01_ZADATAK_ZA_CODEX.md) definiše DC, NC i pravila Inventora. Pogon je dopunjen kroz P04. Staru uvodnu napomenu o čekanju PG zanemari.
2. [R06](R06_Integracija/Zadatak/) sadrži registre 02–05, izvorne komponente i [P04](R06_Integracija/Zadatak/IZVORI/06_PG_P04/). Plan ima 60 testova. Osvežiti kriterijume vezane za A1 prema R07. Status svakog testa mora imati dokaz.
3. [R04](R04_Greda/Za_pregled/) sadrži raniji STEP nosača, crteže i dokumentaciju. [R03](R03/) čuva donji sklop. Pregledi i arhive starijih revizija opisuju tadašnje stanje.
4. Uporediti konstrukcije gornje glave, spoja N06 i spuštenog sedla, premeriti stvarne komponente i izračunati novu masu. Izraditi izvorni probni model i komplet isporuka iz R07. Na ovom računaru standardna instalacija Inventora 2026 nije pronađena. Izbor za proizvodnju i potpisivanje ostaju za mašinski biro.

Za narednu primopredaju zabeležiti izmenu, dokaz provere, naziv izlaza i prepreke. Poslednja objavljena izmena vidi se u Git istoriji main.

## R07.1 · Nezavisna geometrija

[CAD provere](R07_FINAL/CAD.md) obuhvataju uvoz, BOM, parove i dve izvedene konfiguracije. Pregledati graničnik h, N01 na krajevima i prostor za alat pre bilo kakvog zaključavanja.

## R07.2 · Opterećenje i upravljanje

[Izveštaj](R07_FINAL/IZVESTAJ.md) zamenjuje procene 105 i 129,98 kg. Radni REF 126,45 kg, sa faktorom 2609,73 N. Ø6 na 611 mm ne prolazi zastoj. Proveriti dodatno vođenje, h10, N08 +0,5, kosi udar i nezavisno hvatanje tereta.

## R07.3 · Inventor i pregled

[Generator](R07_FINAL/Inventor/SKLOP.md) ima proverene ulaze, bez izvršenja u Inventoru. Samostalni HTML prošao html_test.py u Edge 159.0.4402.55 van mreže. Provereni d −10/0/250/500/510, z 0/2/50/130/620, h 0/10/12, izbor X, E, granična upozorenja, rotacija i presek. Snimci u R07_FINAL/Slike. Slika koristi uprošćena tela.

## R07.4 · Prijem

[Šest listova](R07_FINAL/DC001_R07_Crtezi.pdf), [60 testova](R07_FINAL/05_Testovi_R07.csv) i [provera celog hoda](R07_FINAL/CAD.md). Prošlo 10, nije prošlo 11 uključujući negativne probe, nije izvršeno u celosti 39. Aleksandar treba da pregleda predlog paralelnih bokova, vođenje Ø6, ograničavanje h i uslove zaštite.
