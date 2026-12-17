from design import *
import Mesh
for path in sorted((D/'STL').glob('*.stl')):
 m=Mesh.Mesh(str(path))
 b=m.BoundBox
 assert m.isSolid() and abs(b.ZMin)<.001 and max(b.XLength,b.YLength)<=204.01,path
 print(path.name,m.CountFacets,b)
print('STL count',len(list((D/'STL').glob('*.stl'))))
from reopen import read
p=read('P74_Master')
bench=Part.read(str(D/'Bench_ring.step'))
assert bench.isValid()
bench.translate(V(0,0,3.4))
for n,s in p.items():
 if s.BoundBox.intersect(bench.BoundBox):assert s.common(bench).Volume<1e-5,n
t=read('P74_Turret')
for i in range(6):
 for k in ['YTie','YNut','YSeat']:
  s=t[k+str(i)]
  assert s.common(bench).Volume<1e-5
print('Bench ring clears master and tie set')
