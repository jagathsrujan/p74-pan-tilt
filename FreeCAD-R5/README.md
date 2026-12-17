# P74 R5  |  Local FreeCAD prototype

**Start with the coupon, then one actuator on the bench ring.** The full arm can fall when power is cut. Use a catch and an anchored test rig. Do not hang 500 g from this revision. The design has been checked in CAD only.

### Open the model

* [P74_Turret.FCStd](P74_Turret.FCStd) contains 231 separated solids. Select **00 • Pan and tilt** and change Pan and Tilt in degrees. The proposed soft window is ±90° yaw and −25° to +100° pitch. These controls drive expressions without enforcing limits. Positive tilt raises the +Y arm. Return both to zero before exporting.
* [P74_Master.FCStd](P74_Master.FCStd) contains 38 solids. Change Pan for output rotation. Hide the front cap, flange, output bearings and carrier to inspect gearing. Both stations use copies of the same source. Their mounting bolts are in the frame and upper groups. Bench use requires the separate ring and one set of housing hardware.
* [P74_Interfaces.FCStd](P74_Interfaces.FCStd) has native FreeCAD boolean trees and a Fits variable set. Change a dimension here to study the carrier, flange, pivot, two spacers or bench ring. This file is a parts layout. Each part has its own position. Assembly snapshots have native motion expressions, with geometry regenerated via [params.json](params.json) and [design.py](design.py). There are no live external links. Transfer changes to the JSON and regenerate before using them in both modules. R4 reference solids remain imported shapes.
* STEP files are neutral zero-pose exports. [STL](STL) contains oriented meshes in mm. [PRINT.csv](PRINT.csv) gives quantities including bench-only items. [BOM.csv](BOM.csv) includes two purchase scenarios. Read [BUILD.md](BUILD.md) and [ENGINEERING.md](ENGINEERING.md) before printing beyond the coupon.

### What changed

| Priority | R4 observation | R5 action and trade |
|---|---|---|
| 1 | Pitch and yaw carrier lengths 58.95 and 26.4 mm | One 24.7 mm carrier plus removable flange, trapped nut and four-bolt interface. Avoids a long cantilevered printed shaft. Requires measured fits, precision washer and insert tests. |
| 2 | Ø4.3 arm holes empty, no crush control, 1 mm cheek gap | Retain tube. Spread supports 6 mm each way. Model four bolts, four sleeves and eight shims. Use a separate turned pivot. Minimum nominal bolt-end side reserve 0.8 mm. |
| 3 | Central custom races, 16 balls, two thrust tracks, cage and 32 more balls. Zero nominal thrust clearance, 0.5 mm running gap | Two standard 6807s separated by 26 mm center to center. Adjustable by matched spacers and shimming. 1.8 mm lid clearance. Costs 40.5 mm more pitch height and requires two recoveries or purchases. |
| 4 | Gear and motor hardware omitted, holder fused into motor | Retain 4:1 gearing. Steel dowels, motor screws, case ties, separated sensor holder, test ring and driver access checks. Two saddle collisions removed with local bores. |
| 5 | R1 tube contact near −39°, R4 verification mainly static | Wider 184 mm table now touches sooner, between −37.6° and −37.7°. Bench interference comes first. Limit negative tilt and reserve an overhead cable route. |

### Reproduce locally

Keep this folder at the current depth beside Square/Actuator.FCStd and Yaw-R4/FreeCAD. Use a fresh sibling copy for experiments. Scripts overwrite products in their own directory. Do not rebuild over open files or unsaved changes. Versions used were FreeCAD 26.3 with bundled Python 3.13 on macOS and Shapely 2.2.0.

1. Run `sh fc.sh save.py` from the copy. It reads the two archived files, creates new geometry, exports STEP and STL, and writes reports/parts.csv and print.csv. Keep STL and reports directories present.
2. With the new output files closed, run finish.FCMacro then tools.FCMacro via FreeCAD Macro → Execute. They create the editable controls, native interfaces, images and bench ring. The full station check assumes default values and filenames. Keep R5 documents of the same names closed elsewhere. Do not save changes to R4.
3. Run `sh validate.sh` in the copy. The intersection pass takes several minutes. Review logs, including limits and actual dimensions after edits. The motor, tube, pitch support and other inherited features constrain what parameter combinations fit. The window, screw lengths, pilots in inherited parts, height and tests are coordinated at defaults. Global resizing requires corresponding engineering changes. The beam and tolerance calculations use nominal dimensions.
4. [reports](reports) contains generated results. The engineering record describes all assumptions. The old ShapeForge state remains at R4. No Onshape handoff is part of this revision.
