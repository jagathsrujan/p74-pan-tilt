from design import *
def read(n):
 d=A.openDocument(str(D/(n+'.FCStd')))
 a={o.PartID:o.Shape.copy() for o in d.Objects if hasattr(o,'PartID')}
 for n,s in a.items():
  assert len(s.Solids)==1 and s.isValid(),n
 assert len(set((round(s.Volume,5),*[round(k,5) for k in s.Solids[0].CenterOfMass]) for s in a.values()))==len(a)
 A.closeDocument(d.Name);return a
def gear(a):
 q={}
 for n in ['Sun18','Ring54','Planet_1','Planet_2','Planet_3']:
  w=max(a[n].slice(Z,-17.1),key=lambda w:len(w.Edges))
  q[n]=[[v.Point.x,v.Point.y] for v in w.OrderedVertexes]
 (D/'reports/sections.json').write_text(json.dumps(q))
 print('Profile vertices',list(map(len,q.values())))
if __name__=='__main__':
 m=read('P74_Master');a=read('P74_Turret')
 print('valid single solids',len(m),len(a))
 for n,s in m.items():
  for axis,shape in [('Pitch_',pitch(s)),('Yaw_',s)]:
   b=a[axis+n]
   assert abs(b.Volume-shape.Volume)<1e-4 and (b.CenterOfMass-shape.CenterOfMass).Length<1e-5 and len(b.Faces)==len(shape.Faces)
   assert max((p.Point-q.Point).Length for p,q in zip(b.Vertexes,shape.Vertexes))<1e-5,(axis,n)
 print('Identical transformed vertices on both stations')
 gear(m)
 for n,num in [('P74_Master',len(m)),('P74_Turret',len(a))]:
  step=Part.read(str(D/(n+'.step')))
  print(n,'STEP',len(step.Solids),step.isValid(),flush=True)
  assert step.isValid() and len(step.Solids)==num
 from static import verify
 verify(a)
