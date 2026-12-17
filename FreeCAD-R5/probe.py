from design import *
d=A.openDocument(str(D/'P74_Turret.FCStd'))
p={o.PartID:o.Shape for o in d.Objects if hasattr(o,'PartID')}
for a,b in [('PTie0','Saddle'),('PTie5','Saddle'),('Pitch_NEMA17_Body','Saddle'),('Pitch_Holder_PLA','Saddle'),('Pivot_spindle','M3x40_root0'),('Pitch_Flange','Root'),('Yaw_Flange','Frame'),('Yaw_Flange','Yaw_keeper'),('Pitch_Flange','Drive_ear'),('Turntable','Lid'),('Turntable','CapScrew1'),('Yaw_Flange','Yaw_Front_cap'),('Drive_ear','Root'),('Pivot_ear','Root'),('Yaw_M4x25_8_lock','Turntable')]:
 print(a,b,p[a].common(p[b]).Volume,p[a].distToShape(p[b])[0])
