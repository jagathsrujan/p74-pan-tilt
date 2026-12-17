# P74 · Two-axis pan and tilt

One planetary actuator does both jobs. Mounted vertically, it turns the platform left and right. Mounted horizontally, it raises and lowers a 500 mm aluminium arm. The two drives share the same 38 parts, so a single spare fits either station.

![Complete FreeCAD model with a square fixed base, rotating table, horizontal actuator and long arm](images/overview.png)

The lower square frame stays put. Everything above the gap between the two plates turns together. The orange block at the far end represents a test mass. **R5 is a CAD prototype.** It has no tested payload rating, brake or powered travel limits.

[Open the turret model](FreeCAD-R5/P74_Turret.FCStd) · [Get the standalone actuator](FreeCAD-R5/P74_Master.FCStd) · [Read the workshop guide](FreeCAD-R5/BUILD.md)

## Drag the arm and watch the gears

Download **Code → Download ZIP** and extract the repository. In FreeCAD, use **Macro → Macros** to run [DriveAligned.FCMacro](FreeCAD-R5/DriveAligned.FCMacro). Keep it beside [P74_Aligned.FCStd](FreeCAD-R5/P74_Aligned.FCStd). The macro opens the interactive assembly and synchronizes the gear rotation. Run it again after restarting FreeCAD.

Double-click **Assembly** to activate dragging. Move the table or the arm, or use the motor sliders. Choose **Both drives • cutaway** to see the gears move with the structure. For every 10° of output travel, the input shaft turns 40° and each planet spins −20° relative to its housing.

[Motion guide](FreeCAD-R5/ALIGNED.md) · [340 pose checks](FreeCAD-R5/reports/aligned.csv) · [242 shaft and gear measurements](FreeCAD-R5/reports/ratio.csv)

## Set exact angles in the original turret model

Download the repository with **Code → Download ZIP**, extract it and open `FreeCAD-R5/P74_Turret.FCStd` in FreeCAD. Select **00 • Pan and tilt** in the tree and edit **Pose** in the Data tab.

| Set these angles | Watch what moves |
|---|---|
| Pan 30°, Tilt 0° | The table carries the horizontal motor, both supports and the arm around the vertical axis. |
| Pan 30°, Tilt 45° | The arm lifts while the horizontal motor housing stays put on the table. |
| Pan 0°, Tilt 0° | The model returns to the position shown above. |

The proposed working window is **−90° to +90° pan** and **−25° to +100° tilt**. FreeCAD lets you go past it. Cable twist limits pan. Tilting down brings the tip to bench height around −29.7°, before the tube reaches the table.

## Follow the power from the motor to the arm

### 1. The motor turns the sun gear

![Front view with cover and carrier hidden. A gold sun meshes with three blue planets inside the teal ring.](images/mesh.png)

Look down the output axis. The motor shaft turns the **gold 18-tooth sun**. It drives three **blue 18-tooth planets**. Each planet spins on its own bearing while its center travels around the sun. The **teal 54-tooth ring** stays bolted to the housing.

### 2. The carrier collects the motion

![Transparent ring and carrier reveal planet pins behind a red output flange and two blue bearings](images/carrier.png)

The three gold pins connect the planet centers to one carrier. The carrier follows their orbit and turns the red output flange through a double-flat shaft. Two blue bearings guide the shaft. The central screw and washer keep the flange on the shaft.

With the ring fixed, the reduction is **1 + 54/18 = 4**. Four motor turns give one flange turn in the same direction. For example, 20 motor rpm gives 5 output rpm, or 30° per second. Friction reduces the torque available at the flange.

### 3. The lower actuator pans the table

![Vertical cutaway through the table hub, with two blue bearing sections on each side and long gold bolts to the drive flange](images/yaw.png)

Follow the long gold screws from the table down to the red flange. They transmit rotation. The **two blue bearing rows** guide the table hub inside a stationary housing. Each bearing appears twice because the section cuts through both sides of a ring.

The bearings sit 26 mm apart, center to center. When the extended arm tries to tip the platform, the two rows push in opposite directions to resist that moment. R5 uses standard 6807 ZZ bearings here in place of the previous loose-ball assembly.

### 4. The upper actuator tilts the arm

![Horizontal motor at left, transparent gearbox and arm root in the middle, supported pivot at right](images/pitch.png)

Read this view from left to right. The motor drives the same gearbox, now on its side. Four screws couple its flange to the orange arm socket. On the opposite side, the gold spindle turns in a blue 6803 bearing. That support shares the arm weight with the drive side. Only the left side supplies torque.

### 5. The arm bolts clamp against sleeves

![Transparent arm socket and tube exposing two blue cross bolts and gold internal crush sleeves](images/arm.png)

The two blue cross bolts tie the square tube to its socket. Each passes through a gold sleeve inside the tube. Tightening the bolt compresses the sleeve instead of relying on the thin aluminium walls alone. Match the sleeve length to the measured tube interior. The tip clamp uses the same arrangement.

### 6. The encoder watches the motor

![Rear shaft above a gold magnet, small air gap and red sensor chip on a green PCB](images/sensor.png)

A diametrically magnetized disc rotates with the rear shaft above the AS5600 chip. The modeled face gap is 1.35 mm. Verify alignment and magnetic field on the actual hardware.

The sensor sees **motor angle**. After one full motor turn its reading repeats, but the output has advanced 90°. The controller must count turns and establish a home reference after startup. Gearbox backlash and slip downstream remain invisible to this sensor.

## What the checks establish

| CAD check | R5 result |
|---|---|
| Reopened assembly | 231 valid solids, zero detected static overlaps |
| Module interchange | All 38 parts matched at both installed orientations |
| Gear engagement | 201 sampled positions per planet, no nominal tooth collisions |
| Combined travel | 962 sampled pan and tilt poses |
| Print exports | 22 closed STL files including the coupon and bench ring |

The 500 g at 500 mm design study predicts **3.07 N·m peak gravity torque** including the arm and its hardware. At 1 rad/s² acceleration and 75% assumed efficiency, the motor would need about **1.07 N·m before reserve**. The actual motor curve, printed tooth strength, bearing fits and thermal behavior still need bench tests. A power cut can let the arm drop. Secure the rig and provide an independent catch.

## Build one drive first

1. [Print the fit coupon](FreeCAD-R5/STL/00_Fit.stl) and measure the bearing seats, flats and insert pilots.
2. Check the [hardware and shopping list](FreeCAD-R5/BOM.csv). The inventory includes one motor and one sensor. Several bearings are allocated to other builds.
3. Use the [print quantities](FreeCAD-R5/PRINT.csv) to make one drive and the [bench ring](FreeCAD-R5/STL/Bench_ring.stl). Follow the [assembly and commissioning steps](FreeCAD-R5/BUILD.md) before duplicating it.

## Files for builders

| I want to… | Start here |
|---|---|
| Edit fits and interface geometry | [Native FreeCAD feature trees](FreeCAD-R5/P74_Interfaces.FCStd) · [Generator dimensions](FreeCAD-R5/params.json) |
| Import into another CAD package | [Turret STEP](FreeCAD-R5/P74_Turret.step) · [Actuator STEP](FreeCAD-R5/P74_Master.step) |
| Slice the parts | [Oriented STL files](FreeCAD-R5/STL) |
| Review dimensions, loads and tradeoffs | [Engineering record](FreeCAD-R5/ENGINEERING.md) · [Validation output](FreeCAD-R5/reports) |
| Regenerate the model | [Rebuild instructions](FreeCAD-R5/README.md) · [FreeCAD generator](FreeCAD-R5/design.py) |
| Recreate the illustrations | Run [views.FCMacro](views.FCMacro) in FreeCAD with the repository layout intact. It uses a temporary document for cuts, visibility and colors. |

Keep the root-level Actuator.FCStd and the Yaw-R4 folder in place when rebuilding. They are historical inputs. The working models are in **FreeCAD-R5**. The pictures use explanatory colors and selective transparency. They do not specify filament colors.
