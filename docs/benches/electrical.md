# Electrical bench

What this project's electrical design aims for and the principles it follows. Changed only by decisions: each change names its decision here and in History.

AllSpice: _owner/repo of the KiCad project, once there is one (its design review comments come to the workshop)_

## Goals

- G1 · _What the board must do: its functions, inputs and outputs._
- G2 · _Its envelope: outline, mounting, where the connectors must be._
- G3 · _Its power: source, rails, idle and peak budget._

## Principles

### P1 · Libraries apart from projects
Symbols, footprints and datasheets live in libraries managed independently of any project, so parts are reused across projects. Projects reference them by relative, deterministic paths (the project's own library tables).

### P2 · The root sheet is the system view
The schematic is hierarchical: the root sheet holds sheet symbols only and shows how the modules connect; each module's parts and nets are on its own child sheet.

### P3 · Legible, conventional schematics
IEC-style symbols drawn as electrical symbols, not package drawings; signals flow left to right, power top to bottom; every net that leaves a sheet is named. An agent's schematic looks like a careful engineer's.

### P4 · Every part traces to its datasheet
Each part links to its datasheet, kept where DRCY and the workshop can read it. Pin mapping is checked against the datasheet before the part is used.

### P5 · Library parts first; a new part is a decision
A part already in the library is the default. A new part is a decision: why it, its datasheet, its availability and price.

### P6 · Checked by ERC, DRC and DRCY, not by word
A design is ready for review only when kicad-cli's ERC and DRC are clean, and passes only when DRCY's review and the user's are answered.

### P7 · Every rail can be measured
Every power rail has a test point and a way to measure its current (a jumper, a shunt, a 0 Ω link).

## Rules

- The newest KiCad. Projects in their own repositories on AllSpice: SKUARE for product work, Datenkrake for tries.
- ECAD files do not merge: one person or agent per board at a time; branches for review only.
- Commits name the symbol, footprint and module or project they change.
- Module sheets may become modules of their own (Git submodules) once they are reused; their interfaces stay stable through hierarchical pins.

## Review checklist

- [ ] ERC and DRC clean with kicad-cli (P6).
- [ ] Root sheet shows only modules and their connections (P2); sheets legible and conventional (P3).
- [ ] Every new part has its datasheet linked and its pins checked (P4, P5).
- [ ] Every IC decoupled as its datasheet says; every rail with a test point and current measurement (P7).
- [ ] Power budget per rail within the project's budget (idle and peak).
- [ ] Connectors: pinout and polarity marked, matching the interface definitions; outline and connectors fit the mechanical pocket.
- [ ] DRCY's findings and the user's AllSpice comments answered.

## Lessons learned

What working on this bench taught, newest first: each from a review note, a conflict, a failure or a measurement, with where it came from. A lesson that keeps coming back is proposed as a principle.

- _None yet._

## History

- 2026-12-07 · Taken from Krake's template; P1–P4 from kaicad's file management principles, P5–P7 from the workshop's first sketch of the electrical bench.
