---
version: 0.1
status: draft            # draft | approved | superseded
project: <slug>
audience: the supplier, the analysts and operations; approved by an architect or an architecture board
---

# <Project> — SAD

<!-- Shape: templates/sad.md -->

<!-- What one solution is built from and what the change does to the
architecture as it stands; the rules: its definition
`.claude/skills/forge/states/sad.md`, the shape of an element above
all; CLAUDE.md, prime directive 6 (its language), Versioning & status
(its history companion, templates/history.md). Every element stands
once, in the section of its domain; the impact is a render. What
a layer above holds is cited by ID, never restated. No sign-off
section: the approval is the instance's act, in decisions.md. -->

## Baseline and target
<!-- Short prose: the architecture as it stands where the change
touches it, what it is after the change, and what the SAD draws on
(the layers above, the solution design where present, the sources of
the baseline by path). The impact — every element by kind, domain
and category — is a render of the project's recipe of the genre
`sad-impact`, made from the elements below, never kept here
(POS.2180). -->

## Business
<!-- BB items for the processes, capabilities and actors the change
touches; a light account citing the BRD's UC and BR where it has
them. Delete if empty. -->
- **BB.0010 <Name>.** <What it is in this solution.>
  Category: new | used | changed | eliminated. Effect: <what the
  change does to it | none>. Held by: <BR.NNNN, UC.NNNN, SOL.NNNN |
  carried here>. Owner: <team or supplier>. Model: <identifier>.

## Information systems

### Applications
<!-- BB items for the applications. -->
- **BB.0100 <Name>.** …

### Data
<!-- BB items for the data entities and stores the change touches,
with the system that is their record. Delete if empty. -->
- **BB.0200 <Name>.** …

## Technology
<!-- BB items for the platforms and technical services the solution
runs on. Delete if empty. -->
- **BB.0300 <Name>.** …

## Interfaces
<!-- INT items of every domain, beside the building blocks
(POS.2160); the domain is a field of the item. -->
- **INT.0010 <Name>.** <What it is for.> Domain: business |
  information systems | technology. Provider: BB.NNNN. Users:
  BB.NNNN, BB.NNNN. Crosses: <data, format, protocol>.
  Category: new | used | changed | eliminated. Effect: <…>.
  Held by: <SOL.NNNN | carried here>. Owner: <…>. Model: <…>.

## Infrastructure, qualities and security
<!-- Short prose and BB items for the infrastructure; the
non-functional requirements and the security demands cited by ID
(NFR.NNNN, POS.NNNN) with the elements that answer them; carried here
only where no layer above holds them. -->

## Principles
<!-- One line per principle of the source the principal directs,
by its own name: met — by which elements; traded off — the
decision cited; open — the TBC that keeps it undecided; met and
open may stand together on one line (POS.2190). Delete if the
project has no such source. -->
- <Principle> — met: BB.NNNN, INT.NNNN | traded off: DEC.NNNN | open: TBC.NNNN.

## Deployment and handover to operation
<!-- Where the solution runs, how it gets there — the order and the
steps of the change, the cut-over —, and how operations take it over:
monitoring, runbooks named by path, support. Cited where the solution
design holds it. -->

## Decisions
<!-- One line per architecture decision the solution rests on, cited
where it was made, with the elements it bears on. No decision of the
SAD's own (POS.2190). -->
- POS.NNNN | DEC.NNNN | SOL.NNNN — bears on BB.NNNN, INT.NNNN.
<!-- The ID alone, never the decision's wording; a render for a reader
who needs the wording brings it from where it stands. -->

## Open
<!-- TBC.NNNN: owner, what would close it, whether it blocks the
approval. Delete if empty. -->
- **TBC.0010** (owner: <who>; blocker: yes | no) … Closed by: <what>.
