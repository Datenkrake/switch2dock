# Mechanical bench

What this project's mechanical design aims for and the principles it follows. Changed only by decisions: each change names its decision here and in History.

## Goals

- G1 · _What the parts must do: what they hold, carry or protect, and where they live._
- G2 · _Their envelope: the space they must fit, the parts they must hold (board outline, battery, connectors)._
- G3 · _How they are made: printed (which printer, which material), cut, bought._

## Principles

### P1 · Little material, simple shapes
Use as little material as possible and keep the part simple. Anything that looks like over-engineering is discussed before it is modelled.

### P2 · No supports: designed for the print orientation
How the part lies on the bed is chosen first; every face is checked against it. Nothing points down except the bed face; overhangs are at most 45°. A change that makes an overhang slants it at 45° rather than adding supports.

### P3 · Holes square to the bed
A hole square to the bed prints round; one lying sideways does not. Holes are placed square to the bed wherever the design allows.

### P4 · Chamfer pretty much every edge
Every edge is chamfered unless there is a functional reason not to (faces that press or slide on something, fits, slot lips, insides). On the print surface an edge nobody sees stays sharp; a visible one gets a chamfer made so it still prints (45°). Edges facing the user get bigger chamfers (about 2 mm), the rest about 1 mm.

### P5 · Clean transitions
A chamfer or round ends cleanly where it meets another feature; it does not run on past it and leave a notch.

### P6 · Screws from the drawer
M3 button heads (ISO 7380), M3 × 6 and M3 × 8, by default. Countersunk only where the head must sit flush.

### P7 · Heat-set inserts pressed in from the load side
M3 inserts, 4.7 × 4.2 mm, pressed in from the side the load pushes them into, so tightening seats them deeper; about 2.5 mm of plastic above and 2 mm around.

### P8 · Clamps grip generously, away from edges
About 20 mm of grip holds straight (7–11 mm wobbled); pressing screws sit well away from edges and bevels (9 mm in); tightened from where a hand reaches; no clamp part sticks out past the working face.

## Rules

- Fits by printer:

  | Printer | Nozzle | Material | Sliding fit |
  |---|---|---|---|
  | Voron Micron | 0.4 mm | colorFabb PHA | 0.25 mm per side |
  | Voron 2.4 | 0.5 mm | ABS | not tested yet |

  Springs get about 1 mm of room; parts that slide inside another about 0.5 mm.
- Designs live in the workshop's designs/ folder, as SolidCraft files, with STEP (and STL when walls matter) beside them.
- Reviews run in ScanRuler, notes pinned on the part; each answered on the part, then the next version opened.

## Review checklist

- [ ] Print orientation named; no face needs support; overhangs ≤45° (P2).
- [ ] Holes square to the bed, or why not (P3).
- [ ] Every edge chamfered or a reason given; chamfers end cleanly (P4, P5).
- [ ] Screws and inserts from the drawer, inserts from the load side, enough plastic around them (P6, P7).
- [ ] Fits match the printer's table; springs and sliders have room.
- [ ] The envelope and the other benches' numbers (board outline, connectors, budgets) are met; any that are not are conflicts.
- [ ] Nothing that looks over-engineered is left unexplained (P1).

## Lessons learned

What working on this bench taught, newest first: each from a review note, a conflict, a failure or a measurement, with where it came from. A lesson that keeps coming back is proposed as a principle.

- _None yet._

## History

- 2026-12-07 · Taken from Krake's template; principles P1–P8 from the user's 3D-printing guidelines (guidelines-3d-printing.md).
