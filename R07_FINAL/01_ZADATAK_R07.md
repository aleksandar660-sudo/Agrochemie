# DC-001 R07 · Ravna ploča i zajednički zadatak za Codex

**Za Codex · Omni Projekt · AGRO-CHEMIE · 18.12.2026.** Predmet su dozirna cev DC, nosač NC i podizač PG u jednom projektu za Autodesk Inventor 2026. Status je **koncept za proveru**. Zadržati progresivno punjenje u šest kanistera.

**Glavna izmena R07** je jedna ravna, nepokretna ploča iznad motora i električnog cilindra, na istoj visini celom širinom. Ukinuti centralnu grbu i oba stepenika. Transporter ostaje na 800 mm od poda. Ispitati visoke prihvate osovina sa dva spuštena zadnja sedla ispred ploče. Konstrukcija sedala i visina ploče još se biraju.

# Pokretanje zadatka

Radni direktorijum je koren repozitorijuma Agrochemie. Pročitati HANDOFF.md i START_CODEX.md za režim samostalnog rada. R05_Priprema/Zajednicki_zadatak/01_ZADATAK_ZA_CODEX.md od odeljka 1, izvori R03/R04 i R06_Integracija/Zadatak sa P04 su ulazi. Zajednički rezultati idu u R07_FINAL.

## Ulazi i red prvenstva

Direktorijum R06_Integracija/Zadatak sadrži 02–05, oba priloga P04 u IZVORI/06_PG_P04, tabele i skripte. Koristi IZVORI/02_R04/loads.py iz iste kopije. Sačuvaj originale neizmenjene. Sve je dostupno bez pristupa prethodnom razgovoru.

Važi R07, zatim neizmenjeni zahtevi 02_PARAMETRI.csv, 03_BOM.csv, 04_SPOJEVI.md i 05_TESTOVI.md iz R06, donji pogon iz P04, zatim zahtevi A–F iz R05 i originali. Uvodno čekanje PG iz R05 je završeno. Originalni 3D prikaz R06 služi samo kao referenca za ostale detalje. U svakom izvedenom dokumentu ukloni A1 sa povišenom sredinom iz aktivnih rešenja. Sačuvaj je samo kao odbačenu istoriju. U R05 oznaka odeljka A1 o gnezdu ostaje važeća.

Granica ovog posla je zavareni kosi dovod do ravni Tri-Clamp na U03. Ostaviti prostor za obujmicu, alat i izvlačenje glave. Creva, merači protoka, njihova greda i konačni ram pripadaju narednom zadatku. Za njih predati ravni, ose, opterećenja i potreban slobodan prostor. Nepoznate reakcije vodova navesti kao spoljašnje parametre. Ne uslovljavati ovu fazu njihovim izborom.

# PG · Jedna ravna ploča i dve osovine

X ide od levog kraja grede, Y od osa stubova ka transporteru, Z od poda nagore. Zajednički hod d je pozitivan nadole. Ploča R03P ima promenljivu gornju kotu P. Z09 označava prihvat pogona ispod iste ploče. Jedan pogon na X = 950, servo paralelno pozadi, remen i jaram u celosti ispod ploče. Kroz ploču nagore prolaze samo dve pokretne osovine X = 350 i 1.550. Kućišta sa po dve čaure postaviti ispod zajedničke ravni. Mehanizam podiže uvlačenjem. Jaram, osovine, sedla i greda imaju zajednički hod jedan prema jedan.

Prvo proveri iMotion IMT 050 sa vretenom 16 × 10, prenosom 1 prema 1 i potrebnim radnim hodom 500. Računski S = 520 uključuje po 10 mm mehaničke rezerve. Primer ravne ploče P = 1.590, debljine 20 i unutrašnjeg dna na 80 daje 1.490 mm prostora. P04 traži 80 + 664 + 38,5 + 60 + 520 + 40 + 40 = 1.442,5 mm. Ostaje 47,5 mm nakon planiranih 40 mm do dna. Pri tim pretpostavkama P mora biti najmanje 1.542,5 mm. Tačnu kotu izvesti iz CAD omotača, tolerancija i stvarnih prihvata. Navoj M16 × 1,5 dužine 32 ulazi u meru 60 samo jednom. Potvrditi kompenzacioni spoj, ramena, upuštanje u jaram i pristup alatu.

**Kritična veza Z03.** Na d = 510 osa šine je na Z = 1.327. Direktan prihvat u visini šine prelazio bi kroz ravnu ploču. Uz nepromenjenu putanju grede uporedi dve izvedbe spuštenog prihvata, na primer obrađenu konzolu i lakši ukrućeni sklop. Sa vrha svake osovine veza ide prema transporteru iznad ploče, pa se spušta ispred prednje ivice do zadnjeg sedla. Prihvat ne sme probiti ploču, prekriti šinu ili zahtevati bušenje G01. Proveri položaj vijaka, sabijanje mehova, uklanjanje svakog dela i pranje.

Za probu neka je K visinska razlika od ose šine do ose gornjeg prihvata. Donja ivica prihvata je probno 38 ispod njegove ose, gornja kota zaptivača P + 9, sabijeni meh 60. Uslov na d = 510 je K ≥ P + 9 + 60 + 38 − 1.327 + rezerva. Za P = 1.590 traži se 370 mm plus rezerva. Probno K = 390 ostavlja 20 mm. Osu gornjeg prihvata proveriti na Z = 1.717 do 2.237. Gornja ivica prihvata doseže 2.275 pre vijaka. Posebno dokazati punu servisnu visinu skidanja DC.

X i Y proveriti iz stvarnih preseka. Za E = 220 od stubova do ose cevi i lokalni prepust 75, lice G01 je na Y = 145, zadnji zid na 85. Ako je prednja ivica ploče Y = 60, do grede ostaje 25. Probni krak debljine 15 između Y = 70 i 85 ostavlja 10 do ploče. Svaki vijak, ojačanje, kućište, zaptivač i zastor ulazi u proveru. Zadnji obim kanistera pri 150 iza ose grla ima 10 do kućišta. To su dve odvojene provere. Izbačaj ostaje podesiv. Ne skraćivati ga na račun tog prostora.

## Kontrolne kote R07 u mm

Za P = 1.590 i K = 390 važe Z jarma = 717,5 − d, Z šine = 1.837 − d, Z prihvata = Z šine + K, Z oslonca N05 = Z šine − 55 i Z vrha = 1.332 − d + z_glave − h_blokera. Za drugo P izvesti Z jarma = P − 20 − 852,5 − d i ažurirati dužine. Razmak osa gornji prihvat–jaram je probno 1.509,5. Dužinu Z01 odrediti sa oba kraja i prihvatima. Ne koristiti 1.119,5 kao dužinu osovine.

| d | Jaram | Prihvat | Šina | N05 | Vrh pri h = 12 i z = 0 |
|---:|---:|---:|---:|---:|---:|
| -10 | 727,5 | 2237 | 1847 | 1792 | 1330 |
| 0 | 717,5 | 2227 | 1837 | 1782 | 1320 |
| 250 | 467,5 | 1977 | 1587 | 1532 | 1070 |
| 500 | 217,5 | 1727 | 1337 | 1282 | 820 |
| 510 | 207,5 | 1717 | 1327 | 1272 | 810 |

Kontrolni proračun je obuhvatio 521 položaj na 1 mm, sa z = 0, 2 i 50 i h = 0, 10 i 12. U 4.689 kombinacija proverene su formule, nezavisnost pomaka i stalni razmak osa. Minimalno ispod jarma ostaje 87,5. Donja ivica donje čaure je na 1.210 ako je njen centar 310 ispod donje strane ploče i dužina 100. Prema vrhu jarma ostaje najmanje 442,5 pre izbočina. Proveriti i telo IMT, prihvat, sve vijke i lokalne izreze. Ovo nije CAD analiza kolizija.

Pri d = 500 otvoreni vrh je probno 20 mm iznad trake. Od toga oduzeti stvarno unutrašnje dno, tolerancije i deformacije. Na d = 510 ostaje samo 10 mm do trake. Krajnje rezerve služe digitalnoj proveri. Uz fiksnu putanju šine i H_rad povećan sa 450 na 460 otvoreni vrh bi na d = 510 dodirnuo traku. Prikazati taj negativni test.

# DC i NC · Zahtevi koji ostaju na snazi

**DC** ima cev Ø32 × 1,5, H_rad probno 450, šipku Ø6 i R03 sa slepim M4, konusnim sedištem i O-ringom 2-118. Sačuvati geometriju R03 i odvojiv spoj bez varenja šipke. Metal u kontaktu sa proizvodom je AISI 316. Proveriti zazore, kanal, vođenje, izvijanje, zaptivanje i kompatibilnost sa proizvodom i pranjem. Nakon izvlačenja cele glave nagore osovina sa blokerom mora na stolu moći napolje nadole.

Potvrđeni su minimalno 6 bar vazduha na svim glavama i do 3 bar ispred blokera. Jedan protok, ventil otvori–zatvori, signal sa kompenzacijom zatvaranja. Proveriti očekivani pad pritiska posle gašenja pumpi i zaostalo kapanje. Kandidat ADVC-32-20-I-P-A sa podesivom spojnicom M6–Ø6 i uloškom ostaje za poređenje. Uporediti dve funkcionalno različite gornje glave i za obe odvojenu i integralnu papuču N06 na U02. Za sve četiri kombinacije dati presek, sile, hodove, pristup, masu, korake servisa i preporuku. DN40, tačan standard priključka, ugao, 10 ili 12 mm otvaranja i tip cilindra ostaju otvoreni.

**NC** ima G01 iz R04 dužine 1.900, profil 100 × 60 × 2. Dve MR12W dužine 880 od X = 60 do 940 i od 960 do 1.840. Po 22 rupe na koraku 40 i 20 od krajeva. Koristiti originalni presek i kolica MR12WN SU. Na svakoj šini su tri kolica i tri Zimmer HK1200MW. Proveriti zamenski model prema katalogu, pristup odozgo, raster, graničnike, skalu i stezanje. Početne ose su 200, 500, 800, 1.100, 1.400 i 1.700. Svaka se podešava zasebno. Izvesti dozvoljeni opseg i međusobne razmake. CPC/Zimmer su projektni kandidati. Ponuda 181e/26 navodi INA ili SKF i četiri mesta sa proširenjem. Ovde dimenzionisati šest.

**Slobodno izdizanje.** N04 i donji oslonac N05 ostaju na NC. N06 i zastavica N08 izlaze zajedno sa DC. Ženski lastin rep otvoren nagore bez ikakvog gornjeg osiguranja. Zimmer zaključava samo X. Pri z = 0 glava naleže sopstvenom težinom. Cilj je prekid snopa do +2, vođenje i zaklonjen snop do +50, zatim potpuno slobodno vađenje nagore. Otvaranje ventila ne menja stanje snopa. Pri udaru zaustaviti PG, blokirati punjenje, zadržati grešku i proveriti prisustvo i naleganje pre ponovnog starta. Pri 300 mm/s, 0,10 s odziva i 15 kočenja potroši se 2 + 30 + 15 = 47 mm. Preostalih 3 mm je pre tolerancija. Odrediti dozvoljenu ulaznu brzinu iz merenja i proveriti kosi udar.

# Provere i isporuka

Preuzmi 60 testova iz 05_TESTOVI.md i sačuvaj njihove identifikatore. T-G01–04 i T-G06–10 uskladi sa jednom pločom i novim osloncima. U T-G02 zadrži ravnu ploču na 1.200 kao negativni primer sa manjkom 342,5. U T-G03 proveri R07 sa spuštenim sedlom i direktnu vezu kao neuspešan primer. T-G05 je rezerva sa maticom u jarmu samo ako IMT ne može da se uklopi. T-H proveri do Tri-Clampa. T-I izračunaj sa novom masom i težištem. Ne prenosi rezultate stare skripte A1 kao dokaz za R07. Uvedi dodatne provere krutosti kraka, sudara na ivici ploče i skidanja meha. Priloži minimum, položaj i par delova za svaku proveru.

Proveriti obe osovine Tuli WH 50/h6 Ø50/29,7, četiri INA KS50-PP, zazore, vek, progib, lokalne reakcije i izvijanje. Proceniti masu novih sedala iz modela. Pri istim završecima dve osovine duže po 390 mm dodaju približno 7,73 kg prema 9,91 kg/m. P04 pretpostavlja 105 kg ukupno. Zameniti ovu vrednost zbirom iz BOM-a i spoljašnjim rezervama bez dvostrukog računanja. Proveriti moment na kolicima, stege, progib i uvijanje G01 na novim osloncima.

Za poređenje sa P04 uz 105 kg, 3 m/s² i otpor 120 N dobija se 1.465 N, odnosno oko 2.198 N sa faktorom 1,5. Pri 300 mm/s i koraku 10 potrebno je 1.800 o/min. Proveriti EMMT-AS i CMMT-AS iz P04, remen, inercije, vršni i efektivni moment, kočenje, gubitak energije, prekid remena, prostor za nezavisnu zaštitu tereta i servisni oslonac. Ne izdavati ove procene kao konačnu selekciju.

Formati 5, 10 i 20 L, visina do 420, grlo Ø48 i širina do 300 traže proveru na uzorcima. Za 10 L cilj je 300 kom/h, šest glava i 72 s po grupi. Pomak 1.800 pri 300 mm/s traje najmanje 6 s, računskih 6,5 s uz probne rampe. Sa 60 s punjenja ostaje 5,5 s ostalih radnji. Pri 10 L/min po glavi, 20 L i 12 s van punjenja rezultat je oko 164 kom/h. Potvrditi realna preklapanja.

**Samostalno završi fazu 1.** U novoj kopiji R07 objedini uputstvo, projektni zadatak, registar parametara, sastavnicu, spojeve, plan i rezultate provera, izvorne priloge, skripte i kratak prompt. Napravi parametarski probni sklop DC01 sa NC i PG, uporedne koncepte i šest referentnih gabarita radi provere opterećenja i prostora. Predaj rotirajući samostalni HTML sa ravnom pločom, presecima, kontrolom X, d, z i h, prikazom sudara i servisom. Izradi sve što ne zavisi od izbora glave, N06 i sedla. Prikaži otvorene odluke zajedno na kraju pre zaključavanja modela i umnožavanja šest konačnih instanci.

**Izlaz za Inventor 2026.** DC001_R07.iam povezuje DC001_DC_R07.iam, DC001_NC_R07.iam i DC001_PG_R07.iam. Po odobrenju istu DC instancirati šest puta. Obezbediti izmenjive IPT sa potpuno definisanim skicama, funkcionalne IAM veze bez dupliranja osovina, Thread i Tapped Hole, dubine, tolerancije, dosede, Hole & Thread Note i asocijativni IDW ili Inventor DWG. Proveriti izmenu parametra i povratak, ažuriranje crteža i BOM-a. Izvesti PDF, STEP sklopa i delova, izometriju, tri pogleda, detalje, preseke i eksplodirani prikaz. Ako Inventor nije dostupan predati API/iLogic generator sa uputstvom i dnevnikom i sve dostupne neutralne provere. Svaki test dobija status PROŠAO, NIJE PROŠAO ili NIJE IZVRŠEN sa dokazom. Sačuvati revizije, proveriti ZIP u praznom folderu. **KONCEPT – NIJE ZA IZRADU.**
