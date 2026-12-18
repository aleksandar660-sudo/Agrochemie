# Agro-Chemie 181e/26 • DC-001 • Pogon blokera

Nastavi od poslednje usaglašene revizije dozirne cevi iz našeg razgovora. Polazna geometrija za ovaj izbor je DC-001 R03, varijanta B. Ako je neki detalj u međuvremenu promenjen, proveri uticaj na izbor cilindra pre nego što menjaš model. Sačuvaj originale.

## Zadatak za 3D model

Ugradi po jedan kratkohodni dvoradni cilindar Festo ADVC-32-20-I-P-A, broj 188207, na vrh svake od šest dozirnih cevi. Cilindar upravlja samo blokerom. Cela greda ima zaseban servo-pogon. Izbor cilindra je predlog za prototip.

1. Otvori 01_Festo/ADVC-32-20-I-P-A_REF_s00.step. To je pojednostavljen referentni model prema katalogu. Kućište i klipnjača su zasebna tela. Drugi STEP, s20, pokazuje isti cilindar pri punom izvlačenju. Koristi ga za proveru prostora. U sastavnicu ide samo jedan cilindar po glavi.
2. Postavi klipnjaču nadole, koaksijalno sa osovinom ventila Ø6. U lokalnom sistemu prednje čelo kućišta je Z = 0, kućište ide do Z = +53. Klipnjača se izvlači ka −Z. Njeno čelo je na Z = −6 − s, gde je s izvlačenje od 0 do 20 mm. Na +X je izbočina za dva priključka G1/8. Orijentiši je prema slobodnom prostoru.
3. Modeluj demontažnu vezu između unutrašnjeg navoja M6 na klipnjači Ø12 i osovine Ø6. Omogući prenos potiska i povlačenja, fino aksijalno podešavanje, osiguranje od odvrtanja i kompenzaciju male nesaosnosti. Osovinu sa blokerom treba da je moguće izvući nadole nakon odvajanja spojnice. Navoj M4 na donjem kraju osovine pripada blokeru. Gornja veza je poseban konstruktivni zadatak.
4. Zatvaraj povlačenjem nagore do metalnog graničnika na konusu. Otvaraj potiskom nadole. Izbegni istovremeno oslanjanje klipa na unutrašnji kraj hoda i blokera na sedište. Za početnu simulaciju upotrebi s = 1 mm pri zatvorenom ventilu i s = 11 mm pri otvorenom, uz podesiv spoljašnji graničnik otvaranja. Proveri tolerancije, potreban ostatak hoda i dejstvo prigušenja. Ovo su probne vrednosti.
5. Cilindar ima 20 mm ukupnog hoda. Ispitaj podizaje blokera 10 i 12 mm. Stvarni prolaz proveri u preseku i na prototipu. Povećaj podizaj samo ako je potrebno zbog pada pritiska, mlaza ili protoka. Ne računaj na punih 20 mm podizaja ako ostavljaš rezervu pri zatvaranju. Pri otvaranju proveri donji zazor prema dnu kanistera, putanju pri punjenju odozdo i prolaz posude za kapanje.
6. Odvoji mokru zonu od cilindra, predvidi vođenje, zaptivanje osovine i kontrolisan odvod eventualnog curenja. AISI 316 na metalnim delovima u kontaktu sa proizvodom. Materijal zaptivki proveriti prema sredstvima. CRC 1 ograničava izloženost cilindra. Zaštiti ga od prskanja i pranja ili promeni izvedbu. Obezbedi pristup priključcima, senzorima, vijcima i Zimmer stezi. Prikaži servisno skidanje jedne glave.
7. Proveri sile, izvijanje osovine pri potisku, zatezanje donjeg M4 spoja, opterećenje graničnika i kinematiku. Definiši ponašanje pri gubitku vazduha i struje. Dvoradni ADVC sam ne garantuje zatvaranje pri nestanku vazduha. Pre rada sa proizvodom proveriti nezavisno zaustavljanje dotoka, rasterećenje i potrebu za mehaničkim povratom na zatvoreno. Prigušivanje protoka vazduha reguliše brzinu. Ako je potrebno ograničiti statičku silu potiska, dimenzionisati regulaciju pritiska.
8. Prikaži sklop jedne glave u otvorenom i zatvorenom položaju, presek kroz gornju spojnicu, hod i servisne zazore. Izdvoji otvorena pitanja pre izrade. Nakon potvrde interfejsa primeni ga na svih šest mesta. Raniji paket CPC i Zimmer je već raspakovan u 02_CPC_Zimmer.

## Ulazne mere i provere

- Kućište ima osnovni presek 45 × 45 mm, sa lokalnim proširenjem od 7 mm na strani priključaka pa ukupni gabarit dostiže 52 × 45 mm. Dužina kućišta je 53 mm, ukupne nominalne dužine sa klipnjačom 59 i 79 mm.
- Raster četiri montažna otvora je 32,5 × 32,5 mm. Prolaz Ø5,2, navoj RT M6, upuštanje Ø9 dubine 5,7. Priključci su na 9 mm od prednjeg i 8,5 mm od zadnjeg čela. Unutrašnji navoj klipnjače je M6, AF min. 12 mm. Proračunaj zahvat i ostavi rezervu do dna.
- Korisnik je potvrdio do 3 bar ispred blokera. Za orijentaciju je usvojeno Δp = 3 bar pri atmosferskom pritisku na izlazu. Na pretpostavljenom efektivnom prečniku Ø25,63 mm (sredina ulaza kanala zaptivke) pritisak deluje približno 155 N prema otvaranju. Za proveru osetljivosti na Ø30 mm dobija se 212 N. Iz stvarnih površina izloženih pritisku proveri rezultantu, uključujući gornje zaptivanje osovine.
- Vazduh 6 bar na cilindru je pretpostavka. Teorijski potisak 483 N i povlačenje 415 N. Posle odbijanja 155 N ostaje 260 N pre gubitaka, trenja, težine, sabijanja prstena i rezerve. Pri 5 bar vazduha ostaje oko 191 N. Proveri najmanji raspoloživi pritisak i protivpritisak u izduvu. Za proveru potiska uzmi u obzir da proizvod može pomagati otvaranje.
- Na prototipu izmeriti silu potrebnu za naleganje O-ringa 2-118 pri najnepovoljnijim tolerancijama i odabranoj tvrdoći. Proveriti zatvaranje i kapanje na najvećem Δp. Dok ove provere nisu završene, izbor ostaje preliminaran.
- STEP je namenjen uklapanju. Ne preuzimaj masu iz zapremine referentnog modela. Katalog iz 2023. i pojedinačni list navode različite mase. Pre konačnog proračuna servo-ose potvrdi masu isporučenog cilindra. Unutrašnjost, žlebovi senzora, profil kućišta, dubine pneumatskih otvora, detalji navoja i krajevi su uprošćeni. Model služi za proveru prostora i montaže. Pre proizvodnje potvrdi interfejse na aktuelnom fabričkom crtežu ili uzorku.

## Izvori

- Festo 188207, tehnički list za ADVC-32-20-I-P-A
  https://ftp.festo.com/public/PNEUMATIC/SOFTWARE_SERVICE/DataSheet/EN_GB/188207.pdf
- Katalog Festo ADVC/AEVC, strane 20–21 za mere i 23 za šifru
  https://www.festo.com/media/catalog/202562_documentation.pdf
- Priloženo izdanje kataloga 2023/06
  https://docs.rs-online.com/8112/A700000010810372.pdf
- Projektni crteži DC-001_Donji_sklop_R03.pdf i DC-001_O-ring_R01.pdf iz razgovora o dozirnoj cevi.
