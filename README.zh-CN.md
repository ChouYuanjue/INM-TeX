<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/title-dark.jpg">
    <img src="docs/edition/title-light.jpg" width="100%" alt="Informal Notes on Mathematics, by Runnel Zhang">
  </picture>
</h1>

**[读整本 PDF](https://www.runnelzhang.com/notes/inm.pdf)** · **[按篇检索](https://www.runnelzhang.com/library/notes)** · **[翻阅 3D 书](https://chouyuanjue.github.io/inm-3d-book/)**

英文合订本 · 175 篇笔记，13 部，1,310 页 · [English](README.md)

Runnel Zhang 早年的笔记里有一张他当时不大能读懂的对偶表。仅看第一行就有个好问题：一个空间的点都忘掉，只留下既开又闭的子集以及它们的布尔运算，还能把点找回来吗？对于 Stone 空间，答案是能。[那篇笔记](https://www.runnelzhang.com/notes/2021/N-20210721.pdf)从三个点出发，问仅凭一组只能答「是」或「否」的问题，能辨认出什么。

《Informal Notes on Mathematics》收录了学校里的题目、听讲座时遇到的问题、通信中的讨论，也收录了原先写在书页空白处的推算。合订本把同一主题的篇章放在一起；[逐篇档案](https://www.runnelzhang.com/library/notes)则保留日期，可按标题、编号、分部或小节名查找，每篇都有独立 PDF 和 TeX 源文件。[全书目录](docs/CONTENTS.md)按成书后的次序排列。

## 随手翻开一道题

抛一枚均匀硬币，直到连续出现 **HHH**（三次正面）。另起一局改等 **HTH**，再另起一局等 **HHT**。每个词在任意固定的三次抛掷中出现的概率都是 ⅛，平均等候的次数却分别是 **14、10、8**。

看看哪些尾巴又是开头。HHH 的末尾有两段能接回开头：H 和 HH；HTH 只有 H；HHT 一段也没有。超出八次的部分，恰好分别是 2 + 4、2 和 0。要逐次跟踪进度，也只需记住末尾还能与目标开头吻合的最长一段。下面画的是等 HTH 的情形。

<p align="center">
  <a href="https://chouyuanjue.github.io/inm-3d-book/#p=307">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/edition/prefix-automaton-dark.png">
      <img src="docs/edition/prefix-automaton-light.png" width="430" alt="等待 HTH 的前缀自动机：H 后再来 H 仍在 H；HT 后来 T 则回到空状态，来 H 即完成。">
    </picture>
  </a>
</p>

*图 40.1，选自[《Waiting for a Pattern》](https://www.runnelzhang.com/notes/2026/N-20261107.pdf)。* [翻到原图](https://chouyuanjue.github.io/inm-3d-book/#p=307) · [看 TeX](tex/notes/N-20261107.tex)

## 把两篇放在一起读

**一次望文生义，两个「范畴」。** 作者小时候拿起 Oxtoby 的《Measure and Category》，以为讲的是测度论和范畴论。书里的 category 其实是 Baire 范畴：实数集可以在测度意义下微不足道，在 Baire 意义下却很大。[《Almost Nowhere, Yet Everywhere》](https://www.runnelzhang.com/notes/2026/N-20261020.pdf)构造了这样的集合。到[《A Categorical Derivation of Lebesgue Integration》](https://www.runnelzhang.com/notes/2026/N-20261119.pdf)，当年的误读反倒成了一个真问题：把两个函数分别缩放到单位区间的左右两半再拼起来，积分就是原来两个积分的平均。有了这个拼接规则和 Banach 空间结构，究竟能确定多少东西？这一篇读的是 Tom Leinster 的答案。

**限制一步能走多大，也就选了往哪里走。** [《From Tangent Lines to Convex Duality》](https://www.runnelzhang.com/notes/2023/N-20230310.pdf)从凸函数的一条切线出发：局部的斜率给出全局的下界，取共轭便得到 Young 不等式，归一化后又得到 Hölder 不等式。[《How Should a Neural Network Take a Step?》](https://www.runnelzhang.com/notes/2026/N-20261017.pdf)把问题放到一个梯度矩阵前：对角元是 8 和 1，若只限制更新量的最大奇异值不超过 1，沿哪个方向走，损失的一阶下降最多？极因子和普通梯度把这一步用在了不同地方，Muon 由此登场。

**绕一圈回来，谁换了位置？** 沿原点绕一圈，连续跟踪一个平方根。自变量回到了起点，根却变了号。[《When Roots Walk Around Holes》](https://www.runnelzhang.com/notes/2026/N-20261030.pdf)画出两层覆盖，把符号的交换写成置换。到[《Twenty-Seven Lines on a Cubic Surface》](https://www.runnelzhang.com/notes/2026/N-20261109.pdf)，被交换的是直线。在平面上吹起六个一般位置的点，六条例外曲线、十五条过两点的直线和六条过五点的二次曲线，恰好数出二十七；最后一节让曲面也沿闭路变化，看这些线怎么换位。

[翻全书十三部目录 →](docs/CONTENTS.md)

## 从散页到合订本

最早，作者借记集合论笔记练习 LaTeX。后来手写更快，材料逐渐散进 Flexcil、书页边角、讲座笔记和通信里，用过中文、英文，偶尔也用俄文。[旧档](https://github.com/ChouYuanjue/Informal_Notes_on_Mathematics)保留了早期形态。重编英文版时，作者改写了解释，补过推导，也重新处理了图。各篇如今按主题相邻，篇首的日期仍能把它放回原来的时间。[翻到自序](https://chouyuanjue.github.io/inm-3d-book/#p=5)。

全书版式借鉴 Evan Chen 的 [*An Infinitely Large Napkin*](https://web.evanchen.cc/napkin.html)，本页题图沿用书中的[原封面画](cover-art.png)。[版本清单](inm-release.json)记录整本和各篇的对应关系，另见[项目页](https://www.runnelzhang.com/projects/inm-tex)与 [3D 阅读器源码](https://github.com/ChouYuanjue/inm-3d-book)。

<details>
<summary><strong>TeX 源码、编译与勘误</strong></summary>

[主文件](inm.tex)用 XeLaTeX 编译，[各篇源文件](tex/notes)以编号命名。提出勘误时，写下笔记编号和小节名，即使下一版页码移动，也能找到原处。仓库内保留[完整 PDF](inm.pdf)。

安装 XeLaTeX、Biber 和 latexmk 后，在仓库根目录执行：

```sh
latexmk -interaction=nonstopmode -halt-on-error
```

文件组织、Windows 环境要求和三个阅读入口的同步发布方式见[编译与出版说明](docs/PUBLISHING.md)。

</details>
