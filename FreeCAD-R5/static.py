from design import *
def verify(parts):
 cnt=0;hits=[];contacts=[]
 for (n,s),(k,b) in itertools.combinations(parts.items(),2):
  if s.BoundBox.intersect(b.BoundBox):
   cnt+=1
   c=s.common(b);v=c.Volume
   if abs(v)>1e-4:print('clash',n,k,v,flush=True);hits.append([n,k,v])
   elif len(s.Faces)*len(b.Faces)<10000 and s.distToShape(b)[0]<1e-5:contacts.append([n,k])
 print('solids,broad,pairs,contacts,clashes',len(parts),cnt,len(parts)*(len(parts)-1)//2,len(contacts),len(hits))
 (D/'reports/static.json').write_text(json.dumps(dict(screened=cnt,contacts=contacts,clashes=hits),indent=1))
 assert not hits
if __name__=='__main__':
 make();verify({n:s for n,s in parts.items() if info[n][0]!="Master"})
