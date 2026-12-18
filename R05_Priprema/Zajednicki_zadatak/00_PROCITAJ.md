# DC-001 R05 · Uputstvo za Codex

**Omni Projekt · AGRO-CHEMIE · 18.12.2026.**  
**KONCEPT – NIJE ZA IZRADU**

**RADNA VERZIJA · ČEKA SE OPIS POGONA.** Projekat ima tri povezana sklopa. DC je dozirna cev, NC nosač dozirnih cevi, a PG pogon zajedničkog podizanja. Pogon blokera je deo DC. Krovni IAM je prikaz međusobnih veza. Ovo je paket za nastavak pripreme. Sačekati ulaz za PG pre izdavanja naloga za izradu.

## Redosled posle kompletiranja zahteva za PG

1. Raspakuj ZIP u kratak lokalni direktorijum. Proveri SHA256.txt, ostavi IZVORI neizmenjen i rezultate piši odvojeno. Za rad nisu potrebni raniji razgovori. CSV 03 je registar za tri sklopa sa kolonom Sklop. PG je rezervisan do prijema podataka. Iz konačnog registra izvesti tri sastavnice i objedinjeni pregled.
2. Pročitaj [zadatak](01_ZADATAK_ZA_CODEX.md), [parametre](02_PARAMETRI.csv), [sastavnicu](03_BOM.csv), [spojeve](04_SPOJEVI.md), [testove](05_TESTOVI.md) i [pregled izvora](IZVORI/PREGLED.md). Oba CSV-a su UTF-8 sa BOM-om, razdvojena tačkom sa zapetom. Decimalni separator je zarez. Prazna mera znači otvorenu vrednost.
3. Prouči R03, položaje R04, kataloge i priloženi primer za Inventor. [Proračun ciklusa](DC001_R05_Ciklus.html) radi lokalno. Primeni tekuće odluke iz dokumenata 01–05. Stari modeli, primeri, nazivi delova i raniji prompt imaju samo referentnu ulogu.
4. **Prvo uradi fazu 1.** Isporuči kotirane preseke, račun, tabelu i preporuku za kompletne izvedbe gornje glave i za odvojenu ili integralnu papuču. Navedi rizike i pitanja koja zaista utiču na izbor. Zatraži odluku pre realizacije odabrane kombinacije.
5. **Posle izbora uradi fazu 2.** Izradi DC001_DC_R05.iam, DC001_NC_R05.iam i DC001_PG_R05.iam, poveži ih u DC001_R05.iam. Isporuči pripadajuće izvorne delove, tri sastavnice i povezane crteže, izvoze, kod, zajednički interaktivni pregled i zapisnik. Ako nema Inventora, primeni E3 i razlikuj isporučen kod od izvršenog testa.

## Šta je rešeno

- Vertikalni lastin rep otvoren nagore, bez zadržavanja glave. N06 i N08 su na DC. N04 i N05 ostaju na NC. R04 polutke i vertikalni ST12M su odbačeni.
- Jedan protok, signal merača i kompenzacija zatvaranja. Cilj je 300 kanistera/h za 10 L sa šest istovremenih glava. Za 20 L zadržava se protok po glavi. Jedno mesto je predmet modelovanja.
- Najmanje 6 bar na cilindru i do 3 bar ispred blokera. Gubitak vazduha isključuje pumpe. Zaseban opružni povrat nije zahtevan. Proveriti stvarno rasterećenje i nakapavanje.
- 2 mm do signala i 50 mm vođenog izdizanja su ciljevi provere. Iznad 50 mm put ostaje slobodan. Mera 450 mm, DN40, tip cilindra i probni hodovi nisu konačne proizvodne mere.

Paket sadrži projektne zahteve i ulaze. Modeli R05, crteži i rezultati ispitivanja su buduće isporuke. Prethodni pilot za M4 nije kompajliran ni izvršen u Inventoru.

## Čitanje registra delova

Količina_po_DC01 odnosi se na jedno mesto, a Količina_zajednička na celu gredu. Zajedničke elemente dodati jednom. Nula u prvoj koloni ne uklanja gredu iz sklopa. Crta označava nepotvrđenu količinu. PG je zasad rezervisana stavka. Arhivski IZVORI/02_R04/Sastavnica_R04.csv služi za proveru R04. Stare oznake K01/K02 i V01–V04 nisu oznake tekućeg registra. Za R05 koristiti 03_BOM.csv.
