# System design bench

What this project's system design aims for and the principles it follows. Changed only by decisions: each change names its decision here and in History.

## Goals

- G1 · _The parts of the system (boards, enclosure, cables, software) and what each is for._
- G2 · _How it is assembled, and by whom._
- G3 · _Which interfaces must stay stable (to other products, to later versions)._

## Principles

### P1 · Every interface is defined, designed, reviewed
Each place where two parts meet goes through the cycle: defined (one written definition), designed towards by both sides, reviewed against each other. Its state is shown in the interface matrix.

### P2 · One definition, one owner
An interface's definition (pinout, levels, protocol, datum, connector part) is written once and owned by one bench; the others refer to it, never copy it.

### P3 · The root is the system view
The top of every hierarchy shows only the parts and their connections: the system diagram for the product, the root sheet for a schematic. Detail lives a level down.

### P4 · Assembly designed in from the start
How it goes together (order, tools, access to screws and connectors, the harness's path) is designed with the parts, not found when they meet.

### P5 · Interfaces keyed against mistakes
A connector that can be plugged wrong, a part that can be mounted reversed, is designed so it cannot.

### P6 · Stable interfaces between modules
Modules (a board's sheets, a reused part, a software component) meet through interfaces that stay stable while the inside changes.

## Rules

- The interface matrix and the system diagram are kept current as pages of this bench.
- A conflict at an interface is written as a conflict naming both benches, never settled silently in one.

## Review checklist

- [ ] Every interface in the matrix is defined, with its owner (P1, P2).
- [ ] Both sides of each designed interface checked against each other (P1).
- [ ] The system diagram shows only parts and connections (P3).
- [ ] The assembly sequence exists; every screw and connector is reachable (P4).
- [ ] Nothing can be plugged or mounted wrong (P5).
- [ ] Budgets split across the parts add up (with project management).

## Lessons learned

What working on this bench taught, newest first: each from a review note, a conflict, a failure or a measurement, with where it came from. A lesson that keeps coming back is proposed as a principle.

- _None yet._

## History

- 2026-12-07 · Taken from Krake's template; P3 and P6 from kaicad's root-sheet and module principles, the rest from the workshop's decisions on benches (interfaces defined → designed → reviewed; assembly designed in from the start).
