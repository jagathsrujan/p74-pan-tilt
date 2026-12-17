from reopen import *
a=read('P74_Turret')
rows={row['ID']:row for row in csv.DictReader(open(D/'reports/parts.csv'))}
rho=dict(Al=2.70,PLA=1.24,Steel=7.85,Brass=8.5,Motor=5.5,Electronic=1.9,Shim=1.4,Pad=1.1,Payload=0)
alpha=1;eta=.75;g=9.81
def mass(n,s,load,fill):
 r=rows[n];m=r['Material']
 if m=='Payload':return load
 if m=='Motor':return .35
 if 'Magnet' in n:return .00055
 # simplified bearing envelopes, 70% of steel volume
 f=.7 if any(k in n for k in ['6802','6803','686ZZ','6807ZZ']) else (fill if m=='PLA' else 1)
 return rho[m]*s.Volume*1e-6*f
def case(load,fill):
 ax=ay=az=ip=iy=0;allmass=ma=wx=wy=0
 for n,s in a.items():
  r=rows[n];m=mass(n,s,load,fill)
  if r['Motion'] not in ['arm','table'] and not n.startswith(('Yaw_Flange','Yaw_Carrier','Yaw_Dowel','Yaw_Planet','Yaw_686','Yaw_M4','Yaw_M3_bush','Yaw_Bridge')):continue
  x,y,z=s.CenterOfMass
  allmass+=m;wx+=x*m*g*.001;wy+=y*m*g*.001
  iy+=m*(x*x+y*y+s.MatrixOfInertia.A33/s.Volume)*1e-6
  if r['Motion']=='arm':
   ma+=m;ax+=x*m;ay+=y*m*g*.001;az+=(z-H)*m*g*.001
   ip+=m*(y*y+(z-H)**2+s.MatrixOfInertia.A11/s.Volume)*1e-6
   if load==.5 and fill==1:print(n,round(m*1000,2),'g',round(m*g*y/1000,5),'Nm')
 moment=hypot(wx,wy);torque=hypot(ay,az);demand=torque+ip*alpha
 print('load fill',load,fill,'arm kg, COMx mm, horizontal Nm, peak Nm, peak deg, Ip, Iy',*[round(k,5) for k in [ma,ax/ma,ay,torque,-degrees(atan2(az,ay)),ip,iy]])
 print('rotating kg (inc carrier), moments x/y, resultant, N couple, axial N, idler/drive N',*[round(k,4) for k in [allmass,wy,-wx,moment,moment/.026,allmass*g,g*(ax+34.6*ma)/58.1,g*(23.5*ma-ax)/58.1]])
 print('demand, input @75%, with 1.5 margin, yaw inertia input',*[round(k,4) for k in [demand,demand/3,demand/2,iy/3]])
 return demand
for load in [0,.05,.1,.25,.5]:
 for fill in [.55,1]:T=case(load,fill)
print('Solid PLA kg',sum(s.Volume*1.24e-6 for n,s in a.items() if rows[n]['Material']=='PLA'))
i=(20**4-17**4)/12
print('tube I, root stress, point tip deflection, uniform deflection',i,T*10000/i,.55*g*500**3/(3*69000*i),.1494*g*500**3/(8*69000*i))
F=T*1000/(3*19.8)
for share in [1,3]:
 Pn=F*share;M=Pn*4.6
 print('load factor, pin N, stress, defl, socket projected stress, tooth Lewis MPa',share,Pn,32*M/(pi*6**3),Pn*4.6**3/(3*200000*pi*6**4/64),Pn/(6*4.9),Pn/2/(7*1.1*.32))
p=radians(20);base=pi*1.1*cos(p)
print('theoretical contact ratios',2*(sqrt(11**2-(9.9*cos(p))**2)-9.9*sin(p))/base,(sqrt(11**2-(9.9*cos(p))**2)-sqrt(28.6**2-(29.7*cos(p))**2)+19.8*sin(p))/base)
for r,f,delta in [(7.46,6,.02),(7.47,5.85,.06),(2.5,1.8,.07)]:
 print('centered flat lash per side',r,degrees(acos(f/r)-acos((f+delta)/r)))
print('DD edge N/flat, approx compression MPa half face at 2/3 lever',T*1000/(2*3.10),T*1000/(2*3.10*4.646*7.7))
print('shaft torsion round max proxy MPa, gear centered reversal deg, flange shear per screw',16*T*1000*14.94/(pi*(14.94**4-4.4**4)),degrees(.52/39.6),T*1000/46)
