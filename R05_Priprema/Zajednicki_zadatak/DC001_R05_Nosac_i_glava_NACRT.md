# DC-001 R05 · Dozirna cev, nosač i pogon

**Omni Projekt · AGRO-CHEMIE · 18.12.2026. · NACRT zajedničkog zadatka za Codex**  
**KONCEPT – NIJE ZA IZRADU** · Radno okruženje Autodesk Inventor 2026.

## Stanje za nastavak

**Dogovorena su tri međusobno povezana sklopa.** Jedan zajednički zadatak i jedan paket idu Codexu nakon dopune podacima o pogonu. Sada sačuvati zahtev za sva tri sklopa bez pokretanja izrade. Detalji pogona stižu u zasebnom ulazu.

| Sklop | Granica i status |
|---|---|
| **DC · DC001_DC_R05.iam** · dozirna cev | Donji sklop R03 je osnova. Cev, ventil, gornje telo i dovod, spojnica i pneumatski pogon blokera. D01–D05, U01–U09, P01–P03 prema izboru, muški lastin rep N06 i zastavica N08. Sve izlazi nagore. Pre izbora uporediti varijante gornje glave i vezu N06/U02. |
| **NC · DC001_NC_R05.iam** · nosač dozirnih cevi | Greda i horizontalno vođenje iz R04, kolica X01, stega X02, ploča N01, ženski profil N04, donji oslonac N05, eventualni umetci N07 i vijci V01/V02. Koncept je usvojen. Najpre proveriti jedno mesto DC01, potom po odobrenju primeniti na šest. Nosač ostaje na gredi kada se DC izvadi. |
| **PG · DC001_PG_R05.iam** · pogon dozirnih cevi | Zajednički pogon podizanja i spuštanja NC sa glavama. Čeka se poseban opis pogona i njegove geometrije. Ne birati model aktuatora, hod, prenos, vođenje, motor ili mesta vezivanja na osnovu nepotpunih podataka. |

**Predložena organizacija za Inventor.** Jedan krovni `DC001_R05.iam` povezuje DC, NC i PG. On služi za montažu i provere, bez četvrte proizvodne celine. Svaki sklop ima nezavisan IAM, povezani crtež sa pozicijama, sastavnicu i STEP izvoz. Krovni prikaz ima objedinjene količine i veze. Registar [03_BOM.csv](03_BOM.csv) za sada navodi jedno mesto i zajedničke stavke odvojeno. Količine PG dopuniti iz narednog ulaza. Položaj V03 razložiti po konkretnim spojevima. Kombinovane funkcije u jednom IPT-u ne duplirati u BOM-u.

### Veze tri sklopa

- **PG prema NC.** Potvrditi nepokretnu bazu, pokretne prihvate, ose, rupe, nosivost i pristup alatu. Definisati smer +Z nagore, nultu ravan, radne i servisne položaje. Vezati NC za pokretni deo PG tako da prati zajednički hod. Masu i težište NC sa punim glavama prenositi u proračun PG. Jedan deo pripada samo jednom sklopu.
- **NC prema DC.** Za DC definisati osu cevi, donju ravan naleganja i srednju ravan N06. Za NC definisati osu šine, ravan N05 i srednju ravan N04. U položaju z = 0 oslonci naležu. U +Z nema trajne veze koja sprečava odvajanje. Horizontalno zaključavanje i zajednički hod ne smeju blokirati izdizanje jedne glave. Vidi [spojeve](04_SPOJEVI.md).
- **Kretanja.** Nezavisno upravljati položajem mesta po X, zajedničkim hodom PG, relativnim izdizanjem glave i otvaranjem blokera. Pri paralelnim osama i usvojenoj orijentaciji, globalna visina vrha jednaka je globalnoj visini nule NC u datom položaju PG plus lokalna koordinata `Z_vrh` iz 02. Ne sabirati isti hod dvaput. P01 upravlja samo blokerom.
- **Broj mesta.** Projektovati jednu izvornu definiciju DC. Za punu konfiguraciju predvideti njene instance i ponovljene delove NC na X = 200, 500, 800, 1.100, 1.400 i 1.700 mm od levog kraja grede. Do pregleda prvog mesta ne praviti šest novih modela. Pri proceni opterećenja pogona ipak obuhvatiti svih šest mesta, proizvod i reakcije creva.

### Šta još nedostaje za izdavanje zadatka

Uključiti korisnikov naredni opis PG, njegove priloge, mere oslonaca, opterećenja, hod, profil kretanja, ograničenja i bezbedno servisiranje. Proveriti ih prema DC i NC. Razrešiti samo konflikte koji menjaju funkciju ili spoj. Dopuniti 02–05 i pregled izvora. Potom izdati jedan zajednički ZIP i kratak prompt bez pozivanja na ovaj razgovor. Pre toga ovaj dokument je radni zapis.

## 1. Redosled rada za Codex posle dopune PG

Za rad koristiti [uputstvo](00_PROCITAJ.md) i priložene izvore. Druga greda sa meračima i automatika cele mašine služe kao spoljašnje veze. Sve izvorne podatke sačuvati bez izmena.

### Faza 1 · Predlog za odluku

Prvo isporuči poređenje. Gnezdo je izabrano. **Izvedba gornje glave i spoj muškog profila sa njom još nisu izabrani.** Prikupi mere, izračunaj ključne sile, nacrtaj kotirane konceptne preseke i prikaži kinematiku. Obeleži procene i nedostajuće podatke. Ako za neku komponentu nema pouzdanog kataloga, navedi koje osobine tražiš i prikaži je kao REF.

1. Uporedi bar dve celovite izvedbe gornje glave. Kao polazište ispitaj dvoradni Festo, zaseban most, pristupačnu podesivu spojnicu i odvojeni zaptivni uložak iz B2. Kao alternativu ispitaj kompaktniju glavu sa objedinjenom gornjom vođicom i zaptivanjem u zamenljivom sklopu, uz drugačiji pristup spojnici i cilindru. Uključi opravdanu alternativu pogona ili obrazloži zašto bi oba koncepta koristila isti pogon. Razlika mora biti funkcionalna.
2. Nezavisno uporedi N06 kao papuču pričvršćenu za obrađenu spoljašnju bazu U02, van prostora proizvoda, i kao integralni profil U02. Za svaku kombinaciju utvrdi položaj oslonca, put prenosa sile, dostupnost za izradu i nesmetan izlaz po +Z. Spoj N06/U02 ostaje sastavljen pri skidanju glave.
3. Za svaku izvedbu navedi visinu, potreban prostor za vađenje, prepust, masu koja se podiže pri udaru, moment na kolicima, vođenje osovine i kritičnu silu, silu zatvaranja, zaptivanje, zaštitu od pranja, broj delova, operacije obrade i montaže, servis i rizik od zaglavljivanja. Uz procene pokaži ulaze i najnepovoljniji slučaj.
4. Isporuči tabelu poređenja, preseke i preporučenu kombinaciju sa obrazloženjem. Navedi koje promene parametara bi preokrenule preporuku. **Zatraži izbor gornje glave i veze N06/U02 pre konačne razrade u fazi 2.** Ne uvodi promenu R03 ili grede bez posebnog obrazloženja i saglasnosti.

### Faza 2 · Realizacija izabranog koncepta

Posle odluke izradi tri povezana parametarska sklopa sa sopstvenim crtežima i sastavnicama, zatim krovni prikaz, provere i pregled po odeljcima D–F. Zabeleži odluku i svaku novu reviziju. Ne prikazuj podatke pretpostavljene za probu kao proizvodne mere.

### Potvrđeni redosled rada

1. Pri promeni formata ručno otpusti Zimmer, namesti položaj po X, ponovo zaključaj i proveri oslonac glave. Za redovan rad glava je nalegla, bloker zatvoren i optički snop slobodan.
2. Pozicioniraj grupu, skloni tacnu iz putanje i spusti zatvorene cevi. Na radnoj dubini otvori blokere. Podizanje prati nivo tečnosti.
3. Koristi **jedan protok po glavi**. Merač daje signal za zatvaranje uz kompenzaciju dodatne količine koja isteče do prestanka toka. Predvidi samo otvoreno i zatvoreno stanje blokera. Nema radnog međupoložaja ni spore završne faze.
4. Po zatvaranju završi izvlačenje i omogući prolaz tacne. Pri kontaktu sa grlom ili ručkom primeni zahtev A3 u bilo kojoj relevantnoj fazi. Aktiviranje pogona blokera ne sme lažno prijaviti udar.

## A · Dogovoreni nosač

### A1 · Šta ostaje na gredi, a šta se vadi

| Grupa | Delovi i kretanje |
|---|---|
| Greda | Zadržati R04, dužine 1.900 mm, sa dve horizontalne šine CPC MR12W po 880 mm i postojećim graničnicima. |
| Nosač na kolicima | Jedna CPC MR12WN SU kolica i jedna stega Zimmer HK1200MW vezane su zajedničkom inox pločom. Ženski profil lastinog repa i donji oslonac pripadaju ploči. Pri promeni formata pomeraju se po X. Tokom punjenja i vađenja Zimmer ostaje zaključan. |
| Izvlačiva glava | Muški profil lastinog repa, cev, ventil, dovodni nastavak, gornje zaptivanje, osovina, spojnica, cilindar i zastavica zajedno se izdignu po +Z u odnosu na ploču. |
| Unutrašnji pogon | Tokom doziranja klipnjača, spojnica, osovina i bloker menjaju položaj unutar glave. Zastavica prati kućište glave i miruje pri promeni hoda blokera. |

**Radni položaj određuje donji oslonac.** Glava naleže sopstvenom težinom. Lastin rep je otvoren nagore, sa konstantnim poprečnim presekom duž Z i bez uzdužnog klina. Po X i Y vodi i sprečava zakretanje. U smeru +Z nema zavrtnja, zadržnog klina, magneta, opruge, stege ili gornjeg graničnika. Vijci koji trajno spajaju delove iste grupe ne smeju premostiti klizni spoj.

Projektovati muški profil kao deo prihvata gornjeg tela. Ne stezati radnu cev Ø32 na nepokretnu ploču. Ne provlačiti deo cevi koji ulazi u kanister kroz klizne površine. Izostaviti obe polutke N02/N03 iz R04 i vertikalni CPC ST12M. Spoj između pokretnog profila i glave treba da ostane sastavljen pri svakom skidanju. Prikazati prenos težine na oslonac i prenos bočnih sila na vođenje.

### A2 · Geometrija za izradu i čišćenje

- Izabrati ugao poprečnog profila, širine, dubinu, dužinu zahvata, ulazna obaranja, rasterećenje unutrašnjih uglova i radne zazore prema dostupnom alatu. Navesti mere u preseku i granice tolerancija. Kod najmanjeg zazora proveriti zaglavljivanje, kod najvećeg pomeranje vrha cevi.
- Ploču i prihvat izvesti od inoxa. Uporediti direktan kontakt sa zamenljivim kliznim umecima. Obrazložiti izbor prema trenju pri pokretanju, habanju, pranju i hemijskoj otpornosti. Omogućiti oticanje i čišćenje dna gnezda. Ostaviti pristup vijku Zimmer stege odozgo.
- Položaj ose cevi po Y sme se povećati. Izabrati najmanji prepust koji omogućava vođenje, alat, prolaz kanistera, prihvat cilindra i zadnji kosi izvod. Pri izmeni ploče N01 očuvati naleganje na G04 pre ispadanja kolica ili stege sa šine.
- Visinu od vrha zatvorenog blokera do odabrane ravni nosača označiti promenljivom `H_rad`. **450 mm je početna vrednost.** Prikazati obe referentne ravni i servisnu visinu. Konačnu visinu povezati sa hodom PG posle potvrde njegovih ulaza.

### A3 · Obavezni položaji jedne glave

Neka je z (`z_glave`) izdizanje u odnosu na oslonac, a h (`h_blokera`) otvaranje ventila nadole u odnosu na glavu. Proveriti kontinuiranu putanju između prikazanih položaja.

| Stanje | Kriterijum za proveru |
|---|---|
| z = 0 | Glava je potpuno nalegla, snop duž X na pokretnoj gredi je slobodan. Otvaranje blokera ne aktivira optiku. |
| z = +2 mm | Cilj je da zastavica već pouzdano prekida snop, uz prečnik snopa i tolerancije. |
| z = +50 mm | Glava se i dalje vodi. Kotirati preostali zahvat i proveriti da pri kosom kontaktu nema uklinjavanja. Snop ostaje zaklonjen od detekcije do ovog položaja. |
| Potpuno vađenje | Posle bezbednog rasterećenja i odvajanja creva na Tri-Clamp spoju i odvajanja potrebnih vodova, izvući celu glavu samo nagore. Bez alata na nosaču, otključavanja Zimmer stege, bočnog izmicanja ili skidanja drugih mesta. Navesti potreban slobodni prostor i prikazati ponovno spuštanje na oslonac. |

**Vođenje mora ostati aktivno na +50 mm. Dalje izvlačenje ostaje slobodno.** Tokom udara svi radni vodovi ostaju povezani. Njihov luk ne sme zadržavati glavu. Proveriti snop i putanju zastavice pri promeni formata. Prekid traži zaustavljanje podizača, blokadu doziranja i zadržavanje greške do potvrde. Posle vađenja snop može ponovo biti slobodan. Posebno rešiti proveru prisutnosti i naleganja glave pre novog ciklusa.

## B · Gornja glava i pogon blokera

### B1 · Potvrđeni podaci

Tečni pesticidi imaju svojstva približna vodi. Metalni delovi u kontaktu sa proizvodom su od sertifikovanog AISI 316. Formati su 5, 10 i 20 L. Polazna visina kanistera je 420 mm, grlo Ø48 mm i najveća širina 300 mm. Proveriti stvarni svetli otvor, ekscentricitet grla, ručku i dno svakog formata. Puni se progresivno odozdo, uz tacnu za kapanje posle izvlačenja.

- **Vazduh** — garantovano najmanje 6 bar na cilindru kada sve glave rade istovremeno. Utvrditi gornju granicu za proveru maksimalne sile potiska.
- **Proizvod** — do 3 bar ispred blokera. Pri gubitku vazduha kontroler isključuje pumpe. Poseban opružni povrat ventila nije zahtevan. Očekivani pad pritiska do 0 bar proveriti kod blokera, uključujući zaostali pritisak, visinsku razliku, pražnjenje creva i nakapavanje. Ne pretpostaviti trenutno rasterećenje ni automatsko zatvaranje dvoradnog cilindra.
- **Donji sklop** — sačuvati R03, konus, bloker sa slepim M4, O-ring 2-118 i osovinu Ø6. Cev je Ø32 × 1,5. Ne zavarivati osovinu za bloker. Ne menjati dogovorene površine bez saglasnosti.

### B2 · Polazna izvedba za poređenje u fazi 1

Redosled od proizvoda ka pogonu je kosi ulaz, gornje kućište sa vođenjem i dinamičkom zaptivkom, prostor za uočavanje i kontrolisan prihvat eventualnog curenja, dostupna rastavljiva spojnica, most i cilindar. Obrazložiti kako se sklop čisti i kako se sprečava da proizvod dospe do pneumatike.

1. **Dovod.** Predvideti zavareni nastavak ukoso unazad i nagore ka meračima na drugoj gredi. Proveriti prolaz iznad gnezda, obim vara, pristup celoj Tri-Clamp obujmici sa ručicom, radijus punog creva i razdvajanje od optike. Ugao ostaje promenljiv. DN40 je kandidat. Obod Ø50,5 iz R04 nije potvrda DN40. Ako se usvoji DIN 32676 A DN40, prikazati prelaz sa Ø41 × 1,5 na telo Ø32 × 1,5. Potvrditi obe polovine spoja, stvarni presek, zaptivku i crevo.
2. **Vođenje i zaptivanje.** Prikazati presek vođice i zaptivnog uloška Ø6, zadržavanje vođice, naleganje i zamenu zaptivke. Odrediti potrebnu završnu obradu osovine i zaštitu zaptivne ivice pri montaži. Izbor elastomera i polimera vezati za formulacije, sredstva i temperature pranja.
3. **Spojnica i servis.** Predložiti rastavljiv spoj unutrašnjeg M6 klipnjače sa osovinom Ø6 za potisak i povlačenje, uz fino aksijalno podešavanje, zaštitu od odvrtanja i kompenzaciju malog odstupanja osa. Obezbediti pristup alatu. Nakon vađenja cele glave nagore, na radnom stolu osovina sa blokerom mora moći da se izvuče nadole radi zamene O-ringa. Nijedan trajni završetak osovine ne sme onemogućiti taj prolaz.
4. **Pogon.** Kandidat je dvoradni Festo ADVC-32-20-I-P-A, 188207, klip Ø32, klipnjača Ø12 sa unutrašnjim M6, hod 20 mm. Predvideti klipnjaču nadole, raster 32,5 × 32,5 mm i dva G1/8. Novi most mora da primi vijke i alat. Kod stare baze Ø48 osa ugaonog vijka dolazi na samo oko 1,0 mm od oboda. Zaštititi cilindar od prskanja i pranja. Ulazni modeli prikazuju samo omotač i glavne prihvate.
5. **Hod.** Povlačenje zatvara bloker na sedištu, potisak ga otvara nadole. Probno postaviti izvlačenje klipnjače s = 1 mm pri zatvaranju, 11 mm na h = 10 mm i 13 mm na h = 12 mm. Proveriti tolerancije, spoljni graničnik otvaranja, slobodni presek, kapanje, dno kanistera i tacnu. Ne trošiti rezervu zatvaranja na unutrašnji kraj hoda klipa.

### B3 · Provera pre izbora pogona

| Slučaj | Preliminarni nalaz i tražena provera |
|---|---|
| Zatvaranje | Festo pri 6 bar navodi teorijskih 415 N povlačenja. Za probni Δp = 3 bar i efektivni Ø25,63 odnosno Ø30 dobija se oko 155 odnosno 212 N sile proizvoda. Razlika je 260 odnosno 203 N pre trenja, protivpritiska, težine i sabijanja O-ringa. Izvesti stvarnu rezultantu iz preseka, proveriti M4 i izmeriti silu zaptivanja. |
| Zaglavljen bloker pri otvaranju | Potisak je teorijski 483 N na 6 bar. Za punu Ø6 sa probnim rasponom vođenja iz R04 od oko 602 mm, E = 193 GPa i zglobnim krajevima, Ojlerova kritična sila je oko 335 N. To je idealizovani proračun. Proveriti stvarni raspon, oslonce, ravnost, ekscentricitet i najveću silu. Razmotriti ograničenje pritiska samo u smeru otvaranja ili dodatno vođenje uz proveru čišćenja. Prigušenje brzine samo po sebi ne ograničava statički potisak. |

**U poređenju predložiti** hod blokera, način ograničenja sile, izvedbu spojnice i zaptivnog uloška, smer i standard dovoda i način povezivanja muškog profila sa gornjim telom. Tačke bez konačnih podataka prikazati kao pretpostavke za pregled.

## C · Vreme izmene i protok

Potvrđeni projektni cilj je **300 kanistera/h za 10 L**. Za 20 L izvesti kapacitet iz istog protoka po glavi. Za šest istovremeno aktivnih glava vreme grupe je 6 × 3.600 / 300 = **72 s**. U ponudi 181e/26 na str. 4 za 10 L stoji do 250 kanistera/h, osnovno četiri mesta uz mogućnost proširenja na šest. Za proračun jednog mesta u punoj mehaničkoj konfiguraciji koristiti novi projektni cilj sa šest aktivnih glava.

Primer sa šest koraka po 300 mm daje pomak od 1.800 mm ako puna grupa istovremeno izlazi dok prazna ulazi. Raspon između prve i poslednje ose je 1.500 mm. Pri brzini transportera do 300 mm/s teorijska donja granica izmene je 6 s. Kod simetričnog ubrzanja i kočenja od po 600 mm/s² iz mirovanja do mirovanja, t = 1.800 / 300 + 300 / 600 = 6,5 s. Ako su izlaz i ulaz dva odvojena puna pomaka, u istom primeru traju 13 s. Ne dodavati ih dva puta kad se preklapaju.

Za primer sa jednom izmenom i još 5,5 s drugih nepreklopljenih radnji ostaje 60 s doziranja. U to vreme ulazi i podizanje uz nivo tečnosti. Odvojeno evidentirati pozicioniranje, potapanje, završno izvlačenje, rad ventila i tacne. Proveriti stvarno preklapanje.

**Za 10 L i 60 s doziranja potrebno je prosečno 10 L/min po glavi tokom punjenja.** Šest glava zajedno tokom punjenja troši prosečno 60 L/min, a prosek preko celog ciklusa iznosi 50 L/min. U proračunu koristiti jedan protok, uz ranu komandu zatvaranja. Probni prag po glavi je ciljna zapremina umanjena za izmereni dodatni dotok nakon komande. Kalibrisati na stvarnim dozama uz odziv merača i ventila. Ne zadavati fiksnu kompenzaciju iz pretpostavljenog vremena.

| Format | Punjenje pri istom srednjem protoku | Izmena i ostale radnje | Ciklus grupe | Računski kapacitet |
|---|---:|---:|---:|---:|
| 5 L · ilustracija | 30 s | 12 s | 42 s | 514,3 kom/h |
| **10 L · cilj** | **60 s** | **12 s** | **72 s** | **300 kom/h** |
| 20 L · isti protok | 120 s | 12 s | 132 s | 163,6 kom/h |

Tabela pretpostavlja isti korak, protok i trajanje ostalih radnji. Za svaki format proveriti stvarnu ambalažu i ograničenja ostatka linije. Pri dva uzastopna pomaka po 1.800 mm i istih 5,5 s drugih radnji za 10 L ostaje 53,5 s, pa bi trebalo oko 11,21 L/min u proseku po glavi tokom punjenja.

Protok je potreban za ove pretpostavke. Za izbor ventila, creva i pumpe proveriti raspoloživi pritisak, gubitke i mlaz. Za druge ulaze koristiti [proračun ciklusa](DC001_R05_Ciklus.html).

## D · Kako koristiti ulazni paket

1. Pročitati [crtež donjeg sklopa](IZVORI/01_R03/DC-001_Donji_sklop_R03.pdf) i uporediti [otvoreni](IZVORI/01_R03/DC-001_Donji_sklop_R03.stp) i [zatvoreni položaj](IZVORI/01_R03/DC-001_Zatvoreno_bez_prstena_R03.stp). R03 prikazuje skraćenu osovinu. U zatvorenom modelu izostavljen je slobodan O-ring zbog deformacije pri naleganju. Njegovo zaptivanje treba proveriti zasebno.
2. Pregledati [stanicu R04](IZVORI/02_R04/DC001_Stanica_R04.stp) i [gredu R04](IZVORI/02_R04/DC001_Greda_6_R04.stp). U [Kontekst_DC01.json](IZVORI/02_R04/Kontekst_DC01.json) date su translacije delova iz foldera `IZVORI/02_R04/Parts` za gredu i staru stanicu u lokalnim koordinatama. R04 prikazuje otvoreni ventil, kruti prihvat i raniji gornji sklop. Zadržati samo dogovorene delove. Sačuvati sve originale.
3. Koristiti [originalna CPC kolica](IZVORI/02_R04/Parts/12WN-SU-ZU-block.STEP), [referentnu Zimmer stegu](IZVORI/02_R04/Parts/HK1200MW_CPC_MR12W_REF.step), [CPC katalog](IZVORI/03_Katalozi/CPC_MR.pdf) i [Zimmer crtež, str. 2](IZVORI/03_Katalozi/Zimmer_HK1200MW_CPC_MR12WN.pdf). Pre bušenja proveriti rastere i dubine. CPC i Zimmer su konceptni izbor, a INA/SKF iz ponude ostaju pitanje za nabavku.
4. Festo [s00](IZVORI/04_Festo/ADVC-32-20-I-P-A_REF_s00.step) i [s20](IZVORI/04_Festo/ADVC-32-20-I-P-A_REF_s20.step) predstavljaju isti cilindar u dva krajnja položaja. Koristiti ih za gabarit. Proveriti [katalog, str. 20–21 i 23](IZVORI/04_Festo/Festo_ADVC_AEVC_2023_06.pdf) i [list 188207](https://ftp.festo.com/public/pneumatic/SOFTWARE_SERVICE/DataSheet/SR_RS/188207.pdf). Modeli REF nisu fabrički originali.
5. Pročitati [pilot R03](IZVORI/05_Inventor/Primer_R03/00_PROCITAJ.txt), [nalaz](IZVORI/05_Inventor/Primer_R03/02_Provera_geometrije.txt) i izvor iLogic. Pilot demonstrira postupak. Nije proveren u Inventoru, ne sadrži IAM, a spoljni profil blokera sadrži fiksirane tačke. Nova izrada mora biti potpuno parametarska. [Pregled izvora](IZVORI/PREGLED.md) navodi razlike u odnosu na R05 i ograničenja svake reference.

### Orijentacija i prihvati u R04

Sve dužine su u mm. X ide duž grede, +Y od njenog lica ka cevi, +Z nagore. U lokalnoj stanici je X = 0 na nominalnoj osi cevi, Y = 0 na prednjem licu grede, Z = 0 na osi šine. Za DC01 u globalnom sistemu dodati 200 mm po X.

| Element | Polazni podaci za proveru |
|---|---|
| Šina i montažna ravan | Baza šine Y = 10. Montažne ravni kolica i stege Y = 24. |
| CPC | Translacija originalnog modela (+50, +10, 0). Četiri M3, X = ±7,5 i Z = ±14. Pri proveri gabarita uzeti u obzir 44,7 u katalogu i 44,4 u modelu. |
| Zimmer | Translacija (−40, +10, 0). Četiri M3, X = −40 ±6,5 i Z = ±15. Razmak centara 40. |
| Ploča i cev | Stara ploča je debela 7, prednje lice na Y = 31. Do oboda cevi Ø32 sa osom na Y = 54 ostaje 7 mm. Preprojektovati po potrebi. |

## E · Izvorni Inventor projekat

### E1 · Parametarski delovi i sklop

- Proveri stvarnu verziju Inventora, aktivni projekat, metričke šablone, standarde crteža, putanje biblioteka i lokalne tabele navoja. Priloži relativne putanje ili prenosiv projekat sa svim zavisnostima. Raspodeli međusklopne veze kroz krovni IAM, bez kružnog referenciranja između delova i sklopova. Sačuvaj izvorni kod za API ili iLogic i uputstvo i kada je Inventor dostupan.
- Za svaki deo za izradu napravi izvorni IPT sa imenovanim parametrima, logički imenovanim skicama i operacijama. Rekonstruiši i staru geometriju delova za izradu koji ulaze u DC01. Za kanal D01 koristi kote i geometrijske zavisnosti za širinu, dubinu, položaj, uglove i radijuse. Ne fiksiraj sve tačke i ne pretvaraj STEP u jedinu uvezenu operaciju umesto izvornog modela. Kupovnu opremu i neizmenjenu okolinu odvoji kao bibliotečke delove ili REF.
- [Parametri](02_PARAMETRI.csv) imaju jedinstvena imena. CSV je specifikacija. Izraze, decimalne zareze i jedinice prevedi u stvarne Inventor parametre. Funkcionalne skice potpuno definiši. Ključne mere moraju biti promenljive u Parameters ili Edit Feature. Uvedi jedan izvor za deljene mere i jednosmerne veze do delova, bez kružnih referenci.
- Za test postavi H_rad na 450 mm od najniže tačke zatvorenog blokera do ravni naleganja glave. Promena na 460 mm produžava pravi deo cevi i osovine za po 10 mm uz iste gornje baze. Donji ventil se pomera kao celina. Profil M4, kontakt ramena, kanal prstena, zazori vođenja i hod ostaju isti. Referentna ravan je odabrana za probu. Konačnu kotu potvrditi.
- Poveži položaj ose U01 sa osama D03, D04, D02, U04 i P01. N04 i N06 dele bazu, ugao i orijentaciju, uz zasebne parametre za zazor i eventualne umetke. Pomak po Y pomera celu osu i proverava prepust. Montažni rasteri X01/X02 ostaju nezavisni. Odvoji položaj po X, izdizanje z_glave, hod h_blokera i izvlačenje s_klipa. Veza s_klipa = s_zatv + h_blokera važi za predlog neposrednog prenosa 1:1.
- U svakom IAM-u učvrsti samo potrebnu bazu. Napravi veze prema [spojevima](04_SPOJEVI.md). Omogući konfiguracije promene formata, punjenja, izdizanja i potpunog vađenja. Dokumentuj sve stepene slobode. Privremeno isključivanje veza za servis sme predstavljati odvajanje stvarnih priključaka. Ne sme prikrivati mehaničku prepreku, otpuštati stegu po X ili simulirati nepostojeći osigurač na gnezdu.

### E2 · Navoji, dosedi i crteži

Napravi spoljni Thread na D02 i slepi Tapped Hole u D01. Proveri odgovarajući par kroz Edit Feature i na preseku prema tabeli u 04. Za svaku drugu navojnu vezu primeni isti način provere. Klasu, smer, potpuni profil, dužine, predbušenje i dosede veži za konkretan deo i potvrđene izvore. Ako nedostaju, evidentiraj šta je probno i kakva je posledica.

Uključi prikaz navoja u relevantnim pogledima i izvedi oznake iz modela funkcijom Hole and Thread. Testiraj promenu dubine i centriranja na kopiji, proveri vezu oznake posle Update i vraćanja mere. Tekst ili nacrtana spirala bez operacije ne prolaze. Prikaz realnih spiralnih bokova nije uslov. Prividno preklapanje ograniči na dokazanu zonu odgovarajućeg navoja.

Za svaki deo za izradu izradi povezan IDW ili Inventor DWG, a za svaki od tri sklopa vezane poglede sa pozicijama i listom delova iz IAM-a. Predvidi funkcionalne i proizvodne kote, baze, geometrijske tolerancije, dosede, hrapavosti, materijale, obrade i zavare prema potvrđenim podacima. Nerazrešene vrednosti označi. Uključi izometriju, tri ortogonalna pogleda, presek lastinog repa sa zazorima, uzdužni presek glave, detalje M4, zaptivke, spojnice i dovoda, eksplodirani prikaz i smerove servisiranja. Posle izmene i Update geometrija, kote, oznake i lista delova moraju se automatski uskladiti bez ručnog precrtavanja.

### E3 · Sastavnica, kod i izvoz

- Polazi od [radne sastavnice](03_BOM.csv). U iProperties uskladi oznaku, naziv, reviziju, materijal ili proizvođača, katalošku oznaku i status. Razloži sklopove na stvarne delove. Objedinjene funkcije, reference iz okoline i dva položaja istog cilindra ne smeju udvostručiti količine. Uporedi izvoz BOM-a sa IAM-om, balonima i tabelom crteža.
- Predaj prenosiv izvorni projekat, STEP AP214 ili AP242 za svaki od tri sklopa, krovni prikaz i pojedinačne delove, PDF iz povezanih crteža i DXF gde je potreban za obradu. Navedi verziju i potvrdi otvaranje iz čistog lokalnog direktorijuma. Sve izvoze vezati za istu reviziju.
- Predaj jedan samostalan HTML pregled R05 bez mrežnih zavisnosti. Uključi rotaciju, uvećanje, presek, identifikaciju dela iz BOM-a, odvojene komande po X, za hod PG, z_glave i h_blokera, uključen i prekinut snop, vađenje i servis. Prikaži navojni spoj uvećano sa stvarnim kotama. Omogući pregled DC, NC, PG i njihove zajedničke montaže u istom fajlu. Ulazni kalkulator i pilot R03 služe samo za poređenje.
- Ako Inventor nije dostupan, razvij čitljiv kod za generisanje IPT, IAM, IDW ili Inventor DWG, sastavnice i izvoza preko Inventor API-ja ili iLogic-a. Predaj ulaze, zavisnosti, redosled pokretanja, proveru šablona i tabela, obradu grešaka i dnevnik po koracima. Razdvoji jedinice dokumenata od internih API jedinica. Pri svakom pokretanju formiraj poseban izlazni direktorijum. Ne menjaj originale. Izvrši nezavisne provere i neutralne izvoze koje okruženje podržava. Ne prijavljuj kod kao izrađen ili ispitan Inventor dokument.

## F · Prijem rezultata

Proveri DC, NC i PG najpre odvojeno, pa zajedno. Prati [testove](05_TESTOVI.md). Za svaki navedi početno stanje, metodu, izmerenu ili proračunatu vrednost, očekivani kriterijum, dokaz i jedan status **PROŠAO**, **NIJE PROŠAO** ili **NIJE IZVRŠEN**. Odvoji geometrijski proračun, Inventor, HTML i fizički prototip. Priloži listu otvorenih odluka, skripte i dnevnik sa verzijama. Dokumente sa otvorenim proizvodnim merama ili neizvršenim bitnim proverama označi **KONCEPT – NIJE ZA IZRADU**.

Odvojeno računaj ukupnu masu jedne stanice i masu koja se izdigne, težište, momente na kolicima, opterećenje vijaka i stege, zazore i progib vrha. Razlika Ø48 i Ø32 daje 8 mm po strani samo za svetli otvor i idealno centriranje. Nagib 1° na 450 mm pomera vrh približno 7,85 mm. Proveri čeoni i kosi udar, punu i praznu petlju creva, sile pokretanja i otpornost ambalaže. Za razmatranih 300 mm/s po Z saberi put do detekcije, odziv, kočenje i rezervu. Brzina trake iz C je poseban podatak. Optika za ambalažu ne zamenjuje procenu rizika za ljude.

Prvo predaj rezultat jedne stanice povezane sa PG za pregled. Replikaciju na šest mesta usaglasiti posle provere. Odobrenje za izradu ostaje zaseban korak.

**Tehnička podloga** · [Tri-Clamp DIN 32676 A](https://stahlcon.de/en/products/clamp-connection-din-32676/ferrules/din-32676-sched-a-long-kl/) · [Izvijanje štapa](https://mechref.engr.illinois.edu/sol/buckling.html) · [AISI 316, modul elastičnosti](https://www.ametek.com/-/media/ameteksuperiortube/files/downloads/alloy-data-sheets/alloy316l.pdf)
