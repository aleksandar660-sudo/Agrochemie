"""R07.2. N, mm, s, kg. Samo digitalni proračun."""
import os,csv,sys,re
from pathlib import Path
from math import *
import numpy as np
os.chdir(Path(__file__).parent)
sys.path.insert(0,'../R06_Integracija/Zadatak/IZVORI/02_R04')
import loads as L
def rows(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig'),delimiter=';'))
def tab(f,h):
 w=csv.writer(open(f+'.csv','w',encoding='utf-8-sig',newline=''),delimiter=';',lineterminator='\n')
 w.writerow(h.split())
 return lambda *a:w.writerow([round(x,6) if isinstance(x,float) else x for x in a])
B=rows('BOM')
assert len(B)==352 and all(r['valid']=='True' and r['tela']=='1' for r in B)
assert len(rows('Parovi'))==763 and not any(float(r['presek_mm3']) or float(r['razmak_mm'])<0 for r in rows('Parovi'))
A=rows('Hod_R07')
assert len(A)==4689
for r in A:
 d,z,h,j,k,t,n,u=map(lambda s:float(s.replace(',','.')),list(r.values())[:8])
 assert (j,k,t,n,u)==(717.5-d,2227-d,1837-d,1782-d,1332-d+z-h)
raw=[]
for r in B:
 if int(r['pokretno']):
  raw.append([r['instanca'],float(r['kg_REF']),*[float(r[i+'cg']) for i in 'XYZ']])
def cg(q):
 a=np.array([v[1:] for v in q]);return a[:,0].sum(),*np.average(a[:,1:],axis=0,weights=a[:,0])
q0=[[k,.061 if 'HK1200' in k else .065 if 'MR12WN' in k else m,x,y,z] for k,m,x,y,z in raw]
for tag in ['PG','NC','DC','DC01','NC01','PG_Z03','']:
 print(tag or 'sve',*[round(i,5) for i in cg([r for r in raw if r[0].startswith(tag)])])
q=q0+[['DC0%d_tecnost'%i,.50,200+300*(i-1),215,1180] for i in range(1,7)]
q+= [['PG_dodatak',3,950,0,217.5]]
m,x,y,z=cg(q);g=12.81
w=tab('Bilans','slucaj d kg X Y Z N_uz_120 faktor_1.5_N razlika_2750')
for name,dx,extra in [('suvo',[0]*6,-1),('rad',[0]*6,0),('levo',[-80,-180,-280,-80,-180,-280],0),('plus5',[0]*6,5)]:
 Q=[]
 for k,m1,x1,y1,z1 in (q0 if extra<0 else q):
  if k[2].isdigit():x1+=dx[int(k[3])-1]
  Q.append([k,m1,x1,y1,z1])
 if extra>0:Q.append(['dodatno',extra,950,0,217.5])
 M,*c=cg(Q);F=g*M+120
 for d in (-10,0,250,500,510):w(name,d,M,*c[:2],c[2]+500-d,F,1.5*F,2750-1.5*F)
 if name=='rad':nom=Q
print('rad',m,x,y,z, 'limit', (2750/1.5-120)/g)
w=tab('Motor','faza s a_Z v_smer sila_N T_vreteno_Nm T_motor_Nm I_procena_A')
J=.000404+.0002
def motor(phase,t,a,sign):
 F=m*(9.81+a)+sign*120
 T=F*.01/(2*pi)*((1/.90) if sign>=0 else .9)
 Tm=T*(1/.96 if sign>=0 else .96)+J*2*pi*a/.01
 w(phase,t,a,sign,F,T,Tm,Tm/1.67)
 return t*Tm**2
rms=0
for sign in [-1,1]:
 for i,(t,a) in enumerate([(.1,3),(470/300,0),(.1,-3)]):
  rms+=motor(('gore' if sign==1 else 'dole')+str(i),t,sign*a,sign)
print('RMS 2x500',sqrt(rms/(2*(.2+470/300))),'E',m*9.81*.5,'kin',m*.3**2/2+J*(60*pi)**2/2)
head=cg([r for r in q if r[0].startswith('DC01')])
st=cg([r for r in q if r[0].startswith(('DC01','NC01'))])
print('head,station',*head,*st,'N05',head[0]*6.81)
w=tab('Nosaci','slucaj X_L X_D R_L_N R_D_N G01_mm x_max torzija_deg x_torz vrh_mm moment_Nm caura_N krak_mm ugao_rad WH_mm')
E=L.E
_,I,_,Jt,_=L.frame(100,2)
def beam(dx,left,right,name):
 xx=np.arange(1901)
 Q=[]
 for k,mm,x,y,z in nom:
  if k.startswith('PG'):continue
  if k[2].isdigit():x+=dx[int(k[3])-1]
  N=mm*g
  if 'tecnost' in k:Q.append((20,x,150))
  l=1880 if 'G01' in k else 1840 if 'G03' in k else 880 if 'Sina' in k else 0
  if l:Q.extend((N/100,x+l*(i-49.5)/100,y) for i in range(100))
  else:Q.append((N,x,y))
 def solution(loads,exp,stiff):
  b=sum(f*(x-left) for f,x in loads)/(right-left);a=sum(f for f,x in loads)-b
  assert abs(sum(f*x for f,x in loads)-a*left-b*right)<1e-4
  u=sum(f*np.maximum(xx-x,0.)**exp for f,x in [(a,left),(b,right)]+[(-f,x) for f,x in loads])
  u=(u-u[left]-(u[right]-u[left])*(xx-left)/(right-left))/stiff
  i=abs(u).argmax();return a,b,abs(u[i]),int(i)
 a,b,v,i=solution([(n,x) for n,x,y in Q],3,6*E*I)
 l,r,th,j=solution([(n*(y-115),x) for n,x,y in Q],1,L.G*Jt)
 R=max(a,b);T=max(abs(l),abs(r))+R*115+sum(mm*g*y for k,mm,x,y,z in nom if k.startswith('PG_Z03') and x<950)
 M=max(abs(l),abs(r))+R*37.5
 Iarm=98*15**3/12
 wh=pi*(50**4-29.7**4)/64
 w(name,left,right,a,b,v,i,degrees(th),j,th*517,T/1000,T/250,M*390**2/(2*E*Iarm),M*390/(E*Iarm),T*727**2/(2*E*wh))
for a,b in [(0,1900),(350,1550)]:
 for case,dx in [('300',[0]*6),('200',[250,150,50,-50,-150,-250]),('levo',[-80,-180,-280,-80,-180,-280])]:beam(dx,a,b,case)
w=tab('Stabilnost','deo L_mm K I_mm4 Fkrit_N F_REF_N odnos')
for d,di,ls,load in [(6,0,[602,611,620,305.5],.6*pi*256),(50,29.7,[1509.5,1587.5],(m*g+120)*.65)]:
 for l in ls:
  for k in (.7,1.,2.):
   i=pi*(d**4-di**4)/64;f=pi*pi*E*i/(k*l)**2
   w(d,l,k,i,f,load,f/load)
w=tab('Udar','odziv_ms v_mm_s detekcija put_mm do50_mm do10_mm vmax_uz_5_mm')
for ms in (50,100,110,150):
 t=ms/1000
 for v in (100,200,250,300):
  s=2+v*t+v*v/6000;w(ms,v,2,s,50-s,10-s,sqrt((3000*t)**2+6000*43)-3000*t)
w=tab('Senzori','mesto z h dodatak_N08 greska_Z snop_zaklonjen potpuno zahtev_ispunjen')
for i in range(1,7):
 for z in (0,2,50,95,620):
  for h in (0,10,12):
   for add in (0,.5):
    for dz in (-.25,0,.25):
     lo=59.5+z;hi=115.5+add+z;c=117+dz
     blocked=lo<=c+.5 and hi>=c-.5;full=lo<=c-.5 and hi>=c+.5
     w(i,z,h,add,dz,blocked,full,full if z in (2,50) else not blocked)
w=tab('Ciklus','L vreme_s glava Q_L_min zapremina_L nivo_mm d uron_mm ventil')
for size in (5,10,20):
 area=size*1e6/350
 for t in range(6*size+3):
  tip=max(20,min(350,350*t/(size*6)-25))
  for j,f in enumerate((10,10.1,9.9,10,10,10)):
   V=min(size,t*f/60);u=max(0,(V*1e6-area*tip)/(area-pi*16**2))
   w(size,t,j+1,f,V,(V*1e6+u*pi*16**2)/area,520-tip,u,int(V<size))
print('jaram',((m*g+120)/2)*600**3/(3*E*((76*80**3-68*72**3)/12)))
print('CPC peak',st[0]*g+20, (st[0]*g*(st[2]-161.3)+20*(11.3+206.244))/1000)

w=tab('Blokade','DC dogadjaj prisutna dosed snop_OK protok_OK nadzor_OK potvrda blokada')
for i in range(1,7):
 for fault in range(5):
  faulted=False
  for phase in range(4):
   ok=[True]*5
   if phase==1:ok[fault]=False
   reset=phase==3
   if not all(ok):faulted=True
   elif reset:faulted=False
   assert faulted==(phase in (1,2))
   w(i,['start',['odsutna','odignuta','snop','bez_protoka','zahvat_pri_usponu'][fault],'oporavak','reset'][phase],*ok,reset,faulted)
w=tab('Formati','litara H_rad d h dno_REF greska_Z zazor_dna nagib_deg ostalo_radijalno')
for f in (5,10,20):
 for H in (450,460,450):
  for d in (500,510):
   for h in (0,10,12):
    for bottom,error in ((0,0),(8,3),(15,5)):
     for angle in (0,.25,1):
      w(f,H,d,h,bottom,error,982-H-d-h-bottom-error,angle,8-450*tan(radians(angle))-2-1-.6-.42-.05)
w=tab('Varijante_glave','glava N06 kg_suvo kg_puno Z_od_N05 F_potisak F_povratak s_zatv s_otvA s_otvB')
for headtype,delta in [('A',0),('B',pi/4*(42**2-32**2)*50*8e-6-0.2119361)]:
 for shoe,dm in [('odvojena',.012),('integralna',.219651*(8000/7850-1))]:
  mass=head[0]+delta+dm
  w(headtype,shoe,mass-.5,mass,305,pi*256*.6,pi*(256-36)*.6,1,11,13)
