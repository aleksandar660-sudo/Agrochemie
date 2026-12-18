"""R07.4 • matrica prijema, samo provereni izvodi iz iste revizije."""
import csv,re,os
from pathlib import Path
os.chdir(Path(__file__).parent)
src=Path('../R06_Integracija/Zadatak')
def get(name):return (src/name).read_text(encoding='utf-8-sig')
def write(name,cols,data):
 with open(name,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols);w.writerows(data)
answers="""A01 ? Inventor/SKLOP.md Nema registrovanog COM servera ni potvrđenih šablona.
A02 ? Inventor/Sklop_R07.iLogicVb Deset nativnih profila predviđeno, ostalih 60 tela bez istorije. Proveriti sve skice u IPT.
A03 ? Formati.csv Analitički 450/460/450 izvedeno. Nisu povezani IPT i crteži.
A04 ? Inventor/SKLOP.md 9−3,6=5,4 i 11,5−3,6=7,9. Nema merenja operacije.
A05 ? Inventor/SKLOP.md 9,2−3,5=5,7. Nema asocijativne oznake.
A06 ? Inventor/SKLOP.md Ponovno otvaranje zahteva sačuvan IAM i lokalne biblioteke.
B01 ? Inventor/SKLOP.md M4 samo omotač. Pilot R03 tek treba pokrenuti.
B02 ? Parovi.csv D01/D02 bez zapreminskog preseka, nominalni zahvat 5, efektivni izlaz i tolerancije nepotvrđeni.
B03 + Preklop.csv Pet preklopa čuva ceo R03 detalj. Ventil.csv za h0/10/12. Slobodan D05/D03 pri h0 deli 61,84 mm³, bez dokaza zaptivanja.
B04 ? Putanje.csv N01/G04 X110 prodor 392 mm³, X115 rezerva 3. Proveriti fizičku stegu i alat.
B05 + Servis.csv REF N04/N06 na z0/2/50 zazor 0,190026 i preklop 95/93/45. Opterećeni klizač i vodovi odvojeno.
B06 - Putanje.csv U08 dodiruje U06 i U07A na h13 i prodire na h14 i 19. Probni h10 i 12 imaju 3 i 1.
B07 - Senzori.csv Ø1 uz +0,25 na z2 ne daje puno pokrivanje za osnovnu zastavicu. Dodatak 0,5 prolazi probnu matricu.
B08 ? Formati.csv Uzorci grla, ručke i tacne nedostaju. Stvarni vodovi van faze.
B09 ? Putanje.csv REF izlaz z620, vrh cilindra 2717 na d−10. Rastavljanje i stvarni prostor nisu potvrđeni.
B10 + DC001_R07_Crtezi.pdf List 6 i Varijante_glave.csv pokrivaju četiri preseka za koncept. Predlog A zasebna N06.
C01 ? Nosaci.csv Izveden teret i lokalne reakcije. Potvrditi spoljne sile i prihvate.
C02 - Formati.csv Nagib 1° sa probnim greškama troši idealnih 8. Potrebni uzorci.
C03 - Stabilnost.csv Ø6 na 611 ima 324,6 N prema 482,55 N pri zastoju. Povrat i zaptivanje zahtevaju ogled.
C04 + Udar.csv Za 100 ms i 300 mm/s s=47<50, ostaje 3 i 48 preklopa. Pri 110 ms nema rezerve.
C05 + IZVESTAJ.md 6×3600/(6V+12) daje 300 i 163,64 kom/h za 10 i 20 L pri 10 L/min.
D01 ? BOM.csv 352 pojave. Nisu dostupni IAM BOM i baloni.
D02 ? DC001_R07_Crtezi.pdf Pregledano šest listova REF, nema odobrenih radioničkih crteža.
D03 ? Uvoz.csv Četiri uvoza i svih 70 definicija validni u OCP. Poređenje svake orijentacije i oznake posebno otvoreno.
D04 + html_test.py Edge 159.0.4402.55 offline, promene d z h X E, rotacija, presek i servis. Snimci Slike/.
E01 ? IZVESTAJ.md Nema prototipa za cikluse klizanja i vraćanja.
E02 ? Udar.csv Nema merenja sile oštećenja, kočenja i kosog kontakta.
E03 ? Blokade.csv Digitalna blokada, bez stvarne optike i upravljača.
E04 ? IZVESTAJ.md Nema merenja pritiska, curenja i odziva.
E05 ? Ciklus.csv Simulirani protok, bez uzoraka proizvoda i vage.
F01 ? Inventor/provera.py Raspored 61+141+150 proveren bez IAM.
F02 ? Inventor/SKLOP.md Pravilo zadato, nema izmerenih transformacija IAM.
F03 ? Putanje.csv Provereni izdvojeni parovi do z620, alat ograničen, fizički priključci nedostaju.
F04 ? Bilans.csv 126,45 kg REF. Nema potvrđenog zaustavljanja pod opterećenjem.
F05 + Varijante_glave.csv Poređenje faze 1 uz isti hod i silu. Konačno usvajanje van faze.
G01 + Hod_R07.csv racun.py proverio svih 4689 redova prema bazama R07. Maksimalna razlika 0 mm. Funkcije su linearne.
G02 - PROVERE.md P1200 ima 1100 prema 1442,5. Dodir na d207,5. Manjak 342,5.
G03 + Putanje.csv REF P1590 K390 prolazi, do dna 87,5 i kućišta 442,5. Direktni K0 ne prolazi, nedostaje 370 do uslova meha.
G04 ? BOM.csv Z12 do zadnje ravni 36. Z13 do ploče nula. Nedostaju stvarni kablovi i putanja ugradnje.
G05 ? IZVESTAJ.md Rezervni koncept nije aktiviran. IMT se nominalno uklapa.
G06 ? Inventor/SKLOP.md Dve osovine i jedan jaram u STEP. Kompenzacija i bočna sila nepoznate.
G07 ? BOM.csv Z01 1587,5. Čaure 1260 i 1510, konzola 727 maksimalno. Potvrditi dosede i rad pod opterećenjem.
G08 ? Nosaci.csv REF krak 10 do ploče, zid G01 2. Lokalna čvrstoća, klizanje i zavari nisu potvrđeni.
G09 ? Putanje.csv Prostor meha 80–600, rezerva prema sabijenom 20 na d510. Izabrati stvarni meh i ispitati demontažu.
G10 ? Uvoz.csv PG 61 i ukupno 352. Dve Z01 u oba izvoza, nema poređenja sa IAM.
H01 ? Formati.csv d500 daje 32/22/20, rezerva prema uzorku nepoznata.
H02 - Formati.csv H460 na d510 i h12 dodiruje traku. Detekcija uspešna, konfiguracija zabranjena. Vraćeno 450.
H03 ? IZVESTAJ.md Iznad 420 ostaje 112 na d0, pozadi 10. Nema stvarne tacne i ručki.
H04 - Putanje.csv Pri X350 alat R40×80 ulazi u krak. REF intervali zahtevaju isključenje zona stubova.
H05 - Putanje.csv Alat na U03 pri X290 ulazi 1,09767 mm³ u Z03. R40×55 proveriti sa stvarnom ručicom.
H06 - IZVESTAJ.md Za 20 N nagore i praznu glavu ostaje −0,73 N pri ubrzanju nadole. Stvarna reakcija nepoznata.
H07 - Senzori.csv N08 bez dodatka nema puno pokrivanje za sve greške. Blokade.csv proverava logiku, potreban stvaran senzor prisustva.
H08 - Udar.csv 110 ms troši 50 mm. Kočenje od 15 ne staje u krajnjih 10.
H09 ? Blokade.csv Simuliran kvar nadzora pri usponu, nema potvrđenog praga sile.
I01 + Bilans.csv Masa i CG iz pojedinačnih delova sa izdvojenim korekcijama, sadržajem, priborom i asimetrijom.
I02 ? Motor.csv Vrh 4,34 Nm i RMS 2,16 za dva brza hoda. Potvrditi radne krive, remen i stvarni ciklus.
I03 ? Nosaci.csv Reakcije i progibi REF. Nedostaju lokalna čvrstoća, stvarni vek i deformacije spojeva.
I04 ? IZVESTAJ.md Matrica kvarova i rezervisana zona. Nezavisna zaštita nije potvrđena.
I05 ? Ciklus.csv Simulacija šest protoka uz približan prizmatični sud. Nedostaju krive nivoa i pragovi.
I06 ? IZVESTAJ.md Probno 72 s bez rezerve. Pri 9,9 L/min sporijeg mesta cilj izostaje. Nema merenja."""
ans={a:(b,c,d) for a,b,c,d in [l.split(' ',3) for l in answers.splitlines()]}
R=[]
pg=['4689 kombinacija d,z,h i hod 1:1','P1200 kao negativni primer','Ravna ploča P1590 i spušteno sedlo K390, uporedi K0','Omotač serva i pogona pod jednom pločom','Rezerva sa maticom samo ako IMT otpada','Jedan pogon ispod ploče, dve osovine i kompenzacija','Ose 350 i 1550, čaure 1260 i 1510, dužina i dosedi','Krak do ivice ≥10 REF, bez prerade G01, dokaz spoja','Meh 80 do 600, uklanjanje i slobodan hod','Dve pune osovine u PG i sklopu, isto u prikazu i IAM']
for l in get('05_TESTOVI.md').splitlines():
 if not l.startswith('| T-'):continue
 id,task,crit,proof=[a.strip() for a in l.strip('|').split('|')][:4]
 k=id[2:];status,evidence,result=ans[k]
 if k[0]=='G':task='R07 • PG';crit=pg[int(k[1:])-1]
 if k=='H04':task='U03, alat i susedi po X';crit='Bez prodora na putu duž ivice i Z03, sa jednom ravnom pločom.'
 if k=='B05':task='Digitalno izdizanje zaključanog X bez vodova, z 0/2/50. Fizički deo E01.'
 if k=='F05':task='Uporediti četiri koncepcije za fazu 1.';crit='Preseci i obrazložen predlog za biro.'
 assert Path(evidence).is_file()
 R.append([id,task,crit,{'+':'PROŠAO','-':'NIJE PROŠAO','?':'NIJE IZVRŠEN'}[status],result,evidence])
assert len(R)==len(ans)==60 and len({r[0] for r in R})==60
write('05_Testovi_R07.csv',['ID','Postupak R07','Kriterijum','Status','Nalaz i ograničenje','Dokaz ili razlog'],R)
from collections import Counter
print(Counter(r[3] for r in R))
pr=list(csv.reader(get('02_PARAMETRI.csv').splitlines(),delimiter=';'))
changes=dict(PG_Baza='Ravna ploča',PG_Var='R07',PG_Zploca=1590,PG_Hbok=1490,PG_d=500,PG_Lstub=1587.5,PG_Mstub=31.46425,PG_Mpok=126.44954,PG_F=1739.82,PG_Fproba=2609.73,PG_Mvr=3.077,Os_RasponRef=611,Os_SilaRef=324.6,Gl_UgaoDovoda=67.7665,Cev_Duzina=408,Os_Duzina=654,Gl_Resenje='A REF',PG_Zservis=1837,Z_servis=620,Os_GornjiOdmak=210,Cev_GornjiOdmak=0,Z_vrh=-517,h_blokera=12,s_klipa=13,LR_Ugao=59.20677,LR_Sirina=33,LR_Dubina=9.9,LR_ZazorBok=.190026,LR_ZazorDno=.4,LR_ZfDonji=0,LR_ZmDonji=0,LR_Lf=95,LR_Lm=95,LR_Zahvat=95,LR_Spoj="odvojena",Opt_D=1,Opt_Visina=56,Opt_Z=62,Opt_Y=113)
a=[]
for row in pr[1:]:
 group,k,v,u,*rest=row
 if group.startswith('PG') and k not in changes and not group.startswith(('Integracija','PG • opterećenja')):continue
 a.append([k,changes.get(k,v),u,'R07 REF' if k in changes else 'R06 • '+row[5]])
for key,v in dict(P=1590,K=390,E=220,Z01=1587.5,Zjaram_d500=217.5,Zsina_d500=1337,N05_d500=1282,KS_dole=1260,KS_gore=1510,alat_R40_L=55,N08_dodatak=.5,Z_max_DC_dminus10=2717).items():a.append([key,v,'mm','R07 REF'])
write('02_Parametri_R07.csv',['Oznaka','Vrednost','Jedinica','Poreklo i status'],a)
s=get('04_SPOJEVI.md')
Path('04_Spojevi_R07.md').write_text('# R07 • Spojevi i granice REF\n\nZa položaje i rizike važi [izveštaj](IZVESTAJ.md). Ulazni zahtevi R06 za NC i DC slede do odeljka 6.\n\n'+s[s.index('## 1.'):s.index('## 6.')]+ '\n## 6. Ravna ploča i pogon\n\n'+Path('IZVESTAJ.md').read_text(encoding='utf8').split('## Vođenje i nosivost')[1].split('## NC')[0],encoding='utf8',newline='\n')

