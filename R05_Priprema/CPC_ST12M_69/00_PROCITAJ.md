# DC-001 · CPC ST12M-V0-N-69

**Omni Projekt · Agro-Chemie · 17.12.2026.**  
Kandidat za nezavisno izdizanje jedne dozirne glave pri kontaktu sa kanisterom. Greda R04 ostaje nepromenjena. Ovaj paket prikazuje samo vođicu.

## Pregled

Otvorite **CPC_ST12M_69.html** u pregledaču. Prevlačenjem se menja ugao posmatranja. Pomeranjem klizača odaberite relativni položaj po Z. Plavosiva šina je fiksna u odnosu na nosač, a zeleni deo bi nosio glavu. Boje služe za prepoznavanje delova.

**CPC_ST12M_69_REF.stp** je naš referentni STEP AP214 iz kataloških mera. Fabrički STEP nije preuzet. Za uvoz u Inventor izaberite otvaranje STEP sklopa uz očuvanje strukture delova. Ako želite da pomerate tela u Inventoru, učvrstite šinu i definišite klizni spoj po Z. STEP prikazuje centriran položaj bez zadatih ograničenja kretanja. Oba tela su dostupna i zasebno u folderu Delovi.

## Mere i položaj

Katalog je u **CPC_ST_Katalog_52-57.pdf**. Treća strana izvoda sadrži tvornički crtež i tabelu. U tabeli ST12M birati srednji red sa Ls = 69 mm.

| Stavka | Vrednost u mm |
|---|---|
| Dužina šine Lr / klizača Lb | 75 / 75 |
| Širina W / visina sklopa H | 27 / 13 |
| Šina W1 × h1 | 12 × 7,5 |
| Klizač W × h2 | 27 × 10 |
| Šina | 3 × Ø3,5 prolazno, upuštenje Ø6 dubine 4,5 |
| Prihvat klizača | 6 × M3 dubine 3,5 u dve kolone na razmaku 20 |
| Korak po Z za oba dela | 25 |

Nula je na sredini zadnje montažne ravni šine. Osa Z prati hod. Ravan prihvata klizača je na Y = 13. Tri otvora šine su na X = 0, a šest navoja klizača na X = ±10. Svi redovi su na Z = −25, 0 i +25 u srednjem položaju.

## Pre odluke o ugradnji

**69 mm je ukupan hod.** Za centriran model prikazujemo ±34,5 mm. Preostali hod do kraja u prikazu je geometrijski. Radno naleganje glave mora imati svoj oslonac i rezervu do krajeva. Namena je da cela glava, uključujući cilindar i zastavicu, može da se podigne u odnosu na gredu dok se servo zaustavlja. Proveriti silu pokretanja pri kosom kontaktu i punom crevu, vraćanje i ponašanje kaveza pri vertikalnoj montaži, položaj optičkog snopa i stvarni zaustavni put. V0 označava zazor i sam po sebi ne garantuje potrebnu silu aktiviranja.

U R04 je između prednje ravni ploče i oboda cevi na osi ostalo 54 − 16 − 31 = 7 mm. Ako se vođica od 13 mm postavi direktno između njih, nedostaje bar 6 mm i pre dodavanja prihvata cevi. Položaj i izvedba nosača su otvoreni.

## Granice modela

Model služi za razmatranje rasporeda. Žlebovi, obaranja ivica i unutrašnji zazori su uprošćeni. Čeone pločice su uključene u nominalnu dužinu. Kavez, kuglice i čeoni vijci su izostavljeni. Pristupni otvori kroz klizač Ø6,2 su procena za prikaz. M3 je prikazan glatkim cilindrom nominalnog prečnika. Ne koristiti model za izradu, određivanje mase, konačnu proveru kolizija niti odobrenje nabavke.

Proverena su dva zatvorena tela, orijentacija ivica, zapremine, glavne mere i struktura STEP sklopa. Uvoz u Autodesk Inventor nije isproban.

## Izvori

- [CPC Europe · katalog i crtež](https://cpc-europe.com/wp-content/uploads/2024/04/stroke_slide_linear_guides.pdf#page=3)
- [CPC · konfigurator ST12M](https://cpc.partcommunity.com/3d-cad-models/st-element-st12m-st-miniature-stroke-slide-series-cpc-europa?info=cpc%2Flinear_guide%2Fst_miniature_stroke_slide_series%2Fst_series_12asmtab.prj) — proveriti izbor LS 69, PL V0, AC N, POS 0 i dužine LR = LB = 75. Portal pri otvaranju može prikazati varijantu LS 44.
- [CPC Europe · serija ST](https://cpc-europe.com/cpc-cells/linear-guides/mini-stroke-slide-linear-guides/)

