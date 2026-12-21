<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/title-dark.png">
    <img src="docs/edition/title-light.png" width="100%" alt="Informal Notes on Mathematics — revised English edition">
  </picture>
</h1>

**[Open the complete PDF](https://www.runnelzhang.com/notes/inm.pdf)** · **[Browse the notes](https://www.runnelzhang.com/library/notes)** · **[Turn the pages in 3D](https://chouyuanjue.github.io/inm-3d-book/)**

Runnel Zhang · 175 dated notes · 13 parts · 1,310 pages · [中文导读](README.zh-CN.md)

A mathematical notebook that became a book. Early pages ask what can be recovered from a table of yes-or-no answers or how three circles in a triangle come to meet. Later ones ask how an optimizer should spend a step, or what a collection of finite sets remembers about the symmetries of a sphere. The questions came from learning mathematics; the book keeps the dates, diagrams, misreadings, and changes of viewpoint that made them worth writing down.

## Three pages to open first

### The root that did not come home

Start with +1 as a square root of 1. Let the input make one positive turn about zero, and keep following the root continuously. The input returns to 1, but the root has moved to −1. A second turn takes it back.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/complex-lift-dark.svg">
    <img src="docs/edition/complex-lift-light.svg" width="720" alt="A full counterclockwise circuit around zero in the input plane, alongside its lift: a semicircle from the square root +1 to −1.">
  </picture>
</p>

*One circuit in the input plane, half a circuit in the root plane.* [Turn to the original figure](https://chouyuanjue.github.io/inm-3d-book/#p=1175).

[When Roots Walk Around Holes](https://www.runnelzhang.com/notes/2026/N-20261030.pdf) follows the picture to a family of cubics, $z^3-3z=t$. The roots can collide only at $t=±2$. A small loop about either critical value exchanges two roots; loops about the two values give different exchanges and together generate all six permutations. In [Twenty-Seven Lines on a Cubic Surface](https://www.runnelzhang.com/notes/2026/N-20261109.pdf), it is lines rather than roots that move. Six exceptional curves, fifteen lines through pairs of points, and six conics through five points give the count after blowing up six points in general position. The last section sends the surface, and its twenty-seven lines, around a loop.

### A fair coin that remembers the beginning

Wait for HHH, HTH, or HHT on independent tosses of a fair coin. Each word has probability ⅛ of appearing in a fixed block of three tosses. But their first appearances have different mean waiting times:

| Target | Shorter prefixes that are also suffixes | Mean wait |
| --- | --- | ---: |
| HHH | H, HH | 8 + 2 + 4 = **14** |
| HTH | H | 8 + 2 = **10** |
| HHT | none | **8** |

In [Waiting for a Pattern](https://www.runnelzhang.com/notes/2026/N-20261107.pdf), a gambler enters just before each toss and reinvests every winning bet on the next letter. When the word first appears, each still-winning gambler has matched one of its prefix–suffix overlaps, including the word itself. A match of length $k$ pays $2^k$. The same note builds a finite automaton to recover the entire waiting-time distribution, not just its mean. [Open the automaton in the book](https://chouyuanjue.github.io/inm-3d-book/#p=307).

### Two matrix steps of the same size

A gradient has diagonal entries 8 and 1. Under an operator-norm budget of 1, the normalized gradient step has diagonal (−1, −⅛), while the negative polar factor has diagonal (−1, −1). Both have largest singular value 1, but their predicted first-order decreases are 65/8 and 9. Which move counts as *steepest* is a question about geometry before it is a question about tuning a learning rate.

[How Should a Neural Network Take a Step?](https://www.runnelzhang.com/notes/2026/N-20261017.pdf) uses this example to get to Muon. Read it alongside [Backpropagation in One MLP Layer](https://www.runnelzhang.com/notes/2025/N-20250926.pdf): the derivative of the whole output with respect to a weight matrix has three indices, but backpropagation contracts away one, leaving the outer product of an error vector and the input. One note asks where the matrix comes from; the other asks what it means to move it.

## Follow a question across the book

**The two meanings of “category”.** [Almost Nowhere, Yet Everywhere](https://www.runnelzhang.com/notes/2026/N-20261020.pdf) builds a comeager set of measure zero and a closed set of positive measure with no interior. Oxtoby’s *Measure and Category* is about the apparent conflict between these two ways of measuring size. [A Categorical Derivation of Lebesgue Integration](https://www.runnelzhang.com/notes/2026/N-20261119.pdf) reads the title in the other sense: concatenate two functions on the halves of the unit interval and their integrals average. With Banach-space structure, this gives a route to Leinster’s characterization of the integral.

**How local descriptions become a space.** Start with [A Gateway to Dualities](https://www.runnelzhang.com/notes/2021/N-20210721.pdf), where the algebra of clopen sets lets you recover a Stone space. In [Zariski Geometry](https://www.runnelzhang.com/notes/2024/N-20241026.pdf), the equations $x=0$ and $x^2=0$ have the same ordinary points; only the second coordinate ring remembers a nonzero element whose square is zero. [Projective Schemes and Gluing](https://www.runnelzhang.com/notes/2025/N-20250301.pdf) then puts rings of functions on affine charts and glues them. For a different payoff of the same local-to-global question, [What Is a Topos?](https://www.runnelzhang.com/notes/2024/N-20240211.pdf) introduces sheaves through compatible local measurements.

**What cancels in the interior?** [Differential Forms](https://www.runnelzhang.com/notes/2024/N-20240427.pdf) gives the single boundary formula behind forms of the fundamental theorem of calculus, with orientations doing real work. In [Green’s Theorem](https://www.runnelzhang.com/notes/2026/N-20260417.pdf), internal edges cancel, but a circuit around the missing origin can still detect winding. Follow the calculation far enough and it becomes a residue computation. This is the calculus companion to the square-root loop above: one circuit changes a branch in one note and registers a nonzero integral in the other.

**Wires, volume, and frequency.** [Graphical Linear Algebra](https://www.runnelzhang.com/notes/2021/N-20210621.pdf) explains matrix multiplication by multiplying weights along each path and adding over paths. [Permutation Signs, Determinants, and Exterior Powers](https://www.runnelzhang.com/notes/2022/N-20220725.pdf) explains why a determinant picks out alternating volume rather than merely accumulating path weights. Take a different basis in [Fourier Series](https://www.runnelzhang.com/notes/2026/N-20260617.pdf), and modes become the right coordinates for evolution. Now [Heat Flow](https://www.runnelzhang.com/notes/2026/N-20260621.pdf) can tell you exactly why a frequency of 10 decays a hundred times faster *in the exponent* than a frequency of 1.

## The thirteen parts

The parts are a shelf, not a prescribed order. The [full contents](docs/CONTENTS.md) list every dated chapter and link to its standalone PDF, folio in the 3D reader, and TeX.

| Part of the book | A sense of the terrain |
| --- | --- |
| [I. Foundations](docs/CONTENTS.md#part-1) · [II. Number Theory](docs/CONTENTS.md#part-2) | Sets and size, universal properties, Euclidean descent, congruences; from [Bézout identities](https://www.runnelzhang.com/notes/2022/N-20221030.pdf) to cyclotomic questions. |
| [III. Combinatorics](docs/CONTENTS.md#part-3) · [IV. Functions and Inequalities](docs/CONTENTS.md#part-4) | Counting, finite automata, generating functions, and sharp inequalities; [the cost of path compression](https://www.runnelzhang.com/notes/2026/N-20261108.pdf) and [the global bound hidden in a tangent line](https://www.runnelzhang.com/notes/2023/N-20230310.pdf). |
| [V. Linear and Multilinear Algebra](docs/CONTENTS.md#part-5) · [VI. Matrix Analysis](docs/CONTENTS.md#part-6) | Determinants, tensors, decompositions, conditioning, and iteration; coordinates that clarify a map versus coordinates that make a computation cheap. |
| [VII. Real and Complex Analysis](docs/CONTENTS.md#part-7) · [VIII. Calculus in Several Variables](docs/CONTENTS.md#part-8) · [IX. Differential Equations](docs/CONTENTS.md#part-9) | Modes of convergence, integration, differential forms, characteristics, waves and heat; a local law becomes a statement about a whole domain. |
| [X. Classical and Projective Geometry](docs/CONTENTS.md#part-10) · [XI. Topology and Homotopy](docs/CONTENTS.md#part-11) · [XII. Algebraic and Arithmetic Geometry](docs/CONTENTS.md#part-12) | [Miquel’s circles](https://www.runnelzhang.com/notes/2022/N-20220708.pdf), [the pieces in Tarski’s circle-squaring problem](https://www.runnelzhang.com/notes/2022/N-20221214.pdf), quotients, fibrations, Riemann surfaces, and schemes. |
| [XIII. Machine Learning and Inference](docs/CONTENTS.md#part-13) | Gradients, latent variables, variational inference, non-Euclidean model geometry, and [what differentiation can mean for ternary weights](https://www.runnelzhang.com/notes/2026/N-20261126.pdf). |

## Dates, files, and the English edition

**Two orders.** The book places related notes on the same shelf. The [dated archive](https://www.runnelzhang.com/library/notes) preserves their sequence in time and lets you search by title, note identifier, subject, and section heading. Each entry offers its own PDF and TeX. The [3D reader](https://chouyuanjue.github.io/inm-3d-book/) opens the bound book; its shareable links point to PDF leaves. For example, *When Roots Walk Around Holes* is **N-20261030**, begins on printed folio **1135**, and opens at [PDF leaf 1175](https://chouyuanjue.github.io/inm-3d-book/#p=1175). Use the note ID and section title when citing or reporting a passage: unlike pagination, they are independent of the surrounding chapters.

**From loose pages to a volume.** The [preface](https://chouyuanjue.github.io/inm-3d-book/#p=5) begins with a table of dualities that the author could barely read when he first saw it. Early notes on set theory were an excuse to practice LaTeX. The collection grew into handwritten Flexcil pages, margins of books, seminar notes, and correspondence, written in Chinese, English, and occasionally Russian. The [earlier archive](https://github.com/ChouYuanjue/Informal_Notes_on_Mathematics) preserves those forms. The English edition revisits arguments, expands compressed passages, and redraws diagrams without erasing the notes’ dates and origins. The layout draws on Evan Chen’s [*An Infinitely Large Napkin*](https://web.evanchen.cc/napkin.html); the header uses the book’s [original cover artwork](cover-art.png).

See the [edition record](inm-release.json) for the compiled edition and individual files, or the [project page](https://www.runnelzhang.com/projects/inm-tex) for the other reading formats.

<details>
<summary><strong>TeX source, local build, and corrections</strong></summary>

The [main source](inm.tex) builds with XeLaTeX. [The chapters](tex/notes) are indexed by date; the outline and shared style live in [the volume files](tex/volumes) and [the preamble](tex/preamble.tex). With XeLaTeX, Biber, and latexmk installed, build from the repository root:

```sh
latexmk -interaction=nonstopmode -halt-on-error
```

The [compiled PDF](inm.pdf) is tracked. See the [publication guide](docs/PUBLISHING.md) for prerequisites and how a new build is synchronized with the note archive and the 3D reader. To propose a correction, [open an issue](https://github.com/ChouYuanjue/INM-TeX/issues/new) with the note ID, section heading, and the disputed statement or calculation.

</details>
