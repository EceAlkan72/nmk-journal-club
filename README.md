# NMK Theoretical Physics Journal Club

An online reading group run through Nesin Matematik Köyü (NMK) on **gravitational waves, approximation methods in general relativity, and modified gravity**.

Led by **Ece Alkan** (University of Cambridge).

![Approximation methods across a gravitational-wave signal](sessions/01-introduction/figures/fig1_waveform_approximations.png)

## Who it is for

Graduate students and advanced undergraduates. Some familiarity with general relativity helps a lot, but gaps are fine: topic 00 is there to catch up, and questions are always welcome.

Sessions run in English; discussion can switch between Turkish and English.

## Levels

| Label | Meaning |
|---|---|
| 🟢 Entry | Advanced undergraduate; needs a first course in GR at most |
| 🟡 Core | Master's or early PhD; the main reading for the group |
| 🔴 Advanced | Research level; for those heading into the calculations |

Every topic and every paper is labelled. Read the 🟢 and 🟡 items for each topic; 🔴 items are optional until the research block.

## Topics

| # | Topic | Level |
|---|---|---|
| [00](topics/00-prerequisites/README.md) | Prerequisites: general relativity essentials | 🟢 Entry |
| [01](topics/01-gravitational-waves/README.md) | Linearised gravity and gravitational waves | 🟢 Entry |
| [02](topics/02-post-newtonian/README.md) | Post-Newtonian theory | 🟡 Core |
| [03](topics/03-post-minkowskian/README.md) | Post-Minkowskian theory and scattering | 🟡 Core |
| [04](topics/04-numerical-relativity/README.md) | Numerical relativity (context) | 🟡 Core |
| [05](topics/05-scalar-tensor/README.md) | Scalar-tensor gravity | 🟡 Core |
| [06](topics/06-effective-one-body/README.md) | Effective-one-body | 🔴 Advanced |
| [07](topics/07-research-eccentric-st-eob/README.md) | Research: eccentric orbits in scalar-tensor EOB | 🔴 Advanced |

Each topic folder has:
- `README.md`: goals, prerequisites, which chapters of the lecture notes to read (Tong, Sperhake, Maggiore, and others), and discussion questions
- `papers/`: the papers for that topic, with level, reference, link and why to read it
- `notes/`: participants' reading notes

The longer-term aim is to work towards radiation reaction for eccentric orbits in scalar-tensor effective-one-body models (topic 07).

## Main lecture notes and textbooks

- D. Tong, [*General Relativity*](https://www.damtp.cam.ac.uk/user/tong/gr.html), Cambridge Part III lecture notes (free)
- [U. Sperhake, *Part III Gravitational Waves and Numerical Relativity: Lecture Notes*](https://www.damtp.cam.ac.uk/user/us248/Lectures/Notes/gwnr.pdf) (free)
- M. Maggiore, *Gravitational Waves, Vol. 1: Theory and Experiments* (OUP)
- E. Poisson & C. M. Will, *Gravity: Newtonian, Post-Newtonian, Relativistic* (CUP)

## Sessions

| # | Topic | Materials |
|---|---|---|
| 1 | Introductory meeting: gravitational waves, PN/PM/NR/EOB, scalar-tensor gravity | [slides (PDF)](sessions/01-introduction/slides.pdf) · [slides (PPTX)](sessions/01-introduction/slides.pptx) · [figures](sessions/01-introduction/figures) |
| 2 | Linearised gravity and gravitational waves | Reading: [topic 01](topics/01-gravitational-waves/README.md), the GW150914 "basic physics" paper (everyone) and Flanagan & Hughes sections 1–3 (core) |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: add your reading notes to the topic's `notes/` folder using [the template](NOTES_TEMPLATE.md), and suggest papers by opening an issue or a pull request.

## Repository layout

```
topics/     one folder per topic: reading guide, papers, participants' notes
sessions/   slides and figures for each meeting
tools/      scripts that generate the figures (Python/matplotlib) and slides (pptxgenjs)
```
