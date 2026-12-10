# Switch Dock

A 3D-printed charging dock that clamps onto the edge of a desk and holds a **sprung magnetic USB plug**. A device standing on the desk docks onto the plug.

- **Placement:** the plug sits 17 mm above the desk top and 43 mm in from the edge.
- **Spring:** the device's magnet pulls the plug forward a few millimetres, and a spring on the cable pulls it back when the device is lifted off.
- **Mounting:** the two-part clamp, double-sided tape under the pad, or both, with an optional screw pressing on the desk.

![Switch Dock v8c](images/switch-dock-v8c.png)

Current version: **v8c**.

## Parts

| Part | STL | STEP | What it does |
|---|---|---|---|
| Top part | [`stl/top-part-v8c.stl`](stl/top-part-v8c.stl) | [`step/top-part-v8c.step`](step/top-part-v8c.step) | A 20 × 45 mm block standing on the desk top, with the tray for the plug, the barrel for the spring behind it, and the post down the desk's edge. |
| Clamp jaw | [`stl/clamp-jaw-v8c.stl`](stl/clamp-jaw-v8c.stl) | [`step/clamp-jaw-v8c.step`](step/clamp-jaw-v8c.step) | Reaches 20 mm under the desk top. The clamp screw pulls it up against the top part's post. |
| Cable stop | [`stl/cable-stop-v8c.stl`](stl/cable-stop-v8c.stl) | [`step/cable-stop-v8c.step`](step/cable-stop-v8c.step) | Pinches the cable inside the barrel. The spring pushes against it, which keeps the plug pulled back. |

The STLs already lie on their print faces. The dock as designed fits a desk top **28.75 mm** thick (parameter `t_desk` in the source).

## Printing

| | |
|---|---|
| Printer | Voron Micron, 0.4 mm nozzle |
| Filament | colorFabb PHA |
| Slicer | OrcaSlicer: 0.20 mm layers, 4 walls, 25 % infill |
| Supports | **none** (every face prints without them) |
| All three parts on one plate | about **50 min 36 s, 20.2 g** |

`slice/slice.sh v8c` slices the three parts with these settings into a 3MF. It uses the author's own OrcaSlicer presets, so adjust it for your printer.

## Hardware

| Qty | Part | Where it goes |
|---|---|---|
| 1 | M3 × 35 button head (ISO 7380) | down through the barrel and the post into the jaw: the clamp |
| 1 | M3 heat-set insert, about 4 mm long (for a 4.7 mm hole) | pressed into the jaw from below |
| 1 | compression spring, OD 10 × 20 mm | on the cable, inside the barrel |
| 1 | M3 × 8 button head | into the cable stop, to pinch the cable |
| 1 | M3 × 6 countersunk (ISO 10642), **steel** | flush in the tray floor: the plug's magnet holds onto it |
| 1 | M3 × 8 button head, *optional* | down through the block; it cuts its own thread and its tip presses on the desk |
| 1 | double-sided tape, 20 × 45 mm, *optional* | under the block, on the desk top |
| 1 | magnetic USB cable | plug about 11.5 × 6.5 × 13 mm with a 15 mm boot; cable Ø 3.3 mm |

## Assembly and mounting

1. **Insert:** heat the insert and press it into the jaw from below, 7.2 mm deep. It needs a long soldering tip.
2. **Catch:** screw the M3 × 6 countersunk into the tray floor, under where the plug's front will sit, until it is flush. It cuts its own thread.
3. **Clamp:**
   1. Set the top part on the desk edge, with the tape under the block if you use it.
   2. Hold the jaw under the desk.
   3. Drop the M3 × 35 into the hole in the empty barrel, through the post, and into the insert.
   4. Tighten it with a 2 mm hex key, **snugly, not hard**. The jaw is strong enough, but PHA slowly gives way under a constant hard pull.
4. **Optional screw:** with the clamp tightened, drive the M3 × 8 into the 2.5 mm hole at the bottom of the counterbore under the plug's cable boot. It cuts its own thread, and its tip comes out about 1 mm under the block onto the desk. Drive it only until it bites: it adds grip, and turned further it would lift the block.
5. **Cable:**
   1. Press the cable in through the slots in the tray's front wall and the barrel.
   2. Thread the spring over the cable.
   3. Pinch the cable in the cable stop with its M3 × 8, tightened outside the barrel.
   4. Slide the stop into the barrel from the rear.
   5. Lay the plug in the tray.
   6. Loop the cable back to the desk edge and snap it into the clip behind the spine (the part running down the desk edge).

The order matters: the clamp screw is reached through the barrel, so fit the cable last.

## What's in the repository

| Path | What |
|---|---|
| `stl/` | the parts to print (current version) |
| `step/` | the same parts as STEP, one file each, for any other CAD program |
| `designs/usb-dock-v8c.sc` | the parametric SolidCraft source of the current version |
| `designs/usb-dock-v8c.step` | the whole assembly as one STEP: the three parts with the screws and the insert in place |
| `images/` | the picture above |
| `slice/slice.sh` | slices the parts with OrcaSlicer from the command line |
| `fea/` | a small stress simulation of the clamp (gmsh + scikit-fem), used to compare v6 and v7 |

Earlier versions (v1 … v8b) are in the git history.
