# DC-001 R07 · Provera položaja

**Koncept za pregled.** Jedna ravna ploča iznad pogona, dve osovine i dva spuštena zadnja sedla. Sve kote su u mm od poda, a zazori predstavljaju razlike koordinata u navedenom smeru.

**Izvršeno** — digitalna provera 4.689 kombinacija. Spuštanje podizača d od −10 do 510 u koracima po 1, izdizanje glave z ∈ {0, 2, 50} i otvaranje h ∈ {0, 10, 12}. Proverene su nezavisnost pomaka i stalna razlika osa prihvat–jaram od 1.509,5. Radni hod je 0–500. Krajnje rezerve i kombinacije udara sa otvorenim ventilom služe samo digitalnoj proveri.

Probno P = 1.590, debljina ploče 20, dno kućišta 80, traka 800, K = 390, E = 220, H_rad = 450. P04 za IMT traži 1.442,5 uključujući donju rezervu 40. Raspoloživo je 1.490. Najmanja kota ploče po tom lancu je 1.542,5.

| Provera | Najmanje | Položaj |
|---|---:|---|
| Jaram do dna kućišta | 87,5 | d = 510 |
| Jaram do donje čaure | 442,5 | d = −10 |
| Prostor za meh iznad zaptivača | 80 | d = 510, posle sabijene dužine 60 ostaje 20 |
| Krak sedla do ivice ploče po Y | 10 | Krak debljine 15, ivica na Y = 60 |
| Zadnji zid grede do ploče po Y | 25 | Zadnji zid na Y = 85 |
| Kanister do kućišta po Y | 10 | Zadnja strana 150 iza grla |
| Vrh otvorenog blokera do trake | 20 u radu, 10 na rezervi | d = 500 ili 510, z = 0, h = 12 |

Tri namerno loša slučaja daju očekivane rezultate. Za ploču na 1.200 nedostaje 342,5 visine. Pri K = 0 i d = 510 nedostaje 370 za prihvat sa mehom. Pri nepromenjenoj putanji šine, H_rad = 460, d = 510, z = 0 i h = 12 vrh dodiruje traku.

**Otvoreno za proveru u CAD-u i na prototipu** — puni obimi delova, vijci, tolerancije, ugibi, unutrašnje dno i grlo stvarnog kanistera, dinamika, zaustavljanje, zaštita od pada i bezbednost mašine. Zazor do unutrašnjeg dna je manji od visine vrha iznad trake za kotu unutrašnjeg dna iznad trake. Nema potvrde za izradu ili puštanje u rad.

Pokrenuti `python Provera_R07.py --check` u ovom folderu za proveru postojeće tabele. Bez opcije `--check` skripta ponovo upisuje `Hod_R07.csv` u isti folder. Python 3.9 ili noviji, bez dodatnih paketa.
