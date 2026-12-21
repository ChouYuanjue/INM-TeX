<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/title-dark.jpg">
    <img src="docs/edition/title-light.jpg" width="100%" alt="Informal Notes on Mathematics, by Runnel Zhang">
  </picture>
</h1>

**[Read the book (PDF)](https://www.runnelzhang.com/notes/inm.pdf)** · **[Browse individual notes](https://www.runnelzhang.com/library/notes)** · **[Turn the pages in 3D](https://chouyuanjue.github.io/inm-3d-book/)**

English edition · 175 dated notes in 13 parts · 1,310 pages · [中文导读](README.zh-CN.md)

One of Runnel Zhang’s early notebooks contains a table of dualities he could barely read. The first entry posed a good question: if all you keep of a space is its algebra of sets that are both open and closed, can you recover the points? For a Stone space the answer is yes. [The note](https://www.runnelzhang.com/notes/2021/N-20210721.pdf) begins with three points and a handful of yes-or-no questions.

*Informal Notes on Mathematics* grew from school problems, seminar talks, correspondence, and calculations made in the margins of books. The collected edition is ordered by subject; the [archive](https://www.runnelzhang.com/library/notes) keeps the dates and lets you search by title, note ID, part, or section. Every entry there has its own PDF and TeX source. The [complete contents](docs/CONTENTS.md) give the order in which the notes appear in the book.

## Open at a problem

Toss a fair coin until you see **HHH**. Now start afresh and wait for **HTH**, or for **HHT**. Each word has probability ⅛ in any given block of three tosses. Their mean waiting times, in that order, are **14, 10, and 8**.

Look at the ends of the words. HHH ends in two shorter copies of its own beginning, H and HH; HTH ends in one, H; HHT ends in none. Those overlaps contribute exactly the extra waits above eight: 2 + 4, 2, and 0. To track progress from toss to toss, only the longest suffix that still begins the target matters. Here is the diagram for HTH.

<p align="center">
  <a href="https://chouyuanjue.github.io/inm-3d-book/#p=307">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/edition/prefix-automaton-dark.png">
      <img src="docs/edition/prefix-automaton-light.png" width="430" alt="Prefix automaton for HTH: a head after H keeps the state H; a tail after HT returns to the empty state; a head after HT completes the word.">
    </picture>
  </a>
</p>

*Figure 40.1, from [Waiting for a Pattern](https://www.runnelzhang.com/notes/2026/N-20261107.pdf).* [Open at the figure](https://chouyuanjue.github.io/inm-3d-book/#p=307) · [Read the TeX](tex/notes/N-20261107.tex)

## Two notes at a time

**A book title read two ways.** As a child, Zhang picked up Oxtoby’s *Measure and Category* expecting category theory. Oxtoby meant Baire category: a set of real numbers can be negligible in measure and still be large in the sense of Baire. [Almost Nowhere, Yet Everywhere](https://www.runnelzhang.com/notes/2026/N-20261020.pdf) builds such a set. [A Categorical Derivation of Lebesgue Integration](https://www.runnelzhang.com/notes/2026/N-20261119.pdf) follows Tom Leinster to the meeting the title seemed to promise: joining two functions on the two halves of an interval averages their integrals. What does that rule, together with the Banach-space structure, determine?

**How a size constraint chooses a direction.** In [From Tangent Lines to Convex Duality](https://www.runnelzhang.com/notes/2023/N-20230310.pdf), a tangent to a convex graph gives a bound valid *everywhere*. Young’s inequality appears as a conjugate-function calculation; Hölder’s follows after normalization. [How Should a Neural Network Take a Step?](https://www.runnelzhang.com/notes/2026/N-20261017.pdf) puts a related question to a matrix: given a gradient with diagonal entries 8 and 1, which update makes the greatest first-order decrease if its largest singular value may not exceed 1? The polar factor spends the available step differently from an ordinary gradient step. This is the way into Muon.

**What comes back from a loop?** Follow a square root continuously as its input goes once around zero. The input comes home; the chosen root returns with the opposite sign. [When Roots Walk Around Holes](https://www.runnelzhang.com/notes/2026/N-20261030.pdf) draws the two sheets and turns this exchange into a permutation. In [Twenty-Seven Lines on a Cubic Surface](https://www.runnelzhang.com/notes/2026/N-20261109.pdf), it is the *lines* that move. Blow up six points in general position in the projective plane: six exceptional curves, fifteen lines through pairs, and six conics through five points account for all twenty-seven. The closing section follows them as the surface travels around a loop.

[Browse all thirteen parts →](docs/CONTENTS.md)

## How the edition came together

The first notes were an excuse to practice LaTeX while learning set theory. Later came handwritten pages in Flexcil, annotations in books, and pieces from talks and correspondence, in Chinese, English, and occasionally Russian. The [earlier archive](https://github.com/ChouYuanjue/Informal_Notes_on_Mathematics) preserves that material. For the English edition, explanations were revised, gaps filled, and diagrams revisited. The subjects now sit together; the dates stayed on the chapters. [Read the preface](https://chouyuanjue.github.io/inm-3d-book/#p=5).

The book layout draws on Evan Chen’s [*An Infinitely Large Napkin*](https://web.evanchen.cc/napkin.html). The artwork on this page is the [original cover plate](cover-art.png). The [edition record](inm-release.json) identifies the compiled book and its individual notes; the [project page](https://www.runnelzhang.com/projects/inm-tex) and [3D reader source](https://github.com/ChouYuanjue/inm-3d-book) accompany it.

<details>
<summary><strong>TeX sources, building, and corrections</strong></summary>

The [book source](inm.tex) uses XeLaTeX; [the chapters](tex/notes) are named by note ID. In an issue or a proposed correction, the note ID and section heading identify the passage even when page numbers move. The [compiled PDF](inm.pdf) is tracked in this repository.

With XeLaTeX, Biber, and latexmk installed, build from the repository root:

```sh
latexmk -interaction=nonstopmode -halt-on-error
```

See the [build and publication guide](docs/PUBLISHING.md) for the file layout, Windows prerequisites, and the workflow that synchronizes the book, note archive, and 3D reader.

</details>
