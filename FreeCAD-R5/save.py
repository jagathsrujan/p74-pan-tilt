from design import *
def export_mesh(name,s,ori):
 a=s.copy()
 if ori!='flat':
  ax,d={'flip':(X,180),'posX':(Y,90),'negX':(Y,-90),'side':(X,90),'end':(X,90)}[ori]
  a=rot(a,ax,d)
 b=a.BoundBox
 a=moved(a,V(-b.Center.x,-b.Center.y,-b.ZMin))
 m=MeshPart.meshFromShape(Shape=a,LinearDeflection=.02,AngularDeflection=.075,Relative=False)
 assert m.isSolid(),name
 m.write(str(D/'STL'/(name+'.stl')))
 return [name,ori,*[round(e,3) for e in (b.XLength,b.YLength,b.ZLength)],m.CountFacets,round(s.Volume*.00124,2)]
def coupon():
 return Part.makeCompound([ring(26,bearing6807Bore/2,0,4),ring(turnJournal/2,12.08,0,4),ring(9,6.57,0,4,39),moved(double(outputJournal/2,flatRadius,0,4),V(60,0,0)),moved(cyl(12,0,4).cut(double(outputJournal/2+socketDiametral/2,flatRadius+flatGap,-1,5)),V(84,0,0)),box(32,15,0,64,13,6).cut(cyl(pinSeat/2,-1,7,40,21)).cut(cyl(outputInsertOD/2,-1,7,53,21)).cut(cyl(mountPilot/2,-1,7,66,21)).cut(cyl(2.57,-1,7,80,21).cut(box(75,22.87,-2,10,6,10)))])
def save():
 for title,master in [('P74_Master',True),('P74_Turret',False)]:
  d=A.newDocument(title)
  g={}
  for n,s in parts.items():
   group,mat,motion=info[n]
   if (group=='Master')!=master:continue
   if group not in g:
    g[group]=d.addObject('App::DocumentObjectGroup','Set'+group);g[group].Label=group
   o=d.addObject('Part::Feature','Item_'+n);o.Shape=s;o.Label=n
   for prop,v in zip(['MaterialSpec','KinematicSet','PartID'],[mat,motion,n]):
    o.addProperty('App::PropertyString',prop,'P74');setattr(o,prop,v)
   g[group].addObject(o)
  d.recompute();print(title,len(d.Objects),flush=True)
  import Import
  Import.export([o for o in d.Objects if hasattr(o,'PartID')],str(D/(title+'.step')))
  d.saveAs(str(D/(title+'.FCStd')));A.closeDocument(d.Name)
def run():
 make()
 with open(D/'reports/parts.csv','w') as file:
  w=csv.writer(file);w.writerow(['ID','Group','Material','Motion','mm3','cx','cy','cz','xmin','ymin','zmin','xmax','ymax','zmax'])
  for n,s in parts.items():
   b=s.BoundBox;w.writerow([n,*info[n],*[round(i,6) for i in [s.Volume,*s.CenterOfMass,b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]]])
 with open(D/'reports/print.csv','w') as file:
  w=csv.writer(file);w.writerow(['ID','orientation','X','Y','Z','facets','solid_g'])
  w.writerow(export_mesh('00_Fit',coupon(),'flat'))
  for n,ori in stls.items():w.writerow(export_mesh(n,parts[n],ori))
 save()
if __name__=='__main__':run()
