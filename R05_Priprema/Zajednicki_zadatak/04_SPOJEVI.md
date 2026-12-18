# DC-001 R05 · Spojevi, baze i servis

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

## 6. PG ↔ NC · Za dopunu iz opisa pogona

| Veza | Šta važi | Šta još treba odrediti |
|---|---|---|
| Ram / PG | Ram je nepokretna referenca. | Datum, ravni, ose i rasteri veza, naleganja, tolerancije i vijci prema opisu PG. |
| Pokretni deo PG / NC | Prenosi pomeranje i prima težinu i momente nosača sa cevima. | Dogovoriti stvarne prihvate, položaj, prepust, raspodelu sila, geometriju spoja i vlasništvo svakog elementa. |
| PG / NC / DC | Pri zajedničkom hodu, zatvorenom ventilu i nalegloj glavi visina vrha se menja tačno koliko i nula NC. | Uz radni i servisni hod potvrditi prolaz creva, optike, priključaka, tacne i putanju vađenja jedne cevi. |
| Optika / zaustavljanje PG | Izdizanje jedne DC u odnosu na NC traži zaustavljanje zajedničkog pogona. | Utvrditi odziv pri opterećenju, put do mirovanja, rezervu i ponašanje pogona pri gubitku energije. |

Tri odvojena sklopa povezati tek na nivou krovnog IAM-a. Proveriti da uvezeni ili fiksirani delovi ne ukrute potrebna unutrašnja kretanja. Razlikovati hod PG, slobodno izdizanje glave i hod klipnjače P01. Za sada se nijedna mera ili kataloška oznaka PG ne izvodi iz oznake cilindra P01.
