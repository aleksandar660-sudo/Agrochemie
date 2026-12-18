# DC-001 R07 · Pilot za Inventor 2026

**Status u Inventoru — NIJE IZVRŠEN.** Fajl [PG_R07.iLogicVb](PG_R07.iLogicVb) je spoljno pravilo za izradu probnog podsklopa. Svaki izlaz nosi oznaku REF. Potrebno je izvršavanje na računaru sa Autodesk Inventorom 2026 i dodatkom iLogic. Provera formule hoda odvojena je od provere modela.

## Pokretanje u birou

1. Aktiviraj lokalni Inventor projekat sa upisivim Workspace folderom. Proveri prazne metričke ISO šablone za IPT, IAM i IDW ili Inventor DWG. Otvori prazan dokument. Pravilo pravi nova dokumenta.
2. U iLogic Browser otvori External Rules, dodaj ovaj folder i pokreni PG_R07.iLogicVb preko Run Rule. Po potrebi koristi lokalno odobreni folder za pravila.
3. U Workspace folderu pronađi novi direktorijum PG_R07 sa vremenom i jedinstvenim nastavkom. Pregledaj PROVERA.txt. U slučaju greške zadrži parcijalni izlaz za dijagnostiku. Pri ponovnom pokretanju pravilo pravi zaseban direktorijum.
4. Očekuje se devet različitih IPT definicija, DC001_PG_R07_REF.iam sa 16 pojava i 48 Flush veza, pa asocijativni prednji pogled u raspoloživom formatu crteža. Ako generisanje crteža zakaže, proveri zasebnu poruku u dnevniku. IPT i IAM se snimaju pre toga.

## Šta proverava pravilo

- Radne kote su u mm. Numerički ulazi za geometriju i dužinske parametre pretvaraju se u cm deljenjem sa 10. Koordinatni početak skice dolazi iz projektovanja izvorne radne tačke. Pravilo proverava potpunu definisanost skice i jedno zatvoreno telo po delu.
- Visina ravne ploče je 1.590 mm. Z01 je šuplja osovina Ø50/29,7. Probna dužina 1.587,5 mm obuhvata osni razmak 1.509,5 i dodatke 40 + 38. Z03 ima gornji prihvat, spušteni krak, gornju usnu i donju papuču. Položaji prate geometrijske baze iz [pg07.py](../STEP/pg07.py).
- Zajednički hod se upravlja iz IAM parametra PG_spust. Veze koriste osnovne ravni sklopa i njihove parove na delovima. Nije predviđeno slobodno vučenje mišem. Pravilo prolazi d = −10, 0, 250, 500 i 510 mm i vraća početni položaj 500. Proverava stanje veza i očitava stvarni Z centra jarma iz transformacije centralnog bloka. Krajnje rezerve važe samo za digitalni ogled.
- Ako se promene plateTop, dropK ili reachE, ponovo generiši komplet u novom folderu. Promena tih vrednosti samo u IAM-u menja položaje, dok dužine već snimljenih delova ostaju lokalni IPT parametri. Početni slučaj K = 390, E = 220. Opseg drugih vrednosti zahteva novu proveru spojeva.

## Prijemni ogled u Inventoru

| Provera | Očekivani rezultat | Status |
|---|---|---|
| U IAM-u promeni PG_spust sa 500 na 250 mm i osveži crtež | Jaram sa Z 217,5 prelazi na 467,5. Oba gornja prihvata prelaze sa 1.727 na 1.977. Ploča ostaje na 1.590. | NIJE IZVRŠEN |
| Na R03P_REF privremeno promeni PG_otvor sa 56 na 58 mm | Oba prolaza prate izmenu. Razmak osa ostaje 1.200. U BOM-u je jedna ploča. Vrati na 56. | NIJE IZVRŠEN |
| Vrati hod na 500, sačuvaj, zatvori i ponovo otvori IAM i crtež | Nema izgubljenih referenci. Sve veze su rešene i prikaz prati model. | NIJE IZVRŠEN |

## Preostali rad

Ovo je probni model mehanizma vođenja. Profili jarma su puni pravougaoni omotači. U pilotu su oštri uglovi, spojena usna je izdvojena geometrijski, a detalji vijaka, čaura, cilindara, pogona, meha, zaštite i nosača DC nisu izvedeni. Masa iz pilota nije prihvatljiva za dimenzionisanje. U modelu nema navoja. Tabele za Thread i Tapped Hole treba prethodno proveriti u zasebnom pilotu R03 i potom uvesti po potvrdi stvarnih spojeva.

Otvoreno ostaje potpuno povezivanje parametara između dokumenata, završetak nativnih DC, NC i PG, provera kontakata i kolizija, funkcionalne kote, preseci, proizvodna dokumentacija, provera BOM-a, PDF i neutralni izvoz iz Inventora. [Zajednički tehnički zadatak](../01_ZADATAK_R07.md) ostaje merodavan.

## Autodesk API za proveru

[GetTemplateFile](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/FileManager_GetTemplateFile.htm) · [DraftingStandardEnum](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/DraftingStandardEnum.htm) · [AddByProjectingEntity](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/PlanarSketch_AddByProjectingEntity.htm) · [AddTwoPointDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/DimensionConstraints_AddTwoPointDistance.htm) · [AddFlushConstraint](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-API/files/AssemblyConstraints_AddFlushConstraint.htm)
