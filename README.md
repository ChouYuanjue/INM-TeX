# Informal Notes on Mathematics

Runnel Zhang · English edition · [中文导读](README.zh-CN.md)

**[Read the book (PDF)](https://www.runnelzhang.com/notes/inm.pdf)** · **[Find a note](https://www.runnelzhang.com/library/notes)** · **[Open the 3D book](https://chouyuanjue.github.io/inm-3d-book/)**

Start with +1 as a square root of 1. Now let the input make one turn about zero and follow the root continuously. The input comes back to 1. The root ends up at −1.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/complex-lift-dark.svg">
    <img src="docs/edition/complex-lift-light.svg" width="720" alt="A complete circle around zero on the left; on the right, the square root travels only halfway around its circle, from plus one to minus one.">
  </picture>
</p>

*One circuit in the input plane, half a circuit in the root plane.* Redrawn from [When Roots Walk Around Holes](https://www.runnelzhang.com/notes/2026/N-20261030.pdf). [Open at the original figure](https://chouyuanjue.github.io/inm-3d-book/#p=1175).

A mathematical notebook in 175 dated pieces, gathered into thirteen parts. The notes often begin with a calculation, a picture, or a problem from school. Here a square root turns into a covering space; elsewhere the overlap in a string of coin tosses controls a waiting time, or a change of norm sends a neural-network update in a different direction. Begin anywhere.

## Reading the collection

The **[complete contents](docs/CONTENTS.md)** give the order of the 1,310-page volume. Each line leads to the individual PDF, the printed folio in the 3D book, and the TeX source. The **[dated archive](https://www.runnelzhang.com/library/notes)** lets you find a note by title, number, subject, or section heading. The 3D reader turns and opens the same book; use it to leaf through a part or to send someone straight to a figure.

## Four places to begin

**Loops and the things they move.** [When Roots Walk Around Holes](https://www.runnelzhang.com/notes/2026/N-20261030.pdf) builds the covering from the two square roots and explains how a loop permutes them. In [Twenty-Seven Lines on a Cubic Surface](https://www.runnelzhang.com/notes/2026/N-20261109.pdf), the things that move are lines. Blow up six points in general position in the projective plane: six exceptional curves, fifteen lines through pairs, and six conics through five points give the count. The last section follows the lines as the surface moves around a loop.

**A fair coin that makes you wait.** The words HHH, HTH, and HHT each have probability ⅛ in a fixed block of three tosses. The average waits for their first occurrence are 14, 10, and 8. The difference is in which suffixes repeat a beginning: H and HH for HHH; only H for HTH; none for HHT. [Waiting for a Pattern](https://www.runnelzhang.com/notes/2026/N-20261107.pdf) uses that overlap to compute not just the mean but the entire distribution.

**Two meanings of “category.”** Oxtoby’s *Measure and Category* is about Baire category: a set of reals can have measure zero and still be topologically large. [Almost Nowhere, Yet Everywhere](https://www.runnelzhang.com/notes/2026/N-20261020.pdf) constructs such a set. [A Categorical Derivation of Lebesgue Integration](https://www.runnelzhang.com/notes/2026/N-20261119.pdf) takes the other reading of the title seriously. Joining two functions on the halves of the unit interval averages their integrals. What does that rule, together with the Banach-space structure, determine?

**What counts as a small step?** [From Tangent Lines to Convex Duality](https://www.runnelzhang.com/notes/2023/N-20230310.pdf) starts with a supporting line and gets Young’s inequality by taking a conjugate, then Hölder’s by normalization. [How Should a Neural Network Take a Step?](https://www.runnelzhang.com/notes/2026/N-20261017.pdf) begins with a gradient whose diagonal is (8, 1): if the update’s largest singular value may not exceed 1, which direction gives the greatest first-order decrease? The answer leads to the polar decomposition and Muon.

## The edition

The first typed notes grew out of learning set theory. One contains a table of dualities that begins with a striking reversal: recover a Stone space from the algebra of its clopen sets. [That chapter](https://www.runnelzhang.com/notes/2021/N-20210721.pdf) starts with three points and asks how much you can learn from yes-or-no questions alone. The collection later took in handwritten pages, book annotations, talks and correspondence, in Chinese, English, and occasionally Russian.

The [earlier archive](https://github.com/ChouYuanjue/Informal_Notes_on_Mathematics) preserves those forms. The English edition revisits explanations, proofs, and diagrams, bringing related subjects together without erasing the dates on individual chapters. Its layout draws on Evan Chen’s [*An Infinitely Large Napkin*](https://web.evanchen.cc/napkin.html). See the [preface](https://chouyuanjue.github.io/inm-3d-book/#p=5), the [project page](https://www.runnelzhang.com/projects/inm-tex), and the [edition record](inm-release.json).

<details>
<summary><strong>TeX, compiling, and corrections</strong></summary>

The [main file](inm.tex) uses XeLaTeX, and [the individual chapters](tex/notes) are named by note ID. When proposing a correction, use the ID and the section heading so the passage can be found after the pages move.

With XeLaTeX, Biber, and latexmk installed, build from the repository root:

```sh
latexmk -interaction=nonstopmode -halt-on-error
```

The [compiled PDF](inm.pdf) is kept in the repository. See the [build and publication guide](docs/PUBLISHING.md) for the source layout and how the online editions are synchronized.

</details>
