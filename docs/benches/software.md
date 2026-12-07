# Software bench

What this project's software aims for and the principles it follows. Changed only by decisions: each change names its decision here and in History.

## Goals

- G1 · _What the software must do for the user: its main behaviours._
- G2 · _Where it runs: device, desktop, server; its limits (memory, power, connectivity)._
- G3 · _How it is kept: who changes it, how it is updated._

## Principles

### P1 · Specified before built
A workshop settles behaviour in specs, tickets and ADRs; project sessions build from them. Nothing is built on an open question.

### P2 · Small slices, each one useful
Work is cut into vertical slices that each run end to end and can be checked, built and committed in order.

### P3 · Test-first, at the seams
Behaviour is tested through public interfaces, at the seams the design names; a test per slice, red before green.

### P4 · Deep modules, one vocabulary
Few modules with simple interfaces hiding much. Names come from the project's glossary (CONTEXT.md) and mean one thing.

### P5 · Hard-to-undo choices are ADRs
A decision others will wonder about, or that is costly to reverse, is written as an ADR with the options considered.

### P6 · Plain over clever
The simplest thing that meets the behaviour; dependencies pinned and few.

## Rules

- Specs live in docs/specs/, ADRs in docs/adr/, terms in CONTEXT.md, on the workshop's branch.
- Building goes to project sessions with request_build; they commit per slice and never merge.
- Pushing, pull requests and releases are asked of the user first.

## Review checklist

- [ ] Every behaviour in the spec can be checked by a test or a person (P1, P3).
- [ ] Slices are vertical and ordered; each says how it is tested (P2).
- [ ] Module boundaries and seams are named; terms match CONTEXT.md (P4).
- [ ] Hard-to-undo choices have ADRs (P5).
- [ ] Interfaces to the other benches (pins, protocols, test hooks) are defined, not assumed.
- [ ] Out of scope is written down.

## Lessons learned

What working on this bench taught, newest first: each from a review note, a conflict, a failure or a measurement, with where it came from. A lesson that keeps coming back is proposed as a principle.

- _None yet._

## History

- 2026-12-07 · Taken from Krake's template; principles from how Krake's own workshops and project sessions work (grilling, specs, ADRs, TDD).
