# Izvori za DC-001 R05

**Merodavni su dokumenti 01–05.** Ovo su ulazi za proveru. Izvorne geometrije su sačuvane bez izmena. Potpuna imena i kontrolne sume svih priloga nalaze se u SHA256.txt na vrhu paketa.

| Mesto u IZVORI | Namena i ograničenja |
|---|---|
| 01_R03 | Donje sedište, osovina, bloker, vođica, O-ring i crtež sa dva lista. D02 je u ovoj verziji samo skraćeni detalj. Zatvoreni model namerno izostavlja slobodan prsten. |
| 02_R04 | Stara kompletna greda sa šest mesta i jedna referentna stanica. Kontekst_DC01.json daje relativne putanje ka Parts i lokalne pomake za gredu i jedno staro mesto. Greda i šine služe kao polazište NC. Ne preuzimati krutu obujmicu, geometriju starog cilindra, položaj odvoda ili završnu dužinu osovine. Stare oznake poput U02 i U09 služe za pretragu starih modela. Za R05 koristiti funkcije i vlasništvo iz novog 03_BOM.csv. |
| 02_R04/Parts | Originalni CPC 12WN-SU-ZU-block.STEP, Zimmer HK1200MW_CPC_MR12W_REF.step prema crtežu i pojedinačne geometrije iz R04. Kod Zimmera proveriti meru ručice i radni hod na uzorku. Ne tretirati REF kao verifikovani fabrički detalj. |
| 03_Katalozi | CPC_MR.pdf i Zimmer_HK1200MW_CPC_MR12WN.pdf. Proveriti odgovarajuću veličinu MR12WN SU i raster otvora. Šina G05 dužine 880 mm nalazi se u Parts. |
| 04_Festo | Katalog ADVC/AEVC iz 2023. i dva referentna položaja istog 188207. Koristiti za proveru jedne varijante glave. Pojednostavljeni prikaz navoja i omotač kućišta nisu geometrija za izradu. |
| 05_Inventor | Neizmenjen raspakovani korisnikov primer. Priloženi 00_Prompt_za_ChatGPT.txt dokumentuje metodologiju. Njegova namena je priprema zahteva. Pokretanje vodi glavno uputstvo iz korena. |
| 05_Inventor/Primer_R03 | 00_PROCITAJ.txt, 02_Provera_geometrije.txt, DC001_R03_Pilot.iLogicVb, DC001_Spoj_R03.html i Referenca. Pilot pokazuje logiku veze M4, test promene mere i označavanje. Ima fiksirane tačke spoljnog profila i samostalne delove. Ne koristiti ga kao gotov generator R05. |

Oba R03 STEP detalja u pilotu podudaraju se bajt po bajt sa odgovarajućim datotekama u 01_R03. Dva istoimena PDF-a imaju različite binarne zapise. Obe stranice imaju isti izdvojeni tekst i isti prikaz pri kontrolnom renderovanju na 114 dpi. Obe datoteke ostaju sačuvane. Geometrijski nalaz iz pilota se odnosi na taj pilot. Iz njega se ne može izvesti status testa u Inventoru.

## Razlike između prethodnih i tekućih zahteva

- N02 i N03 iz R04 zamenjuje lastin rep. Ne dodavati zaključavanje u smeru vađenja. Vertikalni CPC ST12M sa krajnjim pločicama više nije u izboru.
- P01 je kandidat za pogon blokera u DC. Nije pogon podizača PG. Staru gornju glavu ne kopirati. Za N06 još nema konačnog izbora.
- Ranije pominjana dva protoka su odbačena. U tekućem konceptu dozira se jednim protokom uz signal merača i kompenzaciju nakon signala. Merači su na drugoj gredi. Tekst ponude 181e/26, str. 4, pominje i vage. Za konstrukciju važi korisnikov izbor merača. Ponuda opisuje do 250 kom/h za 10 L, četiri mesta sa proširenjem na šest. Projektni cilj je 300 kom/h uz šest aktivnih mesta. Ponuda na str. 24 navodi INA ili SKF. Otvoreno je usaglašavanje nabavke. Za rad su ovde preneti relevantni podaci, bez komercijalnog dokumenta.
- H_rad je probna mera, apsolutni položaji zavise od PG. Šest mesta je konfiguracija za proračun opterećenja. Najpre proveriti jedno.

## Nedostajući ulazi

Za sledeće ulaze originalna imena fajlova nisu dostavljena. Oznake u tabeli služe za identifikaciju potrebne informacije, bez pretpostavljanja da dokument već postoji.

| Ulaz | Uticaj |
|---|---|
| Opis i prilozi PG | Blokiraju izdavanje zajedničkog zadatka. Potrebni su oslonci, gabarit, kinematika, sile i način povezivanja sa NC. |
| Stvarna ambalaža 5/10/20 L | Svetli otvor, ekscentricitet, ručka i dno utiču na prolaz i udar. Do potvrde koristiti imenovane omotače REF. |
| R01 i N09 | Nedostaju komplet creva i spoja sa merama i radijusima, izabrani predajnik, prijemnik i snop. Obeležiti ograničenja prostornih provera. |
| Fabrički detalji kupovnih delova i hemija | Potvrditi stvarne artikle i njihove revizije, svojstva proizvoda i sredstva za pranje. Bez toga nema konačnog izbora zaptivki i kliznih umetaka. |
| Lokalni šabloni i tabele Inventora | Otkriti na računaru za generisanje, evidentirati verziju, jezik, aktivni projekat i tačne korišćene šablone u dnevniku. |

## Tehnička dokumentacija

Osnovne mere za rad nalaze se u priloženim fajlovima. Sledeće veze služe za proveru API-ja i oznaka kada je mreža dostupna.

- [Inventor 2026 · Thread](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-Help/files/GUID-C0848D58-12CB-4605-8165-0836232927F0.htm)
- [Inventor 2026 · Hole and Thread](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-Help/files/GUID-162B828C-D6BA-4989-AA61-C9F4516D60D7.htm)
- [CreateStandardThreadInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/ThreadFeatures_CreateStandardThreadInfo.htm) · [CreateTapInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/HoleFeatures_CreateTapInfo.htm) · [HoleThreadNotes.Add](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/HoleThreadNotes_Add.htm)
