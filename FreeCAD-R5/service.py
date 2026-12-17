from reopen import *
p=read('P74_Turret')
def clear(a,names):
 for k in names:
  b=p[k]
  if a.BoundBox.intersect(b.BoundBox):assert a.common(b).Volume<1e-5,k
for x,y in boltpattern(4,11.5):
 # all upper hardware installed. Insert before lowering, then use short hex bit 
 clear(cyl(2.9,60.01,118,x,y),p)
for x,y in boltpattern(4,43,45):
 clear(cyl(3,-117,5,x,y),[k for k in p if not k.startswith(('Foot','Prop','CartridgeBolt'))])
print('Table straight top corridor d5.8 to Z118, cartridge bottom d6 to Z-117')
for j in [0,1,2,4,8,12,16,20,24,28,32,36,40,45]:
 for axis,vec,obstacles in [('Pitch_',-X,['Drive_ear']),('Yaw_',-Z,['Frame'])]:
  # props, saddle, tie bolts, table, arm and foot removed
  for n,s in p.items():
   if n.startswith(axis):
    clear(moved(s,vec*j),obstacles)
print('Withdrawal of modules through ear/deck to 45 mm, sampled both axes')
for a in [-39,-38,-37.8,-37.7,-37.6,-37.5,-37,-30,-29.8,-29.7,-29.6,-25]:
 tip=rot(p['Tip'],X,a,V(0,0,H));tube=rot(p['Tube'],X,a,V(0,0,H))
 print(a,'tip-floor',round(tip.optimalBoundingBox(False,False).ZMin+126,3),'tube-table',round(tube.distToShape(p['Turntable'])[0],4),'common',round(tube.common(p['Turntable']).Volume,5))
