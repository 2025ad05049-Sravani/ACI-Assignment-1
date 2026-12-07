# ACI Assignment 1 – PS03: Rescue Robot

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Algorithm](https://img.shields.io/badge/Algorithm-GBFS-green)
![Status](https://img.shields.io/badge/Status-Ready%20for%20Peer%20Review-blue)
![Faculty Clarification](https://img.shields.io/badge/Faculty%20Clarification-Pending-orange)

## Project information

| Field | Details |
|---|---|
| Institution | BITS Pilani – WILP |
| Programme | M.Tech AI & ML |
| Subject | Artificial and Computational Intelligence (ACI) |
| Course code | AIMLCZG557 |
| Assignment | Assignment 1 – PS03 Rescue Robot |
| Group | G019 |
| Group size | 5 |
| Submission deadline | 14 December 2026, 11:55 PM IST |

## Problem statement

Develop an intelligent rescue robot that navigates an 8 × 8 warehouse, avoids obstacles and extinguishes all reachable fire hotspots using Greedy Best-First Search (GBFS). Compare the performance of Manhattan distance and a risk-aware heuristic.

## Environment

| Symbol | Meaning |
|---|---|
| `S` | Robot starting position |
| `.` | Safe cell |
| `#` | Impassable obstacle |
| `H` | Traversable hazardous cell |
| `F` | Fire hotspot |

The robot moves up, down, left or right. Every movement costs one unit. Extinguished fire cells become safe cells.

### Original warehouse grid

```text
S . . # . H . .
# . H # . . . .
. . . . H . # .
. # # . . . . .
H . . . # # . F
. . . H . . . .
. # . . F # H .
. . . H . F . .
```

## Algorithm

GBFS prioritizes the frontier node with the lowest heuristic value: `f(n) = h(n)`.

- **Manhattan heuristic:** `h1(n) = |r - rg| + |c - cg|`
- **Risk-aware heuristic:** `h2(n) = h1(n) + 2 × H(n)`

Here, `H(n)` counts orthogonally adjacent hazardous cells. The risk penalty affects search priority, not actual movement cost.

### Workflow

1. Read and validate the input grid.
2. Identify the robot and fire locations.
3. Select a fire using the minimum heuristic score.
4. Execute GBFS using a priority queue and parent dictionary.
5. Reconstruct and traverse the path.
6. Extinguish the encountered fire and update the environment.
7. Repeat until all targets are processed, recording unreachable fires.
8. Compare both heuristics using independent copies of the original grid.
9. Generate the execution report.

## Implementation

| Function | Responsibility |
|---|---|
| `read_input()` | Parse and validate input |
| `adjacent()` | Generate orthogonal neighbors |
| `heuristic()` | Calculate heuristic scores |
| `gbfs()` | Search and reconstruct paths |
| `simulate()` | Manage rescue stages and performance metrics |
| `generate_report()` | Generate the execution report |
| `main()` | Coordinate program execution |

## How to run

Requirements: Python 3.x. No third-party libraries are required.

Open a terminal in the directory containing `rescue_robot.py` and the input file.

```bash
python rescue_robot.py inputPS03.txt outputPS03.txt
```

The default filenames can also be used:

```bash
python rescue_robot.py
```

The program displays the results in the terminal and writes the report to the output file.

## Experimental results

| Environment | Heuristic | Steps | Hazard visits | Nodes explored | Fires cleared |
|---|---|---:|---:|---:|---:|
| Original grid | Manhattan | 17 | 2 | 20 | 3/3 |
| Original grid | Risk-aware | 17 | 2 | 24 | 3/3 |
| Chemical Storage | Manhattan | 16 | 2 | 19 | 3/3 |
| Chemical Storage | Risk-aware | 18 | 2 | 25 | 3/3 |
| Industrial Plant | Manhattan | 18 | 3 | 23 | 3/3 |
| Industrial Plant | Risk-aware | 18 | 3 | 27 | 3/3 |
| **Total** | **Manhattan** | **51** | **7** | **62** | **9/9** |
| **Total** | **Risk-aware** | **53** | **7** | **76** | **9/9** |

Original grid extinguishing order for both heuristics: `(6,4) → (7,5) → (4,7)`.

Manhattan performed better in the tested environments in terms of search effort and movement count. The risk-aware heuristic explored 22.58% more nodes and required 3.92% more movements, with equal hazard exposure. GBFS does not guarantee an optimal path or minimum hazard exposure.

## Repository contents and review scope

All currently uploaded files are in the repository root. The Python implementation, main input/output and additional test files are available for technical peer review.

| Scenario | Input file | Execution report |
|---|---|---|
| Main submission (original grid) | `inputPS03.txt` | `outputPS03.txt` |
| Original grid (test copy) | `original_grid.txt` | `original_grid_output.txt` |
| Chemical Storage Warehouse | `test_case_1.txt` | `test_case_1_output.txt` |
| Industrial Manufacturing Plant | `test_case_2.txt` | `test_case_2_output.txt` |
| Partially unreachable fires | `unreachable_fire.txt` | `unreachable_fire_output.txt` |
| All fires unreachable | `all_unreachable.txt` | `all_unreachable_output.txt` |
| No hazards | `no_hazards.txt` | `no_hazards_output.txt` |
| Intermediate fire | `intermediate_fire.txt` | `intermediate_fire_output.txt` |
| Invalid grid | `invalid_grid.txt` | Expected validation error; no report required |

The design PDF, editable design document and contribution Excel are not currently included in the repository. They will be added later for group review and final submission preparation. Their absence does not block technical review.

### Reproduce a test

```bash
python rescue_robot.py test_case_1.txt review_output.txt
```

Replace the input filename with any listed test input. Using a separate output filename preserves the uploaded reference reports. For `invalid_grid.txt`, expect an input validation error instead of a successful report.

## Testing

The current implementation passed 13 functional and input-validation checks, including the original grid, sample environments, partially and fully unreachable fires, no-hazard environment, intermediate-fire handling and malformed inputs.

## Current assumptions and pending clarifications

Faculty clarification has been requested for:

- Whether the starting position must be fixed at `(0,0)`.
- Required output syntax.
- Tie-breaking rules (currently deterministic coordinate order for targets and insertion order for frontier nodes).
- Metric counting (currently hazard visits per traversal and explored nodes including start, goal and unsuccessful searches).
- Intermediate-fire handling (currently extinguish immediately and replan).
- Handwritten versus computer-generated design documentation.

These assumptions may change following faculty guidance. Final regression testing and packaging remain pending.

## Alternative modeling approach

A* with risk-weighted movement costs could optimize cumulative path cost to an individual fire. This is a design alternative only; the submitted implementation uses GBFS.

## Submission deliverables

```text
G019_A1_PS03_RescueRobot.zip
├── rescue_robot.py
├── inputPS03.txt
├── outputPS03.txt
├── designPS03_G019.pdf
└── G019_Contribution.xlsx
```

The design PDF and contribution Excel are planned deliverables and will be uploaded later. Development test files, screenshots and editable documents are not part of the planned final submission archive.

## Peer review and collaboration

This repository contains the current working implementation for Group G019. It is ready for technical peer review but has not yet been finalized for submission. Please review the code, test inputs and execution reports now; documentation review will follow once the remaining files are uploaded.

### Review checklist

- [ ] Verify assignment requirement coverage.
- [ ] Review Python implementation and algorithm correctness.
- [ ] Validate heuristic calculations.
- [ ] Verify test cases and experimental results.
- [ ] Review design documentation once uploaded.
- [ ] Identify potential defects and missing scenarios.
- [ ] Review pending faculty clarifications.
- [ ] Obtain final approval from all group members.

### Providing feedback

Use GitHub Issues to report defects, suggest improvements or raise questions. Include the relevant file, test case, expected behavior and observed behavior where applicable.

Discuss proposed changes with the group before merging into the main branch. The final submission will be prepared after peer review, faculty clarification and regression testing are completed.

## Project status

- [x] Requirement analysis
- [x] Python implementation
- [x] Initial functional testing and code review
- [x] Input and output preparation
- [x] Contribution sheet preparation
- [x] Design document draft
- [x] Upload Python implementation and all listed test inputs and reports
- [ ] Upload design documents and contribution Excel (later)
- [ ] Teammate peer review and feedback
- [ ] Faculty clarification
- [ ] Final regression testing
- [ ] Final design document verification
- [ ] Final group approval
- [ ] ZIP packaging and Taxila submission

## Academic use

This repository is intended for private academic collaboration among Group G019 members. Do not distribute the assignment solution publicly without appropriate permission.
