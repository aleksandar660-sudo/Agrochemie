# Zadatak za samostalan rad · Agrochemie DC-001 R07

Otvori u Codexu koren kloniranog projekta Agrochemie i pokreni sledeći nalog.

> Nastavi razvoj DC-001. Pročitaj HANDOFF.md, R07_FINAL/01_ZADATAK_R07.md i sve navedene tehničke ulaze. Izvrši ceo zadatak do maksimalno proverljivog rezultata. Za rad na ovom projektu odobreni su čitanje, lokalni upis, potrebne zavisnosti iz pouzdanih izvora, pokretanje provera, commit i push svih projektnih rezultata na javni aleksandar660-sudo/Agrochemie, grana main. Radi bez dodatnih pitanja za rutinske odluke u okviru dostupnih dozvola. Nastavi ostali rad ako neki alat nije dostupan. Ne čekaj odgovor dok postoji koristan posao koji možeš da završiš. Sve upisuj na računar u ovaj projekat, rezultate u R07_FINAL. Ažuriraj HANDOFF.md i pošalji svaku završenu etapu, uključujući završni ZIP sa dokumentacijom. Proveri udaljenu reviziju. Ne proglašavaj rad gotovim samo na osnovu plana ili lokalne kopije.

## Redosled rada

1. Proveri lokalnu granu, origin, poslednji commit, stanje radnog stabla, instalaciju Inventora 2026, šablone i dostupne biblioteke. Čuvaj sve postojeće izmene i izvorne modele. Uskladi lokalni main sa origin/main isključivo bez prepisivanja tuđih izmena.
2. Potvrdi tri koordinatna sistema, oslonce i mehanički hod. Zadrži jednu ravnu ploču, oba stuba i spuštena zadnja sedla. Izračunaj prostor za izabrane komponente. Parametre P, K i E zadrži izmenjivim.
3. Uporedi dve glave, dve papuče N06 i dva načina izrade sedla. Za neodlučene detalje izaberi obrazloženi, privremeni koncept radi provere i zabeleži alternative. Obeleži predloge REF. Ne pretvaraj ih u odobrene proizvodne mere. Propusti samo odluke koje zavise od fizičkih uzoraka ili izričitog konstruktorskog odobrenja.
4. Razradi jednu DC01 uz NC i PG. Ispitaj opterećenje i kinematiku za šest mesta. Koristi istu definiciju glave i šest pojava u probnom sklopu. Proveri slobodan izlazak nagore, odnos sa ventilom, pristup, udar, optiku, puni hod, međusobne kolizije, vijke, navoje, zaptivanje, montažu i servis. Ne ubacuj grbu. Creva i merači protoka ostaju zaseban sklop.
5. Sačuvaj izvorne modele, STEP delova i sklopa, crteže i PDF, BOM, interaktivni HTML, kod, rezultate testova, slike i izveštaj o otvorenim odlukama. Ako Inventor nije dostupan, napravi generator API/iLogic, neutralne modele i dostupne provere. Ne preimenuj neutralne formate u IPT/IAM. Generisanje i otvaranje u Inventoru označi odvojeno. Oprema ostaje isključivo digitalni koncept.
6. Ažuriraj 00_PROCITAJ_PRVO.md, HANDOFF.md, reviziju, poreklo fajlova i rezultate. Napravi R07_FINAL/DC001_R07_Kompletan_paket.zip sa svim potrebnim tehničkim fajlovima za predaju. Proveri CRC, kontrolne sume i otvaranje iz drugog foldera. Ne pakuj .git, komercijalne podatke ili samu izlaznu arhivu u nju samu.

## Objavljivanje

Repozitorijum je **javan**. Proveri svaku novu putanju i sadržaj arhiva pre slanja. Tehnički ulazi i rezultati pripadaju projektu. Izuzmi komercijalne ponude, kontakte, pristupne podatke, lokalne konfiguracije, logove sa ličnim podacima, cache i nepovezane fajlove.

Na kraju svake funkcionalne celine pregledaj git status, dodaj tačno namenjene fajlove, proveri git diff --cached --stat, napravi opisni commit i pošalji ga na origin main. Uporedi git rev-parse HEAD sa git ls-remote origin refs/heads/main. Sačuvaj izmene ako je mreža prekinuta i pokušaj ponovo posle drugih provera. Kada postoji samo GitHub aplikacija, koristi proverene blobove, stablo i commit sa trenutnim roditeljem, pa ažuriraj main uz proveru prethodnog SHA. Bez force push-a ili resetovanja. Ako postoji konflikt, sačuvaj obe verzije i izoluj nerešen deo. Ako je objava blokirana, sačuvaj git bundle i upiši poslednji potvrđeni udaljeni commit i preostale obaveze.

Handoff mora navesti gde se otvara rezultat, šta je zaista testirano i koje odluke Aleksandar treba da pregleda. Dozvola važi za ovaj projekat i ne menja tehnička ograničenja okruženja.
