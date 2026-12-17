import json,math
from shapely.geometry import Polygon
from shapely.affinity import rotate,translate
q=json.load(open('reports/sections.json'))
s,r,*p=[Polygon(v) for v in q.values()]
assert all(a.is_valid for a in [s,r,*p])
for off in (0,-.1,.1,-.2,.2):
 minima=[(100,),(100,)];hits=[0,0]
 for j in range(201):
  a=j/10
  sun=rotate(s,a,origin=(0,0));ring=rotate(r,-a/3,origin=(0,0))
  for k,b in enumerate(p):
   u=math.radians(k*120);x,y=math.cos(u),math.sin(u)
   gear=translate(rotate(b,-a,origin=(19.8*x,19.8*y)),off*x,off*y)
   for i,(gap,hit) in enumerate([(sun.distance(gear),sun.intersects(gear)),(gear.distance(ring.exterior),not ring.contains(gear))]):
    minima[i]=min(minima[i],(gap,j/10,k+1));hits[i]+=hit
 print('radial offset',off,'min mm,relative sun deg,planet',minima,'collisions',hits)
 if off==0:assert not any(hits)
