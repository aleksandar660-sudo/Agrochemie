# DC-001 · Agro-Chemie · Dopuna projektnog zadatka za Codex

Nastavi postojeći zadatak za Codex u ovom razgovoru. Dodaj zaseban podsklop „DC-001 Z osa — donji pogon i jaram“ i definiši kako se povezuje sa gornjim sklopom koji već modelujemo. Ugradi ovu dopunu u zajednički zadatak. Sačuvaj dogovorene komponente i geometriju gornjeg sklopa. Ako postoji raniji opis podizača, za njegov položaj i granice koristi ovu reviziju P04.

## 1. Granica sklopa i smer kretanja

**Ceo pogon i jaram su u kućištu punilice, ispod fiksne noseće ploče, tokom celog hoda. Samo dve pokretne vertikalne osovine prolaze kroz ploču nagore.**

- Fiksna noseća ploča vezana je za ram. U ovom podsklopu razradi samo vezu s pločom, potrebne otvore, kućišta ležajeva, centriranje, pričvršćenje, zaptivanje i servisni pristup. Koristi postojeću ploču kao referencu ako je već modelovana.
- Na donjoj strani ploče su dva fiksna kućišta sa po dve linearne kuglične čaure. Osovine se kreću kroz njih. Donji krajevi osovina vezani su za zajednički kruti jaram. Jedan centralni pogon pokreće sredinu jarma. Jedan servo je paralelan sa osom pogona. Predvidi prenos zupčastim remenom.
- Prilikom podizanja jaram, obe osovine i postojeći gornji sklop istovremeno idu nagore za isti iznos. Pri spuštanju zajedno idu nadole. Ploča, kućišta čaura, telo pogona i servo miruju.
- U varijanti sa električnim cilindrom klipnjača je okrenuta nadole i završava se na jarmu unutar kućišta. Uvlačenje podiže, izvlačenje spušta. Klipnjača ne prolazi kroz noseću ploču. Predvidi zglobnu ili kompenzacionu vezu koja prenosi aksijalnu silu bez uvođenja bočnog opterećenja u klipnjaču.
- Gornja greda od 1.900 mm sa šest dozirnih cevi već je predmet drugog podsklopa. Ovde ne crtaj ponovo gredu, cevi, kolica, ventile, gnezda ni creva. Greda i donji jaram su dva odvojena dela, na suprotnim stranama fiksne ploče. Osovine u glavnom sklopu modeluj samo jednom. Ako ih gornji sklop već sadrži, preuzmi njihove ose i veze.

## 2. Zajedničke kote

Zadrži koordinatni sistem postojećeg projekta. Za lokalni presek, ako nema druge konvencije, koristi X duž grede, Y prema transporteru i Z nagore. Lokalna referenca Z = 0 je gornja površina fiksne ploče. Posebno navedi kotu ploče prema podu. Sve mere su u mm.

| Veličina | Dogovor ili polazna mera |
|---|---|
| Gornja površina transportera | 800 iznad poda, potvrđeno |
| Radni hod po Z | 500 |
| Brzi hod | Do 300 mm/s pri potapanju i izvlačenju. Profil usporiti pri ulasku u grlo i uskladiti sa progresivnim punjenjem. |
| Broj pogona | Jedan centralni pogon i jedan paralelno postavljen servo |
| Razmak osovina | Najmanje 800. Polazno 1.200, simetrično oko pogona, X = ±600 u odnosu na sredinu. Ako je X = 0 na levom kraju grede, ose su na 350 i 1.550. |
| Izbačaj prema transporteru | Oko 200 od ravni osovina do osa dozirnih cevi. Koristi kao podatak za opterećenje i vezu sa gornjim sklopom. |
| Pokretne osovine | Kandidat Tuli WH 50/h6, kaljena šuplja osovina Ø50/29,7, nominalno 9,91 kg/m |
| Vođenje | Kandidat 4 × INA KS50-PP, Ø50 × Ø75 × 100. Proveriti kućišta H7, zazor i paralelnost. |
| Centri čaura | Početno 250 po visini, centar prve 60 ispod donje strane ploče, druge 310 ispod iste ravni |

Stvarna visina ploče i čista visina kućišta nisu zaključane. Očekuje se preko 1.000 mm. Visina trake od 800 mm nije visina kućišta. Dužine osovina iz starih skica od 1.000 i 1.600 mm nemoj usvajati. Izvedi ih iz zajedničkog CAD-a, između donje veze s jarmom i gornje veze, uz dodatke za oba prihvata. Ne prenosi raniji proračun ugiba koji je pretpostavljao da je greda ispod ploče.

## 3. Prvo proveri da li pogon staje

Ako glavni model ima kote rama, izvuci ih iz njega i prikaži stvaran visinski lanac. U suprotnom ostavi ih parametarskim. Koristi sledeći primer samo za poređenje.

- Vrh ploče je probno 400 iznad trake, dakle 1.200 iznad poda. Debljina ploče je probno 20. Unutrašnje dno je probno 80 od poda.
- Čista visina od donje strane ploče do unutrašnjeg dna u tom primeru iznosi 800 + 400 − 20 − 80 = 1.100.
- Proveri i spoljnu granicu odozgo. Podizanje ploče radi smeštaja pogona ograničeno je najnižim položajem postojeće grede, prihvatima osovina i sabijenim zaštitnim mehovima. Ne pomeraj traku ili postojeću gredu da bi prividno rešio koliziju.

### A. Polazni kandidat iMotion IMT 050

Proveri iMotion IMT 050, kuglično vreteno 16 × 10, paralelni servo, remenski prenos početno 1 ∶ 1. Potreban radni hod je 500. Za uporedni proračun uzeta je rezerva r = 10 na oba kraja, pa je probni mehanički hod S = 520. Dobavljač treba da potvrdi koja izvedba pokriva taj radni hod.

| Član visinskog lanca odozgo nadole | mm | Osnova |
|---|---:|---|
| Nosač i remensko kućište iznad cilindra | 80 | Procena, zavisi od motora i adaptera |
| Profil sa oba poklopca | 664 | 85 + S + 29,5 + 29,5 |
| Nos do ramena uvučene klipnjače | 38,5 | 28 + 10,5 |
| Rame klipnjače do ose jarma | 60 | Procena sa spojem. Navoj M16 × 1,5 dužine 32 je uračunat u spoj. |
| Pun mehanički hod | 520 | Parametar za proveru |
| Od ose do donje ivice jarma | 40 | Probna visina jarma 80 |
| Zazor do dna | 40 | Procena |
| **Potrebna čista visina** | **1.442,5** | **Oko 1.450 za planiranje** |

U radnim krajnjim položajima osa jarma je probno 852,5 i 1.352,5 ispod donje strane ploče. Za tačno 500 mehaničkog hoda bez dodatne rezerve zbir je 1.402,5. Hod utiče i na dužinu tela i na izvlačenje. U probnih 1.100 nedostaje 342,5 sa rezervama. Ne prikazuj ovu montažu kao prihvaćenu ako jaram prolazi kroz dno. Proveri stvarne dimenzije adaptera i dozvoljeni položaj montaže kod iMotion-a.

### B. Kraća varijanta samo ako direktni cilindar ne staje

Zadrži jedan paralelni servo, isti donji jaram, dve osovine i fiksnu ploču. Za proveru prostora koristi centralno rotirajuće kuglično vreteno između oslonaca, sa maticom u jarmu. Smesti motor izvan putanje jarma po dubini. Ovo je alternativna arhitektura za razradu, nije potvrđen kataloški proizvod niti automatska zamena za IMT 050.

Primer visine je 360 do donje ivice čaura + 20 zazora + 80 visine jarma + 520 mehaničkog hoda + 100 za donji oslonac, prenos i zazor = **1.080 mm**. Osa jarma za radni hod ide od 430 do 930 ispod donje strane ploče. U primeru od 1.100 preostaje samo 20. Proveri prostor matice, oba oslonca, remena, motora, kablova i servisnog pristupa. Potvrdi nosivost, izvijanje i kritičnu brzinu pre konačnog izbora. Prikaži ovu opciju odvojeno ako je neophodna.

## 4. Pogon, opterećenje i provere

- Dogovorene su serije Festo EMMT-AS i CMMT-AS. Kandidati za proveru su EMMT-AS-100-S-HS-RMB sa kočnicom, šifra 5255529, i CMMT-AS-C5-11A-P3-MP-S1, šifra 8143167, uz pretpostavljeno napajanje 3 × 400 V. Kontroler se vodi u elektroopremi, van mehaničkog podsklopa.
- Za početnu procenu koristi ukupno 105 kg pokretne mase, uključujući spoljni teret. Ranijih 88,6 kg odnosilo se na pogrešnu geometriju. Ne sabiraj 105 kg sa masom grede. U konačnom proračunu zameni procenu masom svih pokretnih delova iz glavnog modela, sa stvarnim osovinama i punim crevima.
- Pri a = 3 m/s² i dodatnom ukupnom otporu od 120 N, F = 105 × (9,81 + 3) + 120 = 1.465 N zaokruženo. Sa početnim faktorom 1,5 traži oko 2.200 N. Pri koraku 10 mm i brzini 300 mm/s vreteno radi na 1.800 o/min. Proveri stvarnu radnu tačku, trenje, inercije, vršni i efektivni moment, kočenje, broj ciklusa i vek.
- Proveri krutost jarma, izvijanje i savijanje osovina, reakcije u čaurama, izbačaj tereta prema transporteru i asimetrično povlačenje creva. Zadrži funkciju nezavisnog podizanja cevi pri udaru i signala za zaustavljanje iz gornjeg sklopa. Ne modeluj je ponovo.
- Predvidi prostor za nezavisnu zaštitu od pada na strani tereta prema proceni rizika i mehanički oslonac za servis. Kod prekida remena motorna kočnica gubi vezu s teretom.

## 5. Šta da dodaš u zajednički zadatak za Codex

1. Napravi parametarski donji podsklop sa jasno odvojenim fiksnim i pokretnim delovima. Postojeći gornji sklop poveži preko dve zajedničke ose. U samostalnom prikazu donjeg podsklopa osovine prikaži presečene na gornjoj površini ploče.
2. Prikaži prednji i bočni presek, donju površinu ploče, položaj rupa i centriranja, vezu pogona i jarma, i visinski lanac. Razdvoji kataloške mere, probne mere i mere izvedene iz postojećeg modela.
3. Proveri 0, 250 i 500 mm i ceo međuhod, uključujući krajnje rezerve. Prijavi minimalne zazore i svaki sudar. Ako neka mera nedostaje, prikaži potrebnu vrednost i zadrži parametar otvoren.
4. Uključi u postojeće isporuke izvorni parametarski model, STEP donjeg sklopa, pregled veza prema glavnom sklopu i listu komponenti. Obeleži zamenske CAD modele i oznake koje još nisu potvrđene. Ne dupliraj deo koji već postoji u glavnom sklopu.
5. Pre zaključavanja izbora prikaži koja izvedba stvarno staje u raspoloživu visinu i koliko je prostora preostalo. Ne tretiraj probnu geometriju kao odobrenje za proizvodnju ili naručivanje.

Prateći interaktivni proračun je DC001_Podizac_1xIMT050.html, revizija P04. Ovaj tekst je dovoljan i bez HTML-a.

## Izvori za proveru

- [iMotion IMT 050, paralelna montaža i mere](https://www.imotion.com.tr/en/imt-050/)
- [Tuli WH, šuplje osovine](https://www.tuli.si/media/custom/upload/WH_hollow_shaft.pdf)
- [Schaeffler INA, vođenje po osovinama](https://www.schaeffler.com/remotemedien/media/_shared_media/08_media_library/01_publications/schaeffler_2/catalogue_1/downloads_6/wf1_de_en.pdf)
- [Festo motor](https://ftp.festo.com/Public/PNEUMATIC/SOFTWARE_SERVICE/Datasheet/EN_GB/5255529.pdf) i [kontroler](https://ftp.festo.com/public/PNEUMATIC/SOFTWARE_SERVICE/DataSheet/EN_GB/8143167.pdf)
- [BREITNER, snimak oko 4,5–6,3 s](https://breitner-filling-machines.com/wp-content/uploads/sites/3/2025/09/breitner_home_video.mp4#t=4.5,6.3) i [fotografija stubova](https://breitner-abfuellanlagen.de/wp-content/uploads/2025/08/breitner-abfuellmaschinen-idl-mdl-kanister-detailansicht05.jpg). Reference pokazuju gornje vođenje i kretanje cevi. Unutrašnja konstrukcija u kućištu je naš predlog za DC-001.
