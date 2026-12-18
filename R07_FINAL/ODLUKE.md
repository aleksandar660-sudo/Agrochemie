# DC-001 R07 · Izbor za probni sklop

**Predlog za prvu probu je glava A, odvojena papuča N06 i puno spušteno sedlo S1.** To omogućava odvojeno podešavanje klizača i spojnice, zamenu pohabane papuče i proveru krutosti jednostavnog kraka. Pre konačnog izbora treba rešiti rizik izvijanja šipke Ø6 i izmeriti oslobađanje glave pri kosom kontaktu. Koncept je za pregled, bez odobrenja za izradu.

## Glava i papuča

Za sve četiri kombinacije zadržati isti probni ADVC-32-20-I-P-A zbog uporedivih sila, priključaka i hoda. Uz kandidat h = 10 proveriti i 12 mm. Odvojiva podesiva spojnica M6–Ø6, kontrolisani odvod curenja i zaštita od pranja potrebni su u obe glave. Po odvajanju priključaka cela DC izlazi samo nagore, zatim na stolu osovina sa blokerom nadole. N06 naleže na N05 i bočno se vodi u N04. Nijedan spoj ne premošćava kliznu vezu.

| Glava i N06 | Izrada i prenos sile iz U02 | Servis i rizik pri izdizanju |
|---|---|---|
| A · odvojena | Most, zaseban uložak, spoljašnja obrađena baza, papuča preko pozicionog oslonca i vijaka van proizvoda | Bočni pristup spojnici i zasebna zamena papuče. Proveriti nagib pri pritezanju i prostor za pranje iza papuče. |
| A · integralna | Isti most i uložak, profil glodati direktno u U02 | Otpada papuča kao posebna pozicija i njeni vijci. Manje spojeva, ali habanje profila zahvata celo telo. Proveriti deformaciju posle varenja izvoda. |
| B · odvojena | Gornja vođica i zaptivanje u zajedničkoj kaseti, cilindar na odvojivom poklopcu. Spoljna baza kao kod A | Skinuti poklopac sa cilindrom za pristup odozgo. Kaseta i papuča zamenljive odvojeno. Proveriti saosnost posle servisa i mogućnost skidanja spojnice. |
| B · integralna | Kaseta i integralno glodan profil. Najmanje zasebnih prihvata | Proveriti može li alat prići kaseti uz kosi dovod. Pri oštećenom profilu menja se U02. Prednost ako se potvrde ponovljiva obrada i mala stopa habanja. |

Za sve slučajeve probni prepust od lica G01 je 75 mm. Za A u prikazu vrh cilindra doseže oko 305 iznad N05. Pri d = −10 i z = 130 to daje Z = 2.227 pre dodataka. Izdizanje od 130 oslobađa probni zahvat od 95, ali za potpuno vađenje proveriti celu putanju cevi, alat i prostor iznad. Pri +50 ostaje 45 zahvata. Ako je potreban manji gabarit, uporediti B uz zadržan odvod i pristup. Visina B, stvarne mase, broj delova, dosedi i servisni prostor svih varijanti čekaju detaljne preseke i BOM.

R04 daje poredbenu masu podizne glave oko 3,70 kg sa proizvodom, uz 2,50 kg za gornji deo. Tu procenu zameniti masom izabranog sklopa sa N06 i N08. Za sve četiri uz istu pretpostavku na osi cevi, doprinos momentu na kolicima pri ubrzanju 3 m/s² je m × 12,81 × (75 − 16,3) / 1.000 ≈ 2,78 Nm. Svaki dodatni kg na toj osi dodaje 0,752 Nm. Ukupan moment traži i masu nepodiznih delova stanice, bočne sile i stvarna težišta.

### Glavni rizik pri otvaranju

Pri 6 bar teorijski potisak je 0,6 × π × 32²/4 = 483 N, povlačenje sa Ø12 iznosi 415 N. Na 3 bar i efektivnom Ø25,63 do Ø30 proizvod daje 155 do 212 N. Za zatvaranje ostaje 203 do 260 N pre trenja, sabijanja O-ringa i drugih gubitaka. Potvrditi presek, razliku pritisaka i silu naleganja.

Za zaglavljen bloker, idealno zglobno oslonjenu Ø6 i E = 193.000 N/mm², Fkrit = π²EI/L², I = π × 6⁴/64. Na pretpostavljenom L = 602 mm dobija se **334 N, ispod potiska od 483 N**. Jednakost nastupa pri L ≈ 501 mm, a za ilustrativnih 1,5 puta potisak pri 409 mm. Pre izbora izmeriti efektivni raspon, maksimalni pritisak, odstupanje ose i trenje. Uporediti dodatno vođenje sa ograničenjem sile otvaranja. Proveriti i prohodnost, pranje, M4 i pouzdano otvaranje pod opterećenjem.

## Dva spuštena sedla Z03

Ravna ploča P = 1.590, K = 390, E = 220. Oba kraka zauzimaju Y = 70–85, sa 10 mm do ivice ploče. Račun se odnosi samo na dva ravna dela dužine 390. Zajedničke prihvate, čela, vijke i zavare izmeriti u CAD-u. Gustina 8 × 10⁻⁶ kg/mm³. Za šuplji presek odbiti unutrašnji pravougaonik od površine i momenta inercije Iₓ = b t³/12.

| Kraci | Masa para | Iₓ jednog, mm⁴ | Bočni ugib jednog |
|---|---:|---:|---:|
| S1 · puna ploča 98 × 15 | 9,17 kg | 27.563 | 0,074 mm |
| S2 · zatvoren presek 98 × 15, zid 3 | 4,01 kg | 21.974 | 0,093 mm |

Uporedno w = F K³/(3EIₓ) za probnih 20 N na kraju jednog idealno uklještenog kraka po Y. S2 štedi 5,17 kg pre zatvaranja čela i ojačanja. Vredi ga razraditi ako masa ograničava pogon, uz dokaz nepropusnosti, ravnosti posle varenja i lokalne krutosti. Proračun celog sedla mora uključiti ekscentričan vertikalni teret, uvijanje, spoj sa šupljom osovinom i gnječenje G01.

## Osetljivost izbora podizača

Duža osovinska veza dodaje 2 × 0,390 × 9,91 = 7,73 kg uz iste završetke. P04 polazi od ukupno 105 kg. Sledeće dve probe pretpostavljaju da ta masa uključuje kraće osovine i da nema rezerve za nove krake. **Za stvarni izbor zameniti procenu jedinstvenim zbirom masa iz BOM-a.** Ako su dodaci već uključeni u 105 kg, ne dodavati ih ponovo.

| Slučaj | Masa kg | F u N | 1,5 F u N | M u Nm | 1,5 M u Nm |
|---|---:|---:|---:|---:|---:|
| P04 | 105,00 | 1.465 | 2.198 | 2,59 | 3,89 |
| P04 sa dopunom S1 | 121,90 | 1.682 | 2.522 | 2,97 | 4,46 |
| P04 sa dopunom S2 | 116,74 | 1.615 | 2.423 | 2,86 | 4,28 |

F = m × (9,81 + 3) + 120. M = F × 0,010 /(2π × 0,90) na vretenu uz probnu efikasnost 90%. Na 300 mm/s i koraku 10 traži se 1.800 o/min. Sa prenosom 1 prema 1 za S1 proveriti najmanje 4,46 Nm kao početni zahtev sa faktorom, pa uključiti obrtne inercije, gubitke prenosa, stvarni profil ubrzanja i efektivni moment po ciklusu. Proveriti stvarnu radnu oblast IMT, EMMT-AS i CMMT-AS iz P04, kočenje i zaštitu od pada pri prekidu remena. Izbor dobavljačkih oznaka ostaje otvoren.

Proračun se ponavlja sa `python varijante.py`. Ulazi su [zadatak R07](01_ZADATAK_R07.md), [R05, odeljci A i B](../R05_Priprema/Zajednicki_zadatak/01_ZADATAK_ZA_CODEX.md), [P04](../R06_Integracija/Zadatak/IZVORI/06_PG_P04/DC001_Prompt_donji_sklop_P04.md) i [procene R04](../R06_Integracija/Zadatak/IZVORI/02_R04/loads.py). Provere fizičkih uzoraka i stvarnih CAD delova ostaju otvorene.
