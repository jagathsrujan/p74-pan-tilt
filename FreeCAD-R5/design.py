"""FreeCAD R5, all distances mm. Only copies of the two archived documents are read."""
import FreeCAD as A, Part, MeshPart, json, itertools, csv
from pathlib import Path
from math import *
V=A.Vector
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
D=Path(__file__).resolve().parent
P=json.loads((D/'params.json').read_text())
globals().update(P)
u=pairSpacer-19
deck=48+u+outerFloat+3+tableAir
t=deck+plateThickness
H=t+83.5
offset=V(-32,0,H)
lift=V(0,0,t-22.5)
def moved(s,v):
 a=s.copy();a.translate(v);return a
def rot(s,ax,d,pt=V()):
 a=s.copy();a.rotate(pt,ax,d);return a
def pitch(s):return moved(rot(s,Y,90),offset)
def cyl(r,a,b,x=0,y=0):return Part.makeCylinder(r,b-a,V(x,y,a))
def xc(r,a,b,y=0,h=None):return Part.makeCylinder(r,b-a,V(a,y,H if h is None else h),X)
def box(x,y,z,l,w,h):return Part.makeBox(l,w,h,V(x,y,z))
def ring(r,i,a,b,x=0,y=0):return cyl(r,a,b,x,y).cut(cyl(i,a-1,b+1,x,y))
def xr(r,i,a,b,y=0):return xc(r,a,b,y).cut(xc(i,a-1,b+1,y))
def rounded(w,z,h):
 s=box(-w/2,-w/2,z,w,w,h)
 return s.makeFillet(12,[e for e in s.Edges if e.BoundBox.ZLength>h-.01])
def boltpattern(n,r,start=0):
 return [(r*cos(radians(start+360*i/n)),r*sin(radians(start+360*i/n))) for i in range(n)]
def hexagon(af,a,b,x=0,y=0):
 pts=[V(x+i,y+j,a) for i,j in boltpattern(6,af/sqrt(3))]
 return Part.Face(Part.makePolygon(pts+pts[:1])).extrude(Z*(b-a))
def cs(r,a,x,y):return Part.makeCone(r*2,r,r,V(x,y,a))
def double(r,f,a,b):
 return cyl(r,a,b).common(box(-f,-10,a-1,2*f,20,b-a+2))
def source(path):
 d=A.openDocument(str(path))
 data={o.Name:o.Shape.copy() for o in d.Objects if o.TypeId in ('Part::Feature','PartDesign::Body')}
 labels={o.Label:o.Name for o in d.Objects}
 A.closeDocument(d.Name)
 return data,labels
parts={}; info={}; stls={}
def put(group,n,s,m='Steel',stl='',motion='fixed'):
 assert n not in parts,n
 assert s.isValid() and len(s.Solids)==1 and s.Volume>0,(n,len(s.Solids),s.Volume)
 parts[n]=s.Solids[0];info[n]=[group,m,motion]
 if stl:
  assert m=='PLA'
  stls[n]=stl
def make():
 B,L=source(D.parent/'Yaw-R4/FreeCAD/P74-R4-Design.FCStd')
 assert len(B)==143
 ref,lab=source(D.parent/'Actuator.FCStd')
 def C(i):return B['Component%03d'%i]
 def body(i):return B['Body%03d'%i if i else 'Body']
 def add(*a):put('Master',*a)
 for i,name in [(29,'Ring54'),(30,'Motor_adapter'),(31,'Front_cap'),(32,'Sun18')]:
  s=C(i)
  if i==31:s=s.cut(cyl(10.9,-8,4))
  add(name,s,'PLA','flip' if i>=31 else 'flat')
 for k,(x,y) in enumerate(boltpattern(3,19.8)):
  add('Planet_'+str(k+1),C(33+3*k),'PLA','flat' if not k else '')
  add('686ZZ_'+str(k+1),C(34+3*k))
  add('Dowel_'+str(k+1),cyl(3,-21.1,-8.1,x,y))
 for i in (42,43):add('6802_'+str(i-41),C(i))
 for n in ['NEMA17_Body','Holder_PLA']:
  s=moved(ref[lab[n]],V(0,0,-21.6))
  add(n,s,'PLA' if n=='Holder_PLA' else 'Motor','flip' if n=='Holder_PLA' else '')
 print("holder check",parts["NEMA17_Body"].Volume,parts["Holder_PLA"].Volume,C(44).Volume)
 assert abs(parts['NEMA17_Body'].Volume+parts['Holder_PLA'].Volume-C(44).Volume)<.2
 for i,n in enumerate(['Shaft','Rear_shaft','Plug','AS5600','Chip','Header_A','Header_B','Magnet']):
  add(n,C(i+45),'Steel' if i<2 else 'Electronic')
 for i,(x,y) in enumerate(itertools.product([-15.5,15.5],repeat=2)):
  add('M3x8_motor_'+str(i),cyl(1.5,-41.6,-33.6,x,y).fuse(cyl(2.75,-33.6,-30.6,x,y)))
 # integral carrier, positive axial capture, printed bearing lands, recessed steel nut
 r=outputJournal/2; f=flatRadius
 a=cyl(27,-13,-8).fuse(cyl(8.65,-8,-7.6-outputFloatEach))
 a=a.fuse(cyl(r,-8,4)).fuse(double(r,f,4,11.70))
 for x,y in boltpattern(3,19.8):a=a.cut(cyl(pinSeat/2,-14,-7,x,y))
 a=a.cut(cyl(2.2,-14,13)).cut(hexagon(7.25,-14,-9.6)).removeSplitter()
 add('Carrier',a,'PLA','flat')
 add('M4_nut',hexagon(7,-12.8,-9.6).cut(cyl(2,-14,-9)))
 add('M4x25_8_lock',cyl(2,-12.8,13).fuse(cyl(3.5,13,17)))
 add('Bridge_washer',ring(8.75,2.15,12,13))
 a=cyl(15,4,12).fuse(cyl(8.65,2.4+outputFloatEach,4))
 a=a.cut(cyl(r+socketDiametral/2,2,4)).cut(double(r+socketDiametral/2,f+flatGap,3.99,13))
 for i,(x,y) in enumerate(boltpattern(4,11.5)):
  a=a.cut(cyl(outputInsertOD/2,5.7,13,x,y))
  add('M3_bush_'+str(i),ring(outputInsertOD/2,1.5,6.5,12,x,y),'Brass')
 add('Flange',a.removeSplitter(),'PLA','flip')
 for n,s in list(parts.items()):
  for g,fn in [('Yaw',lambda s:s.copy()),('Pitch',pitch)]:
   put(g,g+'_'+n,fn(s),info[n][1],'','base' if g=='Yaw' else 'table')
 def base(n,s,m='Steel',st=''):put('Frame',n,s,m,st,'base')
 def upper(n,s,m='Steel',st=''):put('Upper',n,s,m,st,'table')
 def arm(n,s,m='Steel',st=''):put('Arm',n,s,m,st,'arm')
 def bearing(n,s,m='Steel',st=''):put('Turn',n,s,m,st,'base')
 def fastener(fn,n,x,y,z,end,length):
  assert end<z+length<=end+8.01,(n,z,end,length)
  fn(n,cs(2,z,x,y).fuse(cyl(2,z+2,z+length,x,y)).removeSplitter())
  fn('Insert_'+n,ring(mountPilot/2,2,end,end+8,x,y),'Brass')
 # replace grooved deck with continuous material, keep ribs, legs and bosses
 frame=body(0).fuse(ring(66,23.5,5,12)).fuse(ring(24,20.6,5,12)).removeSplitter()
 # countersunk housing ties and accessible rear nuts
 for i,(x,y) in enumerate(boltpattern(6,34.15,30)):
  frame=frame.cut(cyl(1.75,3,13,x,y)).cut(Part.makeCone(1.75,3.5,1.75,V(x,y,10.25)))
  for fn,op,top in [(base,lambda s:s,12),(upper,pitch,11)]:
   screw=cyl(1.5,top-55.5,top-2,x,y).fuse(Part.makeCone(1.5,3,1.5,V(x,y,top-2)))
   fn(('Y' if fn==base else 'P')+'Tie'+str(i),op(screw))
   fn(('Y' if fn==base else 'P')+'Nut'+str(i),op(hexagon(5.5,-40.5,-38.1,x,y).cut(cyl(1.5,-41,-37,x,y))))
   fn(('Y' if fn==base else 'P')+'Seat'+str(i),op(ring(3.5,1.6,-38.1,-37.6,x,y)))
 for i in (11,12,13):base(['Prop_L','Prop_R','Foot'][i-11],body(i),'PLA','side' if i!=13 else 'flat')
 for i in (54,55):base('Pad'+str(i),C(i),'Pad')
 for i,(x,y) in enumerate([(a+j,b) for a,b,j in itertools.product([-69,69],[-69,69],[-5,5])]+list(itertools.product([-31,31],[-5,5]))):
  fastener(base,'FootBolt'+str(i),x,y,-125.5,-118,14)
 # separate yaw bearing cartridge
 top=48+u+outerFloat
 a=ring(49,22.25,12,22).fuse(ring(34,22.25,22,top)).cut(cyl(bearing6807Bore/2,15,top+1))
 for i,(x,y) in enumerate(boltpattern(4,43,45)):
  frame=frame.cut(cyl(2.25,4,13,x,y)).cut(cs(2.25,5,x,y))
  a=a.cut(cyl(mountPilot/2,11,20.5,x,y)).cut(cyl(2.2,11,21.5,x,y))
  fastener(base,'CartridgeBolt'+str(i),x,y,5.5,12,14)
 base('Frame',frame.removeSplitter(),'PLA','flip')
 cap=ring(34,22.25,top,top+3)
 for i,(x,y) in enumerate(boltpattern(4,29,45)):
  a=a.cut(cyl(outputInsertOD/2,top-6.4,top+1,x,y))
  cap=cap.cut(cyl(1.75,top-1,top+4,x,y)).cut(Part.makeCone(1.75,3.5,1.75,V(x,y,top+1.25)))
  bearing('CapBush'+str(i),ring(outputInsertOD/2,1.5,top-5.5,top,x,y),'Brass')
  bearing('CapScrew'+str(i),cyl(1.5,top-5.5,top+1,x,y).fuse(Part.makeCone(1.5,3,1.5,V(x,y,top+1))))
 bearing('Pedestal',a.removeSplitter(),'PLA','flat')
 bearing('Lid',cap,'PLA','flat')
 for i,h in enumerate([15,41+u]):bearing('6807ZZ_'+str(i),ring(23.5,17.5,h,h+7))
 bearing('Outer_distance',ring(23.35,22.25,22,41+u),'Al')
 upper('Inner_distance',ring(18.65,17.6,22,41+u),'Al')
 keeper=ring(18.65,9.1,12,15)
 table=rounded(plateWidth,deck,plateThickness).fuse(cyl(18.65,48+u,deck)).fuse(cyl(turnJournal/2,15,48+u))
 table=table.cut(cyl(9.1,14,18))
 for i,(x,y) in enumerate(boltpattern(4,11.5)):
  keeper=keeper.cut(cyl(1.7,11,16,x,y))
  table=table.cut(cyl(1.7,14,t+1,x,y)).cut(cyl(3.1,57,t+1,x,y))
  upper('M3x50_yaw'+str(i),cyl(1.5,7,57,x,y).fuse(cyl(2.75,57,60,x,y)))
 upper('Yaw_keeper',keeper,'Al')
 for i,dx in [(14,-6),(15,-6),(16,6)]:
  bracket=moved(body(i),lift+X*dx)
  if i==14:
   for y in [-17.075,17.075]: bracket=bracket.cut(xc(4.75,-93,-72,y,H-34.15*cos(pi/6)))
  upper(['Saddle','Drive_ear','Pivot_ear'][i-14],bracket,'PLA','posX' if i==15 else 'negX')
 upper('Saddle_pad',moved(C(53),lift-X*6),'Pad')
 upper('6803_idler',moved(C(4),lift+X*6))
 for i,(x,y) in enumerate([(-82,-19),(-82,19)]+list(itertools.product([-30,30],[-21,0,21]))):
  table=table.cut(cyl(2.25,deck-1,t+1,x,y)).cut(cs(2.25,deck,x,y))
  fastener(upper,'TopBolt'+str(i),x,y,deck+.5,t,16)
 upper('Turntable',table.removeSplitter(),'PLA','flip')
 # pitch flange and removable turned idler
 root=xc(22,-20,20).fuse(box(-14,12,H-14,28,64,28)).cut(box(-10.2,24.5,H-10.2,20.4,53,20.4))
 root=root.cut(xc(9.1,-21,-14)).cut(moved(rot(hexagon(8.30,-15,-8),Y,90),Z*H)).cut(xc(2.75,-10,1)).cut(xc(pivotPilot/2,0,21))
 for i,(y,z) in enumerate(boltpattern(4,11.5)):
  root=root.cut(xc(1.7,-21,21,y,H+z)).cut(xc(3,15,21,y,H+z))
  arm('M3x40_root'+str(i),xc(1.5,-25,15,y,H+z).fuse(xc(2.75,15,18,y,H+z)))
 arm('Pivot_spindle',xc(6,0,20).fuse(xc(9.65,20,21)).fuse(xc(pivotLand/2,21,25.94)).cut(xc(2.7,-1,27)))
 arm('M5_captive',moved(rot(hexagon(8,-12,-8).cut(cyl(2.5,-13,-7)),Y,90),Z*H))
 arm('Pivot_washer',xr(9.65,2.65,26,28))
 arm('M5x40_pivot',xc(2.5,-12,28).fuse(xc(4.25,28,33)))
 arm('Tube',moved(body(3),lift),'Al')
 arm('Tip',moved(body(4),lift),'PLA','end')
 arm('Payload_reference',moved(B['Component'],lift),'Payload')
 for i,y in enumerate([36,64,486,514]):
  root=root.cut(xc(2.15,-16,16,y))
  arm('M4x35_tube'+str(i),xc(2,-14.8,20.2,y).fuse(xc(3.5,-18.8,-14.8,y)))
  arm('Sleeve'+str(i),xr(3.5,2.15,-8.5,8.5,y),'Al')
  for j,(a,b) in enumerate([(-14.8,-14),(14,14.8)]):arm('Washer%d%d'%(i,j),xr(4.5,2.15,a,b,y))
  arm('Locknut'+str(i),xr(4.05,2,14.8,19.8,y))
  for j,x in enumerate([-10-tubeShim,10]):
   arm('Shim%d%d'%(i,j),box(x,y-6,H-8,tubeShim,12,16).cut(xc(2.2,-13,13,y)),'Shim')
 arm('Root',root.removeSplitter(),'PLA','negX')
 return B
if __name__=='__main__':
 make();print('Built',len(parts))
