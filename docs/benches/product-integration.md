# Product integration bench

How this project brings its parts together and tests them. Changed only by decisions: each change names its decision here and in History.

## Goals

- G1 · _What "it works" means for this product: the behaviours checked at the end._
- G2 · _What can be measured here: instruments, fixtures, time._

## Principles

### P1 · Bring-up planned before the parts arrive
Each assembly has a bring-up checklist written before it is built: steps in order, each with what to measure and what to expect.

### P2 · Power first, then up the stack
Bring-up goes power (rails, current limited, no smoke), then clocks and reset, then communication, then function. A step passes before the next begins.

### P3 · Every goal and budget has a test
Each goal of every bench and each budget has a test with a pass criterion, listed in the test matrix.

### P4 · Interfaces tested alone before the whole
Each interface is checked on its own (a connector's signals, a protocol's messages) before the assembled product is tested.

### P5 · Testability is designed in
Test points, debug access, logs and a way to update are asked of the other benches while they design, not added after.

### P6 · A failure is recorded, not fixed silently
What does not pass becomes an item in the workshop with what was measured, and the bench it concerns.

## Rules

- Measurements are written into the measurement log with date, setup and values.
- A test's pass criterion is written before it is run.

## Review checklist

- [ ] Bring-up checklist exists for the next assembly, in safe order (P1, P2).
- [ ] Every goal and budget is in the test matrix with a pass criterion (P3).
- [ ] Each interface has a test of its own (P4).
- [ ] Test points, debug access and logs are in the designs (P5).
- [ ] Failures so far are items naming their bench (P6).

## Lessons learned

What working on this bench taught, newest first: each from a review note, a conflict, a failure or a measurement, with where it came from. A lesson that keeps coming back is proposed as a principle.

- _None yet._

## History

- 2026-12-07 · Taken from Krake's template; from the workshop's decisions on benches (product integration: bring-up and testing of the assembled thing).
