from pathlib import Path
from collections import Counter
import json, csv
from loads import scenario
mat = 'AISI 316'
def rows():
    items=json.loads(Path('placements.json').read_text(encoding='utf8'))
    paths=Counter(a[0] for a in items)
    groups=[
    ('G01','Profil 100 × 60 × 2, L = 1.880',mat,'Zavareni sklop • probni presek'),
    ('G02','Krajnja ploča 100 × 60 × 10',mat,'4 × M8 po strani • spoj otvoren'),
    ('G03','Obrađena letva 1.840 × 40 × 10',mat,'44 × M4 i 6 × M5'),
    ('G04','Graničnik 16 × 27 × 28',mat,'Srednji je dvostran'),
    ('G05','Šina MR12W, L = 880','CPC • kaljeni inox','Posebna dužina • 20 / 40 / 20'),
    ('12WN','Kolica CPC MR12WN SU','CPC • kaljeni inox','Ulazni STEP za SU/ZU • poručiti SU'),
    ('HK','Ručna stega HK1200MW','Zimmer • po katalogu','REF • pribaviti original ili uzorak'),
    ('N01','Ploča nosača 85 × 74 × 7',mat,'8 × Ø3,4 i 2 × Ø5,5'),
    ('N02','Zadnja polutka obujmice',mat,'2 × M5 kroz • otvor u paru'),
    ('N03','Prednja polutka obujmice',mat,'2 × Ø5,5 • otvor u paru'),
    ('V_M3','Vijak M3 × 10, imbus 2,5','A4 • predlog','Kolica i stege • potvrditi klasu'),
    ('V_M4','Vijak M4 × 10, imbus 3','A4 • predlog','Šine • potvrditi klasu'),
    ('V_M5x16','Vijak M5 × 16, imbus 4','A4 • predlog','Zadnja polutka • potvrditi klasu'),
    ('V_M5x35','Vijak M5 × 35, imbus 4','A4 • predlog','12 za obujmice i 6 za graničnike'),
    ('01_','Bloker Ø30',mat,'R03 • slepi spoj M4'),
    ('02_','Osovina Ø6 sa ramenom',mat,'R03 • produžen prav deo'),
    ('03_','Sedište Ø32',mat,'R03 • predviđeno zavarivanje'),
    ('04_','Donja vođica Ø28','Polimer • potvrditi','R03 • proveriti osiguranje'),
    ('05_','O-ring 2118, 21,89 × 2,62','Elastomer • potvrditi','R03 • izbor po formulaciji i pranju'),
    ('U01','Dozirna cev Ø32 × 1,5 × 513',mat,'Nastavak na sedište R03'),
    ('U02','T-komad Ø32 / Ø29',mat,'Razraditi spoj i obradu vara'),
    ('U03','Priključak proizvoda Ø50,5',mat,'REF • standard spoja otvoren'),
    ('U04','Kućište zaptivke Ø36',mat,'Potvrditi spoj i drenažu'),
    ('U05','Zaptivka osovine Ø6 / 12 × 5','Elastomer • potvrditi','REF • dinamička zaptivka'),
    ('U06','Gornja čaura Ø6,2 / 12 × 5','Polimer • potvrditi','REF • uskladiti sa vođicom'),
    ('U07','Nosač cilindra Ø48 sa prozorima',mat,'Definisati vezu i osiguranje'),
    ('U08','Stezna čaura Ø6','Inox • predlog','REF • izabrati izvedbu i proreze'),
    ('U09','Navrtka za ključ 17','Inox • predlog','Upariti sa čaurom i spojnicom'),
    ('U10','Spojnica Ø18','Inox • predlog','REF • provera aksijalne sile'),
    ('U11','Klipnjača Ø12','Prema cilindru','REF • sastavni deo U12'),
    ('U12','Pneumatski cilindar, hod 10','Prema proizvođaču','REF • izbor prema pritisku i sili'),
    ('U13','Pneumatski priključak A','Prema proizvođaču','REF • gabarit Ø12'),
    ('U14','Pneumatski priključak B','Prema proizvođaču','REF • gabarit Ø12')]
    out=[]
    for i,(prefix,name,m,note) in enumerate(groups):
        file,=[f for f in paths if Path(f).stem.startswith(prefix)]
        key={5:'K01',6:'K02',10:'V01',11:'V02',12:'V03',13:'V04'}.get(i,prefix.rstrip('_'))
        out.append([key,name,paths[file],m,note,file])
    assert len(out)==len(set(x[-1] for x in out))==len(paths)==33 and sum(x[2] for x in out)==275
    return out
def write():
    with open('Sastavnica_R04.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';')
        w.writerow(['Poz.','Naziv','Kom. u CAD-u','Materijal / izvor','Napomena','STEP datoteka'])
        w.writerows(rows())
    with open('Raster_i_ugib.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';')
        w.writerow(['Raster [mm]','Zid [mm]']+['DC0'+str(i+1) for i in range(6)]+['Masa [kg]','Ugib [mm]','Ugao [°]','Pomak vrha Y [mm]','Zazor kanistera 300 [mm]','Bočno do ivice grede [mm]'])
        for p in [128,150,200,250,300,310,334.4]:
            for wall in [2,3]:
                xs=[round(950+(i-2.5)*p,2) for i in range(6)]
                a=scenario(t=wall,X=xs)
                vals=[p,wall]+xs+[a[k] for k in ['mass','w_mm','twist_deg','tip_y_total_mm']]+[p-300,xs[0]-150]
                w.writerow([str(round(v,5)).replace('.',',') for v in vals])
if __name__=='__main__':write()
