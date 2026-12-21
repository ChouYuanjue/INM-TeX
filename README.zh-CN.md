<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/title-dark.png">
    <img src="docs/edition/title-light.png" width="100%" alt="Informal Notes on Mathematics — revised English edition">
  </picture>
</h1>

**[打开全书 PDF](https://www.runnelzhang.com/notes/inm.pdf)** · **[按篇检索](https://www.runnelzhang.com/library/notes)** · **[翻阅 3D 书](https://chouyuanjue.github.io/inm-3d-book/)**

Runnel Zhang · 175 篇笔记 · 13 部 · 1,310 页 · [English](README.md)

一本逐年长成的数学笔记。早几篇问，凭一张「是／否」的回答表能把空间找回来吗？三角形里的三只圆为什么偏偏交于一点？后来的篇章问，优化器拿到一个矩阵梯度，究竟要把这一步走到哪里？把有限集合的对称记下来，又会怎样遇见球面？学数学时遇到的这些问题，连同日期、图、误读和半途换过的思路，一起编进了书里。

## 先翻三页

### 没有回到原处的平方根

取 1 的平方根，先选 +1。让自变量逆时针绕零一整圈，同时连续跟踪那个根。自变量回到了 1，根却走到了 −1。再绕一圈，根才回来。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/edition/complex-lift-dark.svg">
    <img src="docs/edition/complex-lift-light.svg" width="720" alt="左图的自变量绕原点一整圈；右图的平方根只走半圈，从正一到负一。">
  </picture>
</p>

*自变量绕一整圈，平方根只走半圈。* [翻到原图](https://chouyuanjue.github.io/inm-3d-book/#p=1175)。

[《When Roots Walk Around Holes》](https://www.runnelzhang.com/notes/2026/N-20261030.pdf)接着看三次方程 $z^3-3z=t$。根只会在 $t=±2$ 碰撞。分别绕着这两个值走一圈，每次会交换两个根，但交换的不是同一对；两种交换合起来能得到三个根的全部六种置换。到[《Twenty-Seven Lines on a Cubic Surface》](https://www.runnelzhang.com/notes/2026/N-20261109.pdf)，移动的不是根，而是线。把射影平面上六个一般位置的点吹起，六条例外曲线、十五条过两点的直线和六条过五点的二次曲线，恰好给出二十七条线。最后一节让曲面沿着闭路变化，再看二十七条线如何换位。

### 一枚会记住开头的硬币

用同一枚均匀硬币，分别等 HHH、HTH、HHT 首次出现。在任意固定的三次抛掷中，它们出现的概率都是 ⅛，平均等待时间却不一样：

| 目标 | 同时是开头与结尾的短串 | 平均抛掷次数 |
| --- | --- | ---: |
| HHH | H、HH | 8 + 2 + 4 = **14** |
| HTH | H | 8 + 2 = **10** |
| HHT | 无 | **8** |

[《Waiting for a Pattern》](https://www.runnelzhang.com/notes/2026/N-20261107.pdf)里，每次开抛前有一名新赌客进场，依次押目标的每个字母，赢了就把本利继续押在下一字母上。整个词第一次出现时，还赢着的恰是押中各个重叠段的人，包括完整的词；赢了 $k$ 次，手中就是 $2^k$。同篇还画了有限自动机，用来算出整个等待时间分布，而不只是均值。[翻到书中的自动机图](https://chouyuanjue.github.io/inm-3d-book/#p=307)。

### 一样大的两步，为什么走得不一样？

设梯度矩阵的对角元是 8 和 1，只许走算子范数不超过 1 的一步。归一化梯度给出对角元 (−1, −⅛)，负的极因子给出 (−1, −1)。两步的最大奇异值都是 1，预测的一阶损失降幅却分别是 65/8 和 9。哪一步才是「最陡」，得先定义怎样度量一步，而不只是调一个学习率。

[《How Should a Neural Network Take a Step?》](https://www.runnelzhang.com/notes/2026/N-20261017.pdf)从这里走向 Muon。不妨和[《Backpropagation in One MLP Layer》](https://www.runnelzhang.com/notes/2025/N-20250926.pdf)一起看：全体输出对权重矩阵的导数有三个指标，反向传播的链式法则却会缩并掉一个，只留下误差向量与输入的外积。一篇问矩阵是怎么来的，另一篇问怎么动它。

## 同一个问题，跨几部读

**两个「范畴」。** [《Almost Nowhere, Yet Everywhere》](https://www.runnelzhang.com/notes/2026/N-20261020.pdf)构造了零测的余稀集，也构造了没有内点但测度为正的闭集。Oxtoby 的《Measure and Category》说的是 Baire 范畴，它和测度不总是对同一个集合给出相同的「大小」。[《A Categorical Derivation of Lebesgue Integration》](https://www.runnelzhang.com/notes/2026/N-20261119.pdf)按书名的另一种读法出发：把两个函数缩放到单位区间的两半再拼起来，积分是原来两个积分的平均。配上 Banach 空间结构，这条拼接规则通往 Leinster 对积分的刻画。

**局部描述怎么拼成一个空间？** 从[《A Gateway to Dualities》](https://www.runnelzhang.com/notes/2021/N-20210721.pdf)开始，只留下 Stone 空间开闭集的布尔代数，还能把点找回来。到[《Zariski Geometry》](https://www.runnelzhang.com/notes/2024/N-20241026.pdf)，方程 $x=0$ 和 $x^2=0$ 的普通解相同，只有后者的坐标环里保存了一个非零而平方为零的元素。[《Projective Schemes and Gluing》](https://www.runnelzhang.com/notes/2025/N-20250301.pdf)把各个仿射图的函数环拼起来；[《What Is a Topos?》](https://www.runnelzhang.com/notes/2024/N-20240211.pdf)则从覆盖范围不同的测量怎样彼此相容讲起，引出层。

**内部的边在哪里抵消？** [《Differential Forms》](https://www.runnelzhang.com/notes/2024/N-20240427.pdf)用同一个边界公式去看微积分基本定理、Green 公式和 Stokes 公式。到了[《Green’s Theorem》](https://www.runnelzhang.com/notes/2026/N-20260417.pdf)，内部边还是逐条抵消，但绕着被挖掉的原点走一圈，积分可以非零。继续算便遇见绕数和留数。这正好接上开头的平方根：同一条绕原点的闭路，在一篇里换了分支，在另一篇里留下了积分。

**线路、体积和频率。** [《Graphical Linear Algebra》](https://www.runnelzhang.com/notes/2021/N-20210621.pdf)把矩阵乘法拆成「沿路径相乘，过路径相加」。[《Permutation Signs, Determinants, and Exterior Powers》](https://www.runnelzhang.com/notes/2022/N-20220725.pdf)说明行列式如何用交替多线性量出有向体积。[《Fourier Series》](https://www.runnelzhang.com/notes/2026/N-20260617.pdf)换一套坐标，让各个频率独立演化。到[《Heat Flow》](https://www.runnelzhang.com/notes/2026/N-20260621.pdf)便能算出，频率 10 比频率 1 在衰减指数上快一百倍。

## 全书十三部

各部像书架，不必依次读。[全书目录](docs/CONTENTS.md)按合订本顺序列出每篇，可直接打开单篇 PDF、3D 书对应页或 TeX。

| 分部 | 可以在这里遇见 |
| --- | --- |
| [I. 数学基础](docs/CONTENTS.md#part-1) · [II. 数论](docs/CONTENTS.md#part-2) | 集合的大小、泛性质、欧几里得下降和同余；从[Bézout 等式](https://www.runnelzhang.com/notes/2022/N-20221030.pdf)到分圆问题。 |
| [III. 组合与离散结构](docs/CONTENTS.md#part-3) · [IV. 函数与不等式](docs/CONTENTS.md#part-4) | 计数、自动机、生成函数；[路径压缩的代价](https://www.runnelzhang.com/notes/2026/N-20261108.pdf)和[切线给出的全局下界](https://www.runnelzhang.com/notes/2023/N-20230310.pdf)。 |
| [V. 线性与多线性代数](docs/CONTENTS.md#part-5) · [VI. 矩阵分析与计算](docs/CONTENTS.md#part-6) | 行列式、张量、矩阵分解、条件数和迭代；有些坐标适合说明线性映射，有些坐标适合真正去算。 |
| [VII. 实分析与复分析](docs/CONTENTS.md#part-7) · [VIII. 多元微积分](docs/CONTENTS.md#part-8) · [IX. 微分方程与动力系统](docs/CONTENTS.md#part-9) | 收敛、积分、微分形式、特征线、波和热流；从局部变化读出整个区域的性质。 |
| [X. 古典与射影几何](docs/CONTENTS.md#part-10) · [XI. 拓扑与同伦](docs/CONTENTS.md#part-11) · [XII. 代数与算术几何](docs/CONTENTS.md#part-12) | [Miquel 的三个圆](https://www.runnelzhang.com/notes/2022/N-20220708.pdf)、[化圆为方时那些不规则的碎片](https://www.runnelzhang.com/notes/2022/N-20221214.pdf)、商空间、纤维化、黎曼曲面和概形。 |
| [XIII. 机器学习与推断](docs/CONTENTS.md#part-13) | 梯度、隐变量、变分推断、非欧几何下的模型，以及[三值权重到底怎么求导](https://www.runnelzhang.com/notes/2026/N-20261126.pdf)。 |

## 日期、页码与英文合订本

**两种顺序。** 印在书里的次序按主题排，[逐篇档案](https://www.runnelzhang.com/library/notes)按日期排，还能按标题、编号、主题或小节查找。档案中每篇都有 PDF 和 TeX。[3D 阅读器](https://chouyuanjue.github.io/inm-3d-book/)让你打开合订本，也能把书中的某一页分享给别人。例如 *When Roots Walk Around Holes* 的编号是 **N-20261030**，印刷页码是 **1135**，对应 [PDF 的第 1175 张](https://chouyuanjue.github.io/inm-3d-book/#p=1175)。引用或勘误时写下编号和小节名，更换版本之后也能定位。

**从散页到合订本。** [自序](https://chouyuanjue.github.io/inm-3d-book/#p=5)开头是一张作者当年没怎么看懂的对偶表。最早用 TeX 记集合论，既是为了学数学，也是练排版。后来材料散进 Flexcil 手记、书页批注、讲座和通信，原文用过中文、英文，偶尔还有俄文。[旧档](https://github.com/ChouYuanjue/Informal_Notes_on_Mathematics)保留了这些早期形态；英文合订本重写过解释，扩展过压缩得太紧的推导，也重绘了一些图。全书版式借鉴 Evan Chen 的 [*An Infinitely Large Napkin*](https://web.evanchen.cc/napkin.html)，页首沿用书中的[原封面画](cover-art.png)。

另见[版本清单](inm-release.json)和[项目页](https://www.runnelzhang.com/projects/inm-tex)。

<details>
<summary><strong>TeX 源码、编译与勘误</strong></summary>

[主文件](inm.tex)用 XeLaTeX 编译，[各篇源文件](tex/notes)以笔记日期命名，编排和共用版式可看[各部文件](tex/volumes)和[导言区](tex/preamble.tex)。安装 XeLaTeX、Biber 和 latexmk 后，在仓库根目录执行：

```sh
latexmk -interaction=nonstopmode -halt-on-error
```

仓库保留[完整 PDF](inm.pdf)。编译环境和各在线版本的同步方式见[编译与出版说明](docs/PUBLISHING.md)。如果遇到有疑问的断言或计算，可以[提出勘误](https://github.com/ChouYuanjue/INM-TeX/issues/new)，注明笔记编号、小节名和具体问题所在。

</details>
