# DC-001 R06 · Spojevi, baze i servis

**KONCEPT – NIJE ZA IZRADU.** Označavanje je iz [registra delova](03_BOM.csv). Kolone sa otvorenim vrednostima popuniti rezultatima provere za izabranu izvedbu. Ne dodeljivati nasumične klase doseda ili tolerancije. Za sve položaje proveriti pristup za montažu, čišćenje, izvlačenje i zamenu potrošnih elemenata.

## 1. NC · Sklop nosača dozirnih cevi

| Par i baza | Veza i kretanje | Šta definisati i proveriti |
|---|---|---|
| G01/G02/G03/G05, lice grede Y = 0 | Postojeće postolje R04 sa krajnjim pločama G02. Šine u X. VG1 pričvršćuje šine, VG2 graničnike G04. | Ne menjati geometriju. Proveriti referentno lice, pristup pričvršćenjima i položaj oba kraja dostupnog hoda. |
| X01/G05 i X02/G05 | Translacija po X kada je stega otpuštena. U radu X je zaključan. | Uskladiti montažne ravni, proveriti kraj i spoj šina, ručni prilaz odozgo, sile creva i držanje stege. G04 zaustavlja nosač pre silaska sa šine. |
| N01/X01 preko V01 | Četiri M3 iz N01 u X01, raster 15 × 28 mm u X/Z. | Probna debljina ploče 7 mm i M3 × 10 daju 3 mm nominalno samo bez upuštanja i podložaka. Ponoviti za stvarni paket. Proveriti dubinu, dno, zahvat, glavu vijka i ključ. |
| N01/X02 preko V02 | Četiri M3, raster 13 × 30 mm. Centar 40 mm levo od centra X01. | Proveriti katalošku dubinu i prilaz alatu zasebno. Kataloški M3 ne dobija automatski klasu M4 iz pilota. |
| N04/N01 i N05/N01 | Kruta veza na strani NC ili integralna obrada, po izboru nakon poređenja. | Zajednička baza, normalnost ravni oslonca na Z, oticanje, izlaz glodala i pristup vijcima. N05 prenosi težinu. Oslonac ne sme sužavati izlaz. |
| N07/N04 ako se koristi | Zamenljivi umeci bez pomeranja prema NC. | Materijal, habanje, temperaturno širenje, zamena i zadržavanje umetka van putanje DC. Za integralnu izvedbu izostaviti posebnu stavku. |

## 2. Granica NC ↔ DC

| Par i baza | Veza i kretanje | Šta definisati i proveriti |
|---|---|---|
| N04/N06 | Zajedničke srednje ravni i pravac Z. Stalan presek duž klizanja. U zahvatu vođeno izdizanje po +Z. | Zazor na bokovima i dnu, dužina stvarnog preklopa, paralelnost i ulaz profila. Proveriti najmanji i najveći zazor, kosu silu na vrhu cevi i zahvat na +50 mm. Iznad toga omogućiti slobodan izlaz. |
| N05/rame DC | Jednostrani kontakt pri z_glave = 0. | Izdizanje razdvaja oslonce bez otvaranja stege. Ne vezivati ravni trajnim Mate koji blokira servis. Nema krajnjeg ograničenja na +50 mm. Pri povratku proveriti pun oslonac. |
| N08/N09 | Beskontaktno. Zastavica na DC, zajednički snop uz gredu po X. | Odrediti širinu snopa, rastojanje, tolerancije i dužinu zastavice. Pri z = 0 snop ostaje slobodan, do +2 mm zaklonjen, zatim do +50 mm neprekidno zaklonjen. Izvađena glava zahteva posebnu proveru prisustva. |
| DC/R01 i P02/razvod | Proizvod i vazduh povezani tokom udara. | Rezerva petlje, minimalni radijus i sile sa punim i praznim crevom. Pri servisu posle bezbednog rasterećenja odvojiti priključke na glavi. Potvrditi da nijedan vod ne zadržava DC. |

## 3. DC · Sklop dozirne cevi

| Par i baza | Veza i kretanje | Šta definisati i proveriti |
|---|---|---|
| N06/U02 i N08/DC | Ostaju zajedno pri vađenju. | Uporediti zasebnu papuču na spoljnoj bazi sa integralnim profilom. U prvoj varijanti dokazati debljinu zida, pristup alatu, pozicioniranje i prenos momenta bez prodora u mokru zonu. U drugoj prikazati obradivost i zamenu u slučaju habanja. Zastavicu vezati za telo, van putanje klipnjače. |
| U01/D03 i U01/U02 | Zajednička osa Ø32 × 1,5 sa sedištem R03. Zavar sedišta je polazna osnova. Gornju vezu predložiti. | Prikazati pripremu ivica, simbol, redosled varenja i kontrolu korena, deformacija, koncentričnosti, čišćenja i završne obrade. Ne variti D02. Za precizne površine predvideti proveru posle varenja. |
| U03/U02 i U03/R01 | Kosi zavareni ulaz sa rastavljivim Tri-Clamp spojem. | Proveriti unutrašnji prelaz, položaj vara, pristup ručici, zaptivku i skidanje. Potvrditi standard oba nastavka. Ne određivati DN samo prema spoljašnjem obodu. |
| D04/D03 i D04/D02 | Vođica na ramenu sedišta. Klizanje D02 po osi. | Ø28 u nominalnom džepu Ø28,10 i Ø6 u Ø6,20 su mere R03. Predložiti aksijalno zadržavanje vođice uz mogućnost sklapanja posle zavarivanja. Dokazati put ugradnje i uklanjanja bez zatvaranja prolaza ili izmene R03 bez saglasnosti. |
| D01/D02 | Rame naleže na čelo B. Centriranje i slepi M4. | Vidi detalj ispod. Predložiti servisno osiguranje protiv odvrtanja i zaribavanja kompatibilno sa proizvodom. |
| D05/D01 i D01/D03 | Prsten u kanalu na konusu. Pomak h_blokera nadole otvara ventil. | Proveriti sabijanje sa tolerancijama, metalni oslonac, oštre ivice i put zamene. Slobodan prsten u zatvorenom preseku ne predstavlja deformisanu zaptivku. Obeležiti uslove prikaza i zadržati količinu jedan. |
| U04/U05/U06 prema U02 i D02 | Gornje vođenje, klizna zaptivka i prihvat curenja. | Predložiti pričvršćenje i servisni prilaz. Dati dosed uloška, tolerancije, hrapavost osovine, bacanje i način zaštite zaptivne ivice pri demontaži. Proveriti hemijsku otpornost i odvođenje eventualnog curenja. |
| P01/U07/U02 | Koaksijalan pogon, klipnjača nadole. | U Festo varijanti proveriti raster 32,5 × 32,5, tip montaže, naleganje glava vijaka, ključ i prostor za dva G1/8. Proveriti P02 i eventualne P03 u svim položajima. Za alternativu koristiti njen stvarni katalog. |
| P01/U08/D02 i U09 | U08 prenosi oba smera. U09 može da ograniči samo relativno otvaranje ventila. | U Festo varijanti razraditi unutrašnji M6 klipnjače, potrebni zahvat i rezervu do dna, podesiv spoj sa Ø6, centriranje, male nesaosnosti i osiguranje od odvrtanja. Ø6 ne znači automatski M6. Predvideti rasterećenje pri zaglavljenom blokeru. |

## 4. R03 · Detalj navoja D02/D01

Čelo B je kontaktna površina ramena osovine na blokeru. Dubine rastu od B ka spoljnom dnu blokera. Meriti lokalno od B bez obzira na položaj sklopa. Aksijalne mere su u mm.

| Geometrija | Vrednost | Zahtev |
|---|---:|---|
| D02, centriranje | Ø4,98 × 2,50 | Rame Ø6 na B, kraj osovine na 8,50 od B. |
| D01, centriranje | Ø5,00 do 3,50 | Nominalno 0,02 po prečniku i 0,01 po strani. Potvrditi stvarne tolerancije i koaksijalnost. |
| D02, Thread | M4 × 0,7 | Zona Ø4 od 2,50 do 8,50 pre odbijanja fazete i izlaza. Dokumentovati smer, odabranu početnu ivicu, dužinu i izlaz. Ne unositi 6 mm kao dokaz punog profila. |
| D01, Tapped Hole | M4 × 0,7 | Početna ravan je stepenik na 3,50. Ciljna dubina navoja od B je 9,00, lokalno 5,50. |
| D01, predbušenje | Ø3,30 | Cilindrični deo do 11,50 od B, odnosno 8,00 od stepenika. Uz probnih 118° vrh je na oko 12,49, preostalo dno oko 2,01. |
| Aksijalne rezerve | 1,00 i 0,50 | Od kraja centriranja D02 do stepenika D01 i od vrha D02 do 9,00. Proveriti izlaz alata, uvod i nepotpune navoje. |

**M4 je polazni spoj.** Korak 0,7 je radna specifikacija R03. Desni smer, spoljna 6g i unutrašnja 6H su probne postavke pilota. Potvrditi podatke u lokalnoj tabeli navoja i tehnološku izvodljivost. Nominalno preklapanje je 8,50 − 3,50 = 5,00 mm. Za nosivost koristiti stvarni zahvat punih profila.

Ako geometrijski prikaz unutrašnjeg navoja koristi Ø3,30, prividni presek sa spoljnom Ø4 proveriti pojedinačno samo u zajedničkoj navojnoj zapremini na dubinama 3,50–8,50 od B. Prikaz dva cilindra Ø4 iz STEP-a i prikaz Ø3,30 u IPT-u mogu dati različite nalaze. Odvojiti rame, centriranje, fazetu, izlaz i dno. Ne izostavljati ceo par iz analize.

Za M3, M6, G1/8 i sve dodatne navoje voditi poseban zapis za svaki par. Navesti standard, veličinu, korak ili broj navoja po inču, smer, klasu, baze, predbušenje, način zaptivanja gde je relevantno, dubinu, izlaz, stvarni zahvat i izvor. Kod kupljenih delova proveriti katalog ili uzorak. Otvorene stavke ne popunjavati podacima sa M4.

## 5. Servisna provera

Prikazati sklapanje odvojenih celina i redosled ugradnje vođica, zaptivki, osovine i spojnice. Na mestu rada, posle bezbednog zaustavljanja i rasterećenja, odvojiti samo dovode koji sprečavaju vađenje. Izvući ceo DC pravo nagore uz zaključan NC. Na stolu odvojiti U08 i izvući D02 sa D01 nadole. Zameniti D05. Vratiti osovinu bez oštećenja zaptivke, obnoviti podešavanje i proveriti naleganje, hod i nepropusnost. Pri vraćanju DC na NC proveriti orijentaciju izvoda, visinu vrha i optiku.

## 6. PG ↔ NC ↔ DC · Zajedničke baze i spojevi

**A1 je izabrana za probu prostora.** Navodi R01 i rama u odeljcima 1–5 su uslovi za kasniju integraciju prema odeljku 6.4. Proizvodne kote, izbačaj, detalji prihvata, zaštita i dobavljačka izvedba ostaju otvoreni. Zadržati izvorne modele. U krovnom IAM-u povezati tri sklopa preko zajedničkih radnih ravni i osa. Svaki stub Z01 modelovati jednom. U odvojenom prikazu PG koristiti presek na visini platformi. Dužina stubova u modelu ostaje puna.

### 6.1. Položaj i smerovi

Sve kote su u mm. Globalna nula X je levi kraj grede, Y = 0 je ravan osa stubova, +Y prema transporteru. Visina Z je od poda, +Z nagore. Lokalno Z = 0 iz P04 je vrh bočnih platformi na probnom Z = 1.200. Lokalno Y = 0 i Z = 0 u NC ostaju prednje lice G01 i osa šine iz odeljka 1.

| Baza | Veza i proba |
|---|---|
| X | Sredina pogona je X = 950. Ose stubova imaju X = 950 ± razmak/2. Proba sa razmakom 1.200 daje 350 i 1.550, prepuste po 350. Minimalni zadati razmak je 800. Pozicije DC računati od levog kraja grede. |
| Y | Izbačaj E je parametar za proveru, probno 220. Osa cevi je na globalnom Y = E. Lice G01 je na Y = E − Y_cev. Za lokalno Y_cev = 75 lice je na 145, zadnji zid na 85. Svi delovi NC se transformišu zajedno. Po promeni E ili Y_cev ponovo proveriti Z03, gnezdo i priključke. |
| Z | Parametar d je spuštanje od gornje radne tačke, od 0 do 500. Za probni hod 520 proveriti i d = −10 i 510 kao mehaničke granice. Vrh trake je na 800. Pri d = 500 probna visina zatvorenog vrha iznad trake je q = 32. |
| N05 | Probno Z_oslonac = −55 u NC i H_rad = 450. Pri postavljanju početne geometrije dobija se Z_šine(d) = 800 + q + H_rad − Z_oslonac + 500 − d. Za ispitivanje izmene H_rad držati već određenu putanju šine i gornje baze nepomerene. Ponovo izračunati q kao rezultat. |
| DC | Z_N05 = Z_šine + Z_oslonac. Z_vrha = Z_N05 − H_rad + z_glave − h_blokera. Sabirati svaki pomak samo jednom. P01 menja samo unutrašnji hod ventila. Pri d = 500, z_glave = 0 i h_blokera = 12 otvoreni vrh je 20 iznad trake. Pri d = 510 ostaje 10. Za zazor do unutrašnjeg dna oduzeti izmerenu kotu dna prema traci, tolerancije i deformacije. |

### 6.2. Sastavljanje i opterećenje

| Par i pripadnost | Funkcija | Šta projektovati i dokazati |
|---|---|---|
| R03P / Z09 | R03P je nepokretna referenca priključnih ploča i potrebnog prostora. Konačan ram se razrađuje zasebno. Z09 pripada PG i nosi pogon. | A1 ima dve bočne platforme na 1.200 i zatvoreno centralno povišenje za 390 do kote 1.590. Debljine su probno po 20. Između platformi ostaviti slobodnu unutrašnju zapreminu za pogon. Puna ploča na 1.200 bi presekla telo Z10. Zadati reakcije pri vuči i kočenju, zahteve za krutost prihvata, servis i odvod. Konačnu proveru rama i zatvaranja kućišta preneti u zaseban sklop. |
| Z04 / R03P, Z05 / Z04 | Dva nepokretna kućišta pod bočnim platformama. U svakom dve čaure, ukupno četiri. | Centri čaura su probno 60 i 310 ispod donje ravni platforme. Za INA KS50-PP Ø50 × Ø75 × 100 proveriti dosed H7 prema katalogu i uslovima rada, aksijalno zadržavanje, poravnanje kućišta i kontrolu paralelnosti pod opterećenjem. |
| Z01 / Z05 / Z06 / Z07 | Samo dve pokretne osovine prolaze nagore. Z06 štiti oba prolaza. Dva meha Z07 prate hod. | Za Tuli WH 50/h6 Ø50/29,7 potvrditi površinu, krajnje obrade i kontakt sa čaurama. Proveriti vučnu silu i bočnu reakciju meha, sabijanje, istezanje, odvod i zamenu. Čaure, zaptivke i mehovi ne smeju postati mehanički graničnici. |
| Z01 / Z08 / Z02 | Oba donja kraja su vezana za isti kruti donji jaram. Z08 pripada PG. | Razraditi prihvat šupljeg stuba sa centriranjem i prenosom sile u oba smera. Proveriti lokalno gnječenje zida, otpor izvlačenju, pristup vijcima, ugao stubova i izbočine iznad jarma prema Z04. |
| Z01 / Z03 / G01 | Dva zadnja sedla Z03 ostaju u PG. Za probu obuhvataju G01 na X stubova bez prerade grede. | G01 je 100 × 60 × 2. Krajnje ploče G02 ostaju na krajevima. Kotirati oslone površine, centriranje, naleganje, prenos momenta, pritezanje i alat. Proveriti klizanje i lokalno gnječenje profila, uvijanje, poravnanje šina i slobodan hod N01, X01 i X02. Bez bušenja ili varenja G01 u ovoj probi. |
| Z09 / Z10 / Z11 / Z02 u A i A1 | IMT 050 je fiksiran za Z09. Klipnjača je usmerena nadole. Uvlačenje podiže jaram. | Z11 prenosi aksijalnu silu uz kompenzaciju malih nesaosnosti. Dokazati stvarni prostor zgloba, naleganje i zahvat M16 × 1,5. Probna dužina navoja od 32 mm već je uračunata u vezu od ramena do ose jarma. Prikazati upuštanje spoja u jaram i proveriti bokove i alat. |
| Z09 / Z16 / Z14 / Z15 / Z02 u B | Alternativa sa rotirajućim vretenom među osloncima i maticom u jarmu. | Umesto Z10 i Z11 uvesti Z14–Z16. Proveriti radijalne i aksijalne oslonce, razmak, centriranje matice, kritičan broj obrtaja, izvijanje, radni vek i prolaz jarma pored serva u dubini. Varijante se međusobno isključuju. |
| Z12 / Z13 / pogon | Jedan paralelan Festo EMMT-AS i remenski prenos. Telo serva miruje. CMMT-AS je E01 u elektroopremi. | Proveriti adapter, remenice, raster, zatezanje i zaštitu remena, opterećenje ležajeva, smer kretanja, kablove, inercije i radnu tačku. Prenos 1 prema 1 i korak 10 su probni. Za 300 mm/s dobija se 1.800 o/min vretena. |
| Z17 / teret / ram i Z18 / ram | Prostor za nezavisnu zaštitu od pada na strani tereta i odvojeni mehanički servisni oslonac. | Odrediti nosivost i način oslanjanja prema proceni rizika. Proveriti prekid remena, gubitak energije i pristup osloncu bez ulaska pod nepodržan teret. Motorna kočnica zavisi od ispravnosti prenosa. |
| Z19 / svi spojevi PG | Dodatni vijci, centriranja i osiguranja PG. | Razložiti po stvarnim parovima i količinama. Uskladiti navoje sa odeljkom 4, klase, dozvoljeno pritezanje, dosede, servisni prilaz i redosled poravnanja pre konačnog stezanja. |

U krovnom IAM-u pogoniti samo jedan zajednički stepen slobode po Z. Promena d za +1 spušta Z02, oba Z01, oba Z03, NC i nalegle DC za 1. U pokretnom sklopu ostaviti dostupne unutrašnje stepene slobode. Proveriti da dva stuba ne daju suvišne ili protivrečne veze. U fizičkoj montaži izmeriti silu pokretanja i otpor kroz ceo hod posle poravnanja, pre i posle priključenja pogona. U proračun mase uneti pokretne delove samo jednom. Procena od 105 kg obuhvata ceo pokretni teret.

### 6.3. Kontrolne kote za A1

Izvori su [proračun visina](Provera_R06.py) i [tabela hoda](Hod_R06.csv). Prihvat Z09 ima probno donje lice centralne ploče na 1.570. Z_jarma = 1.570 − (842,5 + 10 + d). Za Z01 koristiti razdaljinu između stvarnih prihvata plus dodatke krajeva. Razlika šina–jaram od 1.119,5 je kontrolna mera kretanja.

| d | Osa jarma | Osa šine | N05 | Zatvoren vrh | Vrh jarma do čaure | Dno jarma do unutrašnjeg dna |
|---:|---:|---:|---:|---:|---:|---:|
| −10 | 727,5 | 1.847 | 1.792 | 1.342 | 52,5 | 607,5 |
| 0 | 717,5 | 1.837 | 1.782 | 1.332 | 62,5 | 597,5 |
| 250 | 467,5 | 1.587 | 1.532 | 1.082 | 312,5 | 347,5 |
| 500 | 217,5 | 1.337 | 1.282 | 832 | 562,5 | 97,5 |
| 510 | 207,5 | 1.327 | 1.272 | 822 | 572,5 | 87,5 |

- Centralno je raspoloživo 1.490 do unutrašnjeg dna na 80. Potrebno je 1.442,5 sa donjim zazorom 40. Preostaje 47,5. A na ravnoj ploči ima manjak 342,5. B na ravnoj ploči ima probni višak 20.
- Gore kod stubova ostaje 52,5 do kraja čaure pre kućišta i prihvata. Kod pogona do vrha jarma ostaje probno 30,5 od nosa cilindra i 20 od ramena klipnjače. Proveriti Z08 i Z11 u različitim presecima.
- Dole na d = 510 najniža ravan G01 je 77 iznad platformi. Uz probnih 60 za sabijeni meh ostaje 17 pre korekcije prema stvarnom prihvatu. Proveriti odvojeno presek kroz stub i sedlo, jer se njihove osnove razlikuju od osnove grede.
- Po Y ostaje 60 od obima stuba do zadnjeg zida G01. Od probne prednje ivice povišenja Y = 60 do zadnjeg zida G01 ostaje 25. Ako je udaljenost od grla do zadnje strane kanistera 150, do kućišta ostaje samo 220 − 60 − 150 = 10. Za svaki format proveriti stvarne mere, orijentaciju, ekscentricitet, ogradu i vijke.

### 6.4. Dovod, udar i ponovni start

**Granica isporuke DC je priključak Tri-Clamp na U03.** Creva R01, merači protoka i konačni ram čine zaseban sklop. U ovoj reviziji kotirati osu, položaj i smer priključka, ravni spajanja, prostor za stezanje i skidanje obujmice i slobodan izlaz DC. Ostaviti za proveru standard obe polovine i zaptivku. U računu rezervisati reakcije i masu priključenih vodova. Ne sabirati isti uticaj dva puta. Drugu polovinu priključka, stvarne putanje i sile punih i praznih creva proveriti pri integraciji zasebnog sklopa. Tada dokazati da vodovi tokom udara ne koče izdizanje i da se pri servisu mogu odvojiti bez otpuštanja gnezda.

N08 prati telo DC. N09 prati NC. Pri izdizanju bilo koje glave prekid snopa traži zaustavljanje zajedničkog PG, blokadu punjenja i zadržavanje greške. Pri brzini 300 mm/s, signalu na 2 i probnom kočenju od 15, odziv 0,10 s troši ukupno 47 od 50 vođenog izdizanja. Preostala 3 su pre tolerancija. Izmeriti odziv i put do mirovanja pod opterećenjem, odrediti dozvoljenu brzinu ulaska, proveriti kosi kontakt i mogućnost uklinjavanja. Obezbediti slobodno vađenje nagore. Pre ponovnog pokretanja proveriti zasebno prisustvo, potpuno naleganje svih aktivnih glava i stanje priključaka.
