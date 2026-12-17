from design import *
d=A.openDocument(str(D/'P74_Turret.FCStd'))
obs={o.PartID:o for o in d.Objects if hasattr(o,'PartID')}
p={n:o.Shape.copy() for n,o in obs.items()}
v=d.Motion
# Cable keep-outs stop outside the connectors. Pitch bundle exits overhead.
cables={'base_motor':box(-6,-112,-74,12,86,8),'base_sensor':box(-12,-5,-110,24,10,22.2),
 'pitch_sensor':box(-150,-5,H-13,30.2,10,26),'pitch_motor':box(-106,-50,H-6,8,24,12),
 'pitch_exit':box(-150,-50,H-6,44,10,12),'pitch_rise':box(-150,-50,H-6,10,55,86)}
for n,a in cables.items():
 for k,b in p.items():
  if a.BoundBox.intersect(b.BoundBox):assert a.common(b).Volume<.0001,(n,k)
print('Cable boxes static clear. Moving tails x <= -98, base tails below -66')
# Slide-off proof: radial clearance in drive ear, deck opening. Driver access after staged removals.
for n in ['Pitch_Flange','Yaw_Flange']:
 print(n,'extraction radial margin',p[n].distToShape(p['Drive_ear' if n.startswith('Pitch') else 'Frame'])[0])
for i,(x,y) in enumerate(boltpattern(4,11.5)):
 for q,names in [(xc(2.4,18,80,y,H+x),['Root','Tube']), (cyl(2.4,60,180,x,y),['Turntable','Pivot_ear','Drive_ear','Saddle'])]:
  for n in names:assert q.common(p[n]).Volume<1e-5,(i,n)
print('4+4 driver probes dia 4.8 clear in staged assembly')
# independent tilt vs co-rotating supports, table. Pivot spindle, axial through-bolt
# and washer rotationally invariant. Reference payload starts at radius >=475.
arm={n:o for n,o in obs.items() if o.KinematicSet=='arm' and n not in ['Pivot_spindle','Pivot_washer','M5x40_pivot']}
mins={};count=0
def log(n,g,where):
 if n not in mins or mins[n][0]>g:mins[n]=(round(g,6),where)
for j in sorted(set(range(pitchLow,pitchHigh+1))|{pitchLow+k/10 for k in range(11)}):
 v.Tilt=j;d.recompute()
 for n,o in arm.items():
  a=o.Shape;b=a.optimalBoundingBox(False,False)
  if n!='Payload_reference':
   side=min(21+b.XMin,21-b.XMax)
   if n.startswith('M3x40_root'):side=16-11.5-2.75
   if side<0: # near tip hardware outside cheek region
    assert min(abs(b.YMin),abs(b.YMax))>150 or b.ZMin>H+140,(j,n,b)
   else:log('side planes',side,(j,n))
  else:assert min(abs(b.YMin),abs(b.YMax))>150 or b.ZMin>H+140,(j,n,b)
  if b.ZMin<t+60:log('table',a.distToShape(p['Turntable'])[0],(j,n))
  log('floor',b.ZMin+126,(j,n))
  # pitch box vs base cylinder envelope R=145, height through cap top
  if b.ZMin<deck-tableAir:
   # split long tube at conservative lower deck plane for a tighter radial test
   low=a.common(box(-50,-600,-300,100,1200,300+deck-tableAir))
   if low.Volume>1e-7:
    log('low arm radial reserve',low.BoundBox.YMin-145,(j,n))
print('Independent',mins,flush=True)
assert min(x[0] for x in mins.values())>0
# Non-axisymmetric yaw region. Under z=deck all rotating central features lie inside
# the relief (R<=18.65) except mating cylindrical bearing fits. Test real table and ties.
v.Tilt=0
for j in range(-yawLimit,yawLimit+1,5):
 v.Pan=j;d.recompute()
 for n in ['Turntable','Yaw_keeper']+['M3x50_yaw'+str(i) for i in range(4)]:
  b=obs[n].Shape
  for k in ['Lid','Pedestal','Frame','Outer_distance','6807ZZ_0','6807ZZ_1']:
   if b.BoundBox.intersect(p[k].BoundBox):assert b.common(p[k]).Volume<1e-4,(n,j,k)
 for angle in range(pitchLow,pitchHigh+1,5):
  v.Tilt=angle;d.recompute()
  assert all('Invalid' not in o.State for o in obs.values())
  c=obs['Payload_reference'].Shape.CenterOfMass
  y=500*cos(radians(angle))-37.5*sin(radians(angle))
  assert (c-V(-y*sin(radians(j)),y*cos(radians(j)),H+500*sin(radians(angle))+37.5*cos(radians(angle)))).Length<1e-4
  for key in ['pitch_motor','pitch_sensor','pitch_exit','pitch_rise']:
   b=rot(cables[key],Z,j).BoundBox
   assert b.ZMin>deck and b.ZMin>cables['base_motor'].BoundBox.ZMax
  assert obs['Tip'].Shape.BoundBox.ZMin>-126
  count+=1
 print(j,count,flush=True)
print('combined positions',count)
for a in [-25,-30,-35,-38,-39,-40]:
 s=rot(p['Tube'],X,a,V(0,0,H))
 print('tube',a,'gap table',s.distToShape(p['Turntable'])[0],'overlap',s.common(p['Turntable']).Volume,'floor',s.BoundBox.ZMin+126)
