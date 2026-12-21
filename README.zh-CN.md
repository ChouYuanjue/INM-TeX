# Informal Notes on Mathematics

Runnel Zhang · 英文合订本 · [English](README.md)

**[读整本 PDF](https://www.runnelzhang.com/notes/inm.pdf)** · **[找一篇笔记](https://www.runnelzhang.com/library/notes)** · **[翻开 3D 书](https://chouyuanjue.github.io/inm-3d-book/)**

取 1 的平方根，先选 +1。让自变量绕着零走一整圈，同时连续地跟踪那个根。自变量回到了 1，根却走到了 −1。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/complex-lift-dark.svg">
    <img src="docs/edition/complex-lift-light.svg" width="720" alt="左图中，自变量绕原点一整圈；右图中，连续追踪的平方根只走了半圈，从正一到负一。">
  </picture>
</p>

*自变量绕一整圈，平方根只走半圈。* 据[《When Roots Walk Around Holes》](https://www.runnelzhang.com/notes/2026/N-20261030.pdf)重绘。[翻到原图](https://chouyuanjue.github.io/inm-3d-book/#p=1175)。

一部由 175 篇有日期的笔记编成的书，分十三部。不少篇章从一笔计算、一张图，或者一道在学校遇到的题开始。这一篇从平方根走到覆盖空间；换一篇，几个字母的重叠决定了掷硬币得等多久，换个范数，神经网络更新的方向也会跟着变。翻到哪里，便从哪里开始。

## 怎么读

**[全书目录](docs/CONTENTS.md)** 按合订本 1,310 页的正文顺序排列，每篇可打开独立 PDF、3D 书中对应的印刷页，或 TeX 源文件。**[逐篇档案](https://www.runnelzhang.com/library/notes)** 保留原日期，可按标题、编号、主题或小节搜索。3D 阅读器则适合随手翻几页，也能把链接直接发到书中的某一页。

## 从这四处翻进去

**绕一圈，什么会换位？** [《When Roots Walk Around Holes》](https://www.runnelzhang.com/notes/2026/N-20261030.pdf)从两个平方根构造覆盖空间，解释闭路怎样交换它们。到[《Twenty-Seven Lines on a Cubic Surface》](https://www.runnelzhang.com/notes/2026/N-20261109.pdf)里，被换位的是直线。在射影平面上吹起六个一般位置的点，六条例外曲线、十五条过两点的直线和六条过五点的二次曲线，恰好数出二十七；末节再让曲面沿着闭路运动，跟踪这些直线。

**同一枚硬币，等得不一样久。** 任意固定的三次抛掷，出现 HHH、HTH、HHT 的概率都是 ⅛。等它们首次出现，却平均要抛 14、10、8 次。差别在于哪些结尾又是各自的开头：HHH 有 H 和 HH，HTH 只有 H，HHT 一个也没有。[《Waiting for a Pattern》](https://www.runnelzhang.com/notes/2026/N-20261107.pdf)沿着这个重叠现象，不只算均值，还算出整个等待时间分布。

**两个「范畴」。** Oxtoby 的《Measure and Category》讲的是 Baire 范畴：实数集可以是零测集，在拓扑意义下却很大。[《Almost Nowhere, Yet Everywhere》](https://www.runnelzhang.com/notes/2026/N-20261020.pdf)具体构造了这样的集合。[《A Categorical Derivation of Lebesgue Integration》](https://www.runnelzhang.com/notes/2026/N-20261119.pdf)则顺着书名的另一种读法：把两个函数分别缩放到单位区间的两半再拼起来，新函数的积分是原来两个积分的平均。配上 Banach 空间结构，这条拼接规则能确定什么？

**多大才算一小步？** [《From Tangent Lines to Convex Duality》](https://www.runnelzhang.com/notes/2023/N-20230310.pdf)从凸函数的一条支撑线出发，取共轭得到 Young 不等式，归一化再得到 Hölder 不等式。[《How Should a Neural Network Take a Step?》](https://www.runnelzhang.com/notes/2026/N-20261017.pdf)从对角元为 (8, 1) 的梯度矩阵出发：如果要求更新量的最大奇异值不超过 1，往哪走才能让损失的一阶下降最大？这个问题把极分解和 Muon 引了出来。

## 从散页到合订本

最早的 TeX 笔记是在学集合论时写的。其中一张对偶表的第一条，是从既开又闭的子集构成的布尔代数恢复 Stone 空间。[那篇笔记](https://www.runnelzhang.com/notes/2021/N-20210721.pdf)从三个点讲起，只问能用一组「是」或「否」的问题辨认出什么。后来，手记、书页批注、讲座和通信中的材料也加了进来，原文有中文、英文，偶尔用俄文。

[旧档](https://github.com/ChouYuanjue/Informal_Notes_on_Mathematics)保留了早期形态。英文合订本重写解释、补过推导、重做过图，把同主题的文章放到一起，同时保留篇首日期。全书版式借鉴 Evan Chen 的 [*An Infinitely Large Napkin*](https://web.evanchen.cc/napkin.html)。另见[自序](https://chouyuanjue.github.io/inm-3d-book/#p=5)、[项目页](https://www.runnelzhang.com/projects/inm-tex)及[版本清单](inm-release.json)。

<details>
<summary><strong>TeX 源码、编译与勘误</strong></summary>

[主文件](inm.tex)用 XeLaTeX 编译，[各篇源文件](tex/notes)以笔记编号命名。提勘误时请写编号和小节名，这样即使重排了页码，也找得到原处。

安装 XeLaTeX、Biber 和 latexmk 后，在仓库根目录执行：

```sh
latexmk -interaction=nonstopmode -halt-on-error
```

仓库保留[完整 PDF](inm.pdf)。文件结构与在线版本的同步方法见[编译与出版说明](docs/PUBLISHING.md)。

</details>
