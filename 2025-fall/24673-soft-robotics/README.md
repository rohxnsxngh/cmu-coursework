# 24-673 - Soft Robotics

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Fall 2025

## About

Two literature reviews and a four-person team project. The project, MOGO, looks at how to join soft robot modules without rigid connectors: it moves from SLA-printed interlocking ribs to a TPU ball-and-socket joint printed by FDM, using nonlinear FEA and force-gauge tests to compare designs.

## Contents

| Folder | Topic | What is there |
|---|---|---|
| [literature-review/](literature-review/) | Background reading | [Review 1](literature-review/review-1.md): shape-memory-alloy swimming robots. [Review 2](literature-review/review-2.md): modular soft robots and the connector compliance ratio |
| [project/reports/](project/reports/) | MOGO papers | LaTeX sources and PDFs, in order: [proposal](project/reports/proposal.tex) (source only), [midterm](project/reports/midterm.pdf), [final report](project/reports/final.pdf), [extended abstract](project/reports/extended-abstract.pdf), [journal-style manuscript](project/reports/journal.pdf) (an unpublished draft) |

The reports are team work. Teammates are shown as "Teammate A/B/C" in the sources and in the PDFs rebuilt from them.

## Building the papers

From `project/reports/`, run `tectonic final.tex` (or `pdflatex` twice); the class is `IEEEtran`. The PDFs here were rebuilt with Tectonic, so fonts and page breaks differ from the submitted versions. The final report also differs in content: it uses the later force chart and the corrected test-equipment description. Eleven of the images in `figures/` were extracted from the original PDFs because the image files had not been saved, so some are low resolution. `proposal.tex` does not build as is: its five images (`1.png`, `2.png`, `3.png`, `merit_1.png`, `merit_2.png`) were not saved.

## Not included

- **Rubrics and grading notes:** course material.
- **Slide decks:** the proposal, midterm and final talks name my teammates, so they are withheld.
- **Drafts and planning notes** for the proposal talk: superseded by the slides and the proposal paper.
- **Papers covered in review 1**, along with two figures copied from papers:
  - G. Bedenik et al., "Bistable SMA-driven engine for pulse-jet locomotion in soft aquatic robots," 2025. [arXiv:2504.03988](https://arxiv.org/abs/2504.03988)
  - J. Hwang and W. D. Wang, "Shape Memory Alloy-Based Soft Amphibious Robot Capable of Seal-Inspired Locomotion," *Advanced Materials Technologies*, 2022. [doi:10.1002/admt.202101153](https://doi.org/10.1002/admt.202101153)
  - C. Cruz Ulloa, S. Terrile and A. Barrientos, "Soft Underwater Robot Actuated by Shape-Memory Alloys 'JellyRobcib' for Path Tracking through Fuzzy Visual Control," *Applied Sciences* 10(20), 7160, 2020. [Article](https://www.mdpi.com/2076-3417/10/20/7160)

Some report figures and slides reproduce images from the papers they cite (for example `literature_comparison.png` and `prototype_fabrication_c.jpg`). Those belong to their original authors and publishers.
