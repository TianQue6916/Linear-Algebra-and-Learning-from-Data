# 附录　Codes and Algorithms for Numerical Linear Algebra（数值线性代数的代码与算法）与 Counting Parameters in the Basic Factorizations（基本分解中的参数计数）

## 书页 418-419 ｜ PDF 页 420-421

---

> <span style="color:#7f8c8d;">本文件覆盖原书的两个 **unnumbered appendix section（无编号附录小节）**，它们不挂在任何章的编号体系下：书页 418 是一张 software package（软件包）来源清单，按 algorithm class（算法种类）把 numerical linear algebra（数值线性代数）的每个环节对应到具体实现；书页 419 是一次 parameter count（参数计数）的复习，把六个 factorization（分解）两边的 free parameter（自由参数）逐个点数并相等。两页在原书均无插图，本文件不裁图、不配图（理由见书页 419 末尾的专段）。体例上，中文为主体，English term 行内夹注为 `English（中文）`；库名 / 项目名 / URL 属 proper noun（专有名词），按原名照抄、不加中译夹注——这与既有九个文件对 AlexNet、YouTube、Google Brain 的处理一致，也因为 URL 一旦被中文括号截断就不可点。</span>

---

<!-- page 420: 书页 418 -->
> <span style="color:#7f8c8d;">**p.420** ｜ 书页 418</span>

> <span style="color:#7f8c8d;">本页为书页 418，是无编号附录 Codes and Algorithms for Numerical Linear Algebra（数值线性代数的代码与算法）的全文：三个总入口加六类算法的来源清单；页眉与印页码不译。</span>

## Codes and Algorithms for Numerical Linear Algebra（数值线性代数的代码与算法）

这一节不是某一章的正文，而是一张 source list（来源清单）：把 numerical linear algebra（数值线性代数）里每一类 algorithm（算法）对应到可以直接下载或调用的 software package（软件包）。原书的组织方式是先给三个总入口，再按算法种类逐条列具体来源。

三个总入口各管一层。第一个是 LAPACK，原书称它是 dense linear algebra（密集线性代数）codes（代码）的 first choice（第一选择）——凡是矩阵规模放得进内存、又是 dense（稠密）的，从解方程到特征值都从这里起步。第二个是 ScaLAPACK，它为 very large problems（超大问题）取得 high performance（高性能）；前缀 Sca 来自 scalable（可扩展），意思是同一套接口被扩展到 distributed memory（分布式内存）上，靠 message passing（消息传递）把矩阵切成块分给多台机器。第三个是 COIN/OR，它为 operations research（运筹学）里的 optimization problem（优化问题）提供 high quality codes（高质量代码）——OR 是 operations research（运筹学）的缩写，这一支关心的是「在一组约束下取最优」，与线代那一支共用矩阵，但目标函数不同。

原书接着写 *Here are sources for specific algorithms.*，即「下面是具体算法的来源」，然后按六类算法逐一铺开。

### Direct solution of linear systems（线性方程组的直接解）

第一类是 linear system（线性方程组）的 direct solution（直接解）——直接解法在有限步内结束，在 exact arithmetic（精确算术）下给出精确解，区别于后面那类逐步逼近的迭代法。原书给四行。

| 任务 | 来源 |
|---|---|
| Basic matrix–vector operations（基本矩阵–向量运算） | BLAS |
| Elimination with row exchanges（带行交换的消元） | LAPACK |
| Sparse direct solvers（稀疏直接解法器；括号里的 UMFPACK 是这类解法器的一个实现名） | SuiteSparse、SuperLU |
| QR by Gram–Schmidt and Householder（用 Gram–Schmidt 正交化与 Householder 变换做 QR） | LAPACK |

这四行的分层很清楚：BLAS 是更底下的那一层，管的是 matrix–vector（矩阵–向量）与 matrix–matrix（矩阵–矩阵）乘法这类 primitive（原语），LAPACK 自己就建在它上面；elimination（消元）之所以要点明 with row exchanges（带行交换），是因为 $A=LU$ 在需要换行时必须写成 $PA=LU$，而 LAPACK 的接口默认做 partial pivoting（部分主元）；sparse（稀疏）那一行换的是数据结构而不是算法——UMFPACK 属于 SuiteSparse 这个集合，SuperLU 是另一个独立实现，两者都用 fill-reducing ordering（减小填入的排序）来控制消元产生的非零元。

### Eigenvalues and singular values（特征值与奇异值）

第二类是把 eigenvalue（特征值）与 singular value（奇异值）算出来。原书两行，都指向 LAPACK。

| 任务 | 来源 |
|---|---|
| Shifted QR method for eigenvalues（求特征值的移位 QR 方法） | LAPACK |
| Golub–Kahan method for the SVD（求 SVD 的 Golub–Kahan 方法） | LAPACK |

这两行对应两条不同的归约路线：shifted QR（移位 QR）是在 QR iteration（QR 迭代）上加一个 shift（位移）$A-kI$ 来加速收敛，最终把矩阵化成 Schur form（Schur 形）；Golub–Kahan 走的是 bidiagonalization（双对角化），先把 $A$ 用左右两组 Householder 变换压成二对角矩阵，再对这个薄矩阵做迭代——所以 SVD 的算法不是「先算 $A^TA$ 再开方」，那条路会把 condition number（条件数）平方。

### Iterative solutions（迭代解法）

第三类是 iterative solution（迭代解法），用在 $A$ 或 $S$ 太大、太稀疏、直接分解会让矩阵产生 fill-in（填入）的场合。原书四行，其中前两行用不同的字母指不同的矩阵，这个区分是有意的。

| 任务 | 来源 |
|---|---|
| Preconditioned conjugate gradients for $Sx=b$（对对称正定 $S$ 的预处理共轭梯度） | Trilinos |
| Preconditioned GMRES for $Ax=b$（对一般 $A$ 的预处理 GMRES） | Trilinos |
| Krylov–Arnoldi for $Ax=\lambda x$（对特征问题的 Krylov–Arnoldi） | ARPACK、Trilinos、SLEPc |
| Extreme eigenvalues of $S$（$S$ 的极端特征值） | see also BLOPEX（另见 BLOPEX） |

字母的用法是这一节唯一的暗号：$S$ 专指 symmetric positive definite（对称正定），conjugate gradient（共轭梯度）只在 $S$ 上保证收敛；一般矩阵写成 $A$，要用 GMRES（广义极小残量法）这类不假定对称的方法。preconditioned（预处理）修饰的是同一个动作：把 $S$ 或 $A$ 左乘一个近似逆 $M^{-1}$，让迭代矩阵的特征值聚拢，迭代步数随之下降——预处理器的选择往往比解法器本身更决定性能。第三行把视线从 $Ax=b$ 移到 $Ax=\lambda x$，Krylov–Arnoldi 是把 Krylov subspace（Krylov 子空间）正交化后投影，得到 Ritz value（Ritz 值）作为特征值近似；最后一行的 extreme eigenvalue（极端特征值）指最大与最小的那几个，BLOPEX 是专门做这一件事的 block（块）版本。

### Optimization（优化）

第四类是 optimization（优化）。原书四行，前三行标在 COIN/OR 里。

| 任务 | 来源 |
|---|---|
| Linear programming（线性规划） | CLP in COIN/OR |
| Semidefinite programming（半定规划） | CSDP in COIN/OR |
| Interior point methods（内点法） | IPOPT in COIN/OR |
| Convex Optimization（凸优化） | CVX、CVXR |

这四行里藏着一个层次差：CLP、CSDP、IPOPT 都是 solver（求解器），输入是已经写成标准形的问题；CVX 与 CVXR 不是 solver（求解器），而是 disciplined convex programming（规则化凸规划）的 modeling layer（建模层）——你把问题按它们的语法写出来，它们负责验证凸性并翻译成 solver（求解器）能吃的形式（这一段是译文的背景补充，非原书文字；CVX 的定位见其官方文档 cvxr.com/cvx）。半定规划之所以单列，是因为它的变量是 matrix（矩阵）而不是 vector（向量），约束写成 $X\succeq0$，即 positive semidefinite（半正定），这类问题在 18.065 的 §III 一带反复出现。

### Randomized linear algebra（随机化线性代数）

第五类是 randomized linear algebra（随机化线性代数）——用 random projection（随机投影）把大矩阵先压到低维，再在低维上做分解，代价从 $O(mn\cdot\min(m,n))$ 降到 $O(mn\log r)$ 量级。原书六行。

| 任务 | 来源 |
|---|---|
| Randomized factorizations via pivoted QR（经带主元 QR 的随机化分解） | users.ices.utexas.edu/~pgm/main_codes.html |
| $A=CMR$ columns/mixing/rows（$A=CMR$ 的三因子分别管 columns（列）、mixing（混合）、rows（行）） | 同上（原书右列留空） |
| Interpolative decomposition (ID)（插值分解） | 同上（原书右列留空） |
| Fast Fourier Transform（快速傅里叶变换） | FFTW.org |
| Repositories of high quality codes（高质量代码仓库） | GAMS、Netlib.org |
| ACM Transactions on Mathematical Software（ACM 数学软件汇刊） | TOMS |

中间两行的右列在原书是空的，来源与第一行共用同一个 URL——那个地址是一个个人代码页，$A=CMR$ 与 interpolative decomposition（插值分解）都属于同一套 randomized（随机化）与 rank-structured（秩结构）算法（这一句是译文的背景补充，原书未写人名，这里也不代为指认）。$A=CMR$ 与本文件书页 419 的 $A=CR$ 只差中间一个 mixing matrix（混合矩阵）$M$：先把列采样成 $C$、行采样成 $R$，再用 $r\times r$ 的 $M$ 把两边接起来，这是把 $CR$ 的「取列取行」改成「随机取列取行」后的样子。

### Deep learning software（深度学习软件）

第六类标着 *see also page 374*（另见书页 374）——那一页落在本仓 `Strang_LaLFD_p370-417.md` 的覆盖区间内，正文已列过深度学习软件。原书这里四行，按语言分组。

| 任务 | 来源 |
|---|---|
| Deep learning in Julia（Julia 中的深度学习） | Fluxml.ai/Flux.jl/stable |
| Deep learning in MATLAB（MATLAB 中的深度学习） | Mathworks.com/learn/tutorials/deep-learning-onramp.html |
| Deep learning in Python and JavaScript（Python 与 JavaScript 中的深度学习） | Tensorflow.org、Tensorflow.js |
| Deep learning in R（R 中的深度学习） | Keras、KerasR |

四行的组织原则是 host language（宿主语言）而不是框架本身：Flux 是纯 Julia 写的，靠 Julia 的 automatic differentiation（自动微分）与 GPU 后端；MATLAB 那一行走的是 Deep Learning Toolbox 的入门教程页；Python 与 JavaScript 共用 TensorFlow 这一套（Python 端是主实现，JavaScript 端是浏览器里跑的移植）；R 那一行把 Keras 的 R 接口与 KerasR 并列。这张表的用处不是选型，而是提醒一件事：同一套 backpropagation（反向传播）与 SGD（随机梯度下降），在四门语言里都有成熟的轮子。

---

<!-- page 421: 书页 419（无编号附录） -->
> <span style="color:#7f8c8d;">**p.421** ｜ 书页 419（无编号附录）</span>

> <span style="color:#7f8c8d;">本页为书页 419，是无编号附录 Counting Parameters in the Basic Factorizations（基本分解中的参数计数）的全文：先并排给出六个分解，再逐个矩阵数参数，最后落到 reduced SVD（简约 SVD）与 rank-$r$ 的一般情形；页眉与印页码不译。</span>

## Counting Parameters in the Basic Factorizations（基本分解中的参数计数）

这一节是一次复习，用的工具只有一个：数数。原书开篇的话是：这是对 linear algebra（线性代数）里 key ideas（关键思想）的一次回顾，这些思想由那些 factorization（分解）表达出来，而计划很简单——*Count the parameters in each matrix.*（数一数每个矩阵里的参数）。作者希望看到的是：在每一个像 $A=LU$ 这样的 equation（等式）里，两边拥有相同个数的 parameters（参数）。

原书先把六个分解并排写出，这是本节要逐一过账的名单：

```math
A = LU \qquad A = QR \qquad S = Q\Lambda Q^{T} \qquad A = X\Lambda X^{-1} \qquad A = QS \qquad A = U\Sigma V^{T}
```

> <span style="color:#7f8c8d;">对应原书：标题下第一行并排写出的六个等式（$S=Q\Lambda Q^{T}$ 里的 $S$ 对称，$A=QS$ 是 polar decomposition（极分解），$A=U\Sigma V^{T}$ 是 SVD）。</span>

### $A=LU$：两边都是 $n^2$ 个参数

原书对这一支的说法是 *For $A=LU$, both sides have $n^2$ parameters.*（对 $A=LU$，两边各有 $n^2$ 个参数）。紧接着，他把六个矩阵的计数排成一张清单——注意这张清单不只服务 $A=LU$，它是本节全部五个 square（方阵）分解的公共零件表：$L$ 与 $U$ 组成 $LU$，$Q$ 是 $QR$ 与 $QS$ 的左因子，$S$ 是 $QS$ 的右因子、又是 $S=Q\Lambda Q^{T}$ 的左边，$X$ 与 $\Lambda$ 组成 $A=X\Lambda X^{-1}$（$\Lambda$ 那一行在原书扫描件上印得像 $A$，按上下文是对角矩阵 $\Lambda$）。

- $L$：diagonal（对角线）上全为 $1$ 的 triangular（三角）$n\times n$ matrix（矩阵），计 $\frac{1}{2}n(n-1)$；
- $U$：diagonal（对角线）自由的 triangular（三角）$n\times n$ matrix（矩阵），计 $\frac{1}{2}n(n+1)$；
- $Q$：orthogonal（正交）$n\times n$ matrix（矩阵），计 $\frac{1}{2}n(n-1)$；
- $S$：symmetric（对称）$n\times n$ matrix（矩阵），计 $\frac{1}{2}n(n+1)$；
- $\Lambda$：diagonal（对角）$n\times n$ matrix（矩阵），计 $n$；
- $X$：由 independent eigenvector（独立特征向量）组成的 $n\times n$ matrix（矩阵），计 $n^2-n$。

> <span style="color:#7f8c8d;">对应原书：*For $A=LU$, both sides have $n^2$ parameters.* 之后的六行清单（$L$、$U$、$Q$、$S$、$\Lambda$、$X$ 各一行，右列是各自的计数）。</span>

原书只给出单个矩阵的计数，没有写相加；下面这些加法是为把「两边相等」显示出来而补的，属译文添加，不是原文。$A=LU$ 这一支的账是：

```math
\frac{1}{2}n(n-1)+\frac{1}{2}n(n+1)=n^2
```

同一张清单还能直接读出另外三支。

$A=QR$ 这一支：右因子 $R$ 是 upper triangular（上三角）矩阵，计数与 $U$ 同为 $\frac{1}{2}n(n+1)$，故 $Q$ 加 $R$ 也是 $n^2$。

$A=QS$ 这一支：$Q$ 是 $\frac{1}{2}n(n-1)$，$S$ 是 $\frac{1}{2}n(n+1)$，两者相加仍是 $n^2$——这就是 polar decomposition（极分解）在方阵上的账。

$S=Q\Lambda Q^{T}$ 这一支：左边 $S$ 是 $\frac{1}{2}n(n+1)$；右边 $Q$ 是 $\frac{1}{2}n(n-1)$、$\Lambda$ 是 $n$，相加得 $\frac{1}{2}n(n-1)+n=\frac{1}{2}n(n+1)$，与左边相等。

### 为什么 $Q$ 是 $\frac{1}{2}n(n-1)$：逐列扣约束

原书对 $Q$ 这一行专门写了 comments（说明），因为正交性不是一个数，而是一串相互独立的约束。它的推理是逐列递降的：$Q$ 的第一列 $q_1$ 是 $\mathbf{R}^n$ 里 unit sphere（单位球面）上的一个点；那个球面是一个 $n-1$ 维的 surface（曲面），正如 $\mathbf{R}^2$ 里的 unit circle（单位圆）$x^2+y^2=1$ 只有一个参数，即 angle（角度）$\theta$（这是原书的类比，把 $n=2$ 的情形当作看得见的样本）。要求 $\|q_1\|=1$ 已经用掉了 $q_1$ 的 $n$ 个参数中的一个，于是 $q_1$ 余 $n-1$ 个。

第二列 $q_2$ 剩 $n-2$ 个：它是 unit vector（单位向量），这是一个约束；它还要与 $q_1$ orthogonal（正交），这是第二个约束。两个约束都 independent（独立），所以从 $n$ 减到 $n-2$。如此下去，第 $k$ 列要付 $k$ 个约束（自身归一化一个，与前面 $k-1$ 列各正交一个）。原书把总和写成：

```math
(n-1)+(n-2)+\cdots+1=\frac{1}{2}n(n-1)
```

> <span style="color:#7f8c8d;">对应原书：*The sum $(n-1)+(n-2)+\cdots+1$ equals $\frac{1}{2}n(n-1)$ free parameters in $Q$.*</span>

这个逐列递减的形状值得记住：它不是「$n^2$ 减去 $n$ 个归一化条件」那种粗算，而是每加一列就多出与已有列数相同的正交条件。若把约束数当成 $\frac{1}{2}n(n+1)$（含对角），得到的就不是 orthogonal（正交）矩阵的维数，而是 upper triangular（上三角）矩阵的维数——两个数只差 $n$，即 $\frac{1}{2}n(n+1)-\frac{1}{2}n(n-1)=n$，正是 $U$ 与 $Q$ 的区别所在。

### 为什么 $X$ 是 $n^2-n$：特征向量的标度冗余

原书对 $X$ 的说明是另一类扣除：eigenvector matrix（特征向量矩阵）$X$ 只有 $n^2-n$ 个参数，不是 $n^2$。理由是 scale（标度）不定：如果 $x$ 是一个 eigenvector（特征向量），那么对任何 $c\neq0$，$cx$ 也是同一个特征方向上的特征向量。原书给的规范化是「要求每个 $x$ 的 largest component（最大分量）为 $1$」，这样每个特征向量花掉一个自由度，剩 $n-1$ 个；$n$ 列合起来就是 $n^2-n$。同一句话还顺手交代了 $X^{-1}$：它没有 free parameter（自由参数），因为 $X$ 一确定，逆就唯一确定。

这一处的扣除与 $Q$ 的扣除性质不同：$Q$ 扣的是 independent constraint（独立约束），$X$ 扣的是 gauge freedom（规范自由度）——同一个 $A$ 被无穷多个 $X$ 表示，我们只是人为挑一个代表。两种扣除在计数上长得一样（都是减），语义上却分属两件事，译者注 1 会展开这个区别为什么让计数「必要但不充分」。

### 前五个分解两边一致

原书接着写 *The count for the two sides now agrees in all of the first five factorizations.*（前五个分解里，两边的计数现在都一致了）。这五个是 $A=LU$、$A=QR$、$S=Q\Lambda Q^{T}$、$A=X\Lambda X^{-1}$、$A=QS$；第六个 $A=U\Sigma V^{T}$ 要另起一段，因为它的矩阵不是方的，左边 $A$ 与右边三个因子的形状都不同。

$A=X\Lambda X^{-1}$ 这一支的账值得单独写出来，因为它是唯一一个「右因子 $X^{-1}$ 一个参数都不出」的分解：

```math
(n^2-n)+n=n^2
```

### SVD 的 reduced form（简约形式）：$m\le n$ 且 full rank

原书对 SVD 的处理换了一个前提：用 reduced form（简约形式），即只留非零的 singular value（奇异值）那部分：

```math
A_{m\times n}=U_{m\times r}\,\Sigma_{r\times r}\,V^{T}_{r\times n}
```

> <span style="color:#7f8c8d;">对应原书：*For the SVD, use the reduced form $A_{m\times n}=U_{m\times r}\Sigma_{r\times r}V^{T}_{r\times n}$ (known zeros are not free parameters!)*</span>

括号里那句 *known zeros are not free parameters!*（已知的零不是自由参数！）是这一节反复出现的判据：一个 $m\times n$ 的矩阵写出来有 $mn$ 个格子，但格子里若被结构规定为 $0$，那些位置不贡献参数。reduced form 把 $\Sigma$ 之外的两块零丢掉了，所以账要在 reduced form 上算。

原书随后固定两个假设：$m\le n$，且 $A$ 是 full rank（满秩）矩阵，于是 $r=m$。在这种情形下，$A$ 的参数计数是 $mn$；$U$、$\Sigma$、$V$ 三者的总数也是 $mn$。$U$ 与 $V$ 里 orthonormal column（标准正交列）的理由与前面 $Q$ 的 orthonormal column（标准正交列）完全相同——只是列数从 $n$ 换成了 $r$，行数分别换成 $m$ 与 $n$。

三个因子各自的计数是：

```math
U\ \text{has}\ \frac{1}{2}m(m-1)\qquad \Sigma\ \text{has}\ m\qquad V\ \text{has}\ (n-1)+\cdots+(n-m)=mn-\frac{1}{2}m(m+1)
```

> <span style="color:#7f8c8d;">对应原书：*$U$ has $\frac{1}{2}m(m-1)$ $\Sigma$ has $m$ $V$ has $(n-1)+\cdots+(n-m)=mn-\frac{1}{2}m(m+1)$*（三个计数写在同一行）。</span>

$V$ 那一项的算法与 $Q$ 同一套：$V$ 有 $m$ 列（因为 $r=m$），第 $k$ 列付 $k$ 个约束，所以从 $n$ 递减到 $n-m$，共 $m$ 项。三项相加恰好是 $mn$——这就是原书说的「总数也是 $mn$」。

### rank-$r$ 的一般情形

原书最后一个问题是本节的核心提问：*How many free parameters in a rank $r$ matrix?*（一个秩为 $r$ 的矩阵有多少个自由参数？）。做法是把上一段的计数推广到 $U_{m\times r}\Sigma_{r\times r}V^{T}_{r\times n}$，不再假定 $m\le n$ 或 $r=m$：

```math
U\ \text{has}\ (m-1)+\cdots+(m-r)=mr-\frac{1}{2}r(r+1)\qquad V\ \text{has}\ nr-\frac{1}{2}r(r+1)\qquad \Sigma\ \text{has}\ r
```

> <span style="color:#7f8c8d;">对应原书：*$U$ has $(m-1)+\cdots+(m-r)=mr-\frac{1}{2}r(r+1)$ $V$ has $nr-\frac{1}{2}r(r+1)$ $\Sigma$ has $r$*</span>

把三项加起来，原书给出结论：

```math
(mr-\tfrac{1}{2}r(r+1))+(nr-\tfrac{1}{2}r(r+1))+r=(m+n-r)r
```

> <span style="color:#7f8c8d;">对应原书：*The total parameter count for rank $r$ is $(m+n-r)r$.*（原书只写结论，左侧的加法是译文补的，$mr$ 写成了 $m\cdot r$ 的紧凑形式，$\tfrac{1}{2}$ 与原书 $\frac{1}{2}$ 同值。）</span>

### 与 $A=CR$ 对上

原书用 $A=CR$ 做第二次独立核算，并说这是 Section I.1（第 I.1 节）里已经得到的东西：$C$ 的 $r$ 列 taken directly from $A$（直接取自 $A$），所以不作任何归一化；row matrix（行矩阵）$R$ 里含一个 $r\times r$ 的 identity matrix（单位矩阵），原书特意加括号 *not free!*（不是自由的！）。于是 $CR$ 的计数与 $U\Sigma V^{T}$ 的计数在 rank（秩）为 $r$ 时一致：

```math
C\ \text{has}\ mr\ \text{parameters}\qquad R\ \text{has}\ nr-r^{2}\ \text{parameters}\qquad \text{Total}\ (m+n-r)r
```

> <span style="color:#7f8c8d;">对应原书：*$C$ has $mr$ parameters $R$ has $nr-r^{2}$ parameters Total $(m+n-r)r$.*</span>

两条路的差额可以逐项对上：$C$ 比 $U$ 多出 $\frac{1}{2}r(r+1)$ 个参数（$C$ 的列不正交，不必付正交约束）；$R$ 比 $V$ 加上 $\Sigma$ 少 $\frac{1}{2}r(r+1)$ 个（$R$ 里 identity matrix（单位矩阵）钉死 $r^2$ 个位置，比 $V$ 的正交约束 $\frac{1}{2}r(r+1)$ 多钉 $\frac{1}{2}r(r-1)$ 个，再搭上 $\Sigma$ 那 $r$ 个也归 $R$ 出，两者合计 $\frac{1}{2}r(r+1)$）。同一批自由度，两种分解把它分配在不同因子上——这正是本页要读者看见的「same number of parameters（同样的参数个数）」背后的机制，译者注 2 用 $m=5,n=4,r=2$ 的真跑数值把它钉住。

### 本节不配图的说明

这一节不配图，原因是铁律 40 的「什么时候不画」条款刚好覆盖这两页的全部内容：书页 418 是一张 source list（来源清单），条目之间没有几何关系、没有包含关系、没有临界参数，唯一的「结构」是缩进层级；书页 419 是 discrete counting（离散计数），每一条结论都是形如 $\frac{1}{2}n(n-1)$ 的整数恒等式，能画出来的只有「把矩阵画成方格再数格子」这类装饰图——按第一条判据（删除测试）删掉它，没有任何一个等式会变弱；按最后一句判据，图上的每一笔都能被一行公式替代，那就不该画。所以后来者不必重新判断：这里缺图不是遗漏，是判定结果。

---

## 译者注

> <span style="color:#1e8449;">**[note] 为什么「数两边的参数个数」可以当分解的体检，而不能当它的证明**</span>
>
> 这一节的全部动作，是把一个等式 $A=LU$ 的两边各自看成一台「生产 $A$ 的机器」，再数每台机器上有多少个可自由拧的 knob（旋钮）。左边 $A$ 有 $n^2$ 个 entry（元素），每个都能独立取值，所以左边是 $n^2$ 个 free parameter（自由参数）；右边 $L$ 是 unit lower triangular（单位下三角），diagonal（对角线）上 $n$ 个位置被钉死为 $1$，严格下三角有 $\frac{1}{2}n(n-1)$ 个位置，$U$ 是 upper triangular（上三角）含对角共 $\frac{1}{2}n(n+1)$ 个，两者相加恰好 $n^2$。这个视角的名字是 degrees of freedom（自由度）：不问「分解存不存在」，只问「若分解对所有 $A$ 都存在，两边参数化的自由度必须相等」。
>
> 为什么这能当判据？因为它把一个关于 map（映射）的问题换成了一次可机械核对的算术。若右边只有 $n^2-1$ 个自由参数，那么无论怎么对应，它至多覆盖 $n^2$ 维矩阵空间里的一个超曲面，必然漏掉一整维的矩阵——这是一条 necessary condition（必要条件），而必要条件最便宜：算错一个系数，比如把 $\frac{1}{2}n(n-1)$ 写成 $\frac{1}{2}n(n+1)$，两边立刻差出 $n$，一分钟内就能判死。
>
> 但它不是证明，边界有两处。第一处是「个数相等」不等于「映射是 bijection（双射）」。两个各 $n^2$ 维的集合之间完全可以存在一个 rank（秩）更低的 map：在 $2\times2$ 矩阵上取 $A\mapsto(A_{11},A_{12},A_{21},0)$，两边都报 $4$ 个参数，值域却只有 $3$ 维。所以计数相等只排除了「不可能」，没有建立「可能」；存在性与唯一性仍要独立定理：$A=LU$ 靠「所有 leading principal minor（顺序主子式）非零」，$A=QR$ 靠 Gram–Schmidt 的逐列归纳，$S=Q\Lambda Q^{T}$ 靠 spectral theorem（谱定理）。第二处更要命：分解不唯一时，同一批自由度会被重复计数，等式看着成立，账是虚的。
>
> 最干净的例子是 $A=X\Lambda X^{-1}$ 里的 $X$。原书把 $X$ 的 $n^2-n$ 解释成「每个 eigenvector（特征向量）只算 $n-1$ 个，因为 $cx$ 与 $x$ 给出同一方向，可要求最大分量为 $1$」。这一步只处理了 scale（标度）冗余。若 $\Lambda$ 有重特征值，属于同一个 eigenspace（特征空间）的两个特征向量可以任意混合而不改变 $A$：设 $x_1,x_2$ 同属 $\lambda$，把 $X$ 的第 $1$、$2$ 列换成 $x_1\cos\theta+x_2\sin\theta$ 与 $-x_1\sin\theta+x_2\cos\theta$，$X\Lambda X^{-1}$ 一字不变——这是多出来的一个参数 $\theta$，被 $n^2-n$ 重复数了进去。也就是说，对重根情形 $n^2-n$ 高估了 $X$ 的独立参数；而等式仍显示 $n^2=n^2$，是因为 $\Lambda$ 那边又少计了（重根时 $n$ 个对角位置不再独立）。两处误差刚好抵消，这恰好证明「两边相等」是 consistency check（自洽检查），不是「每个因子都数对了」的证明。
>
> 同样的机制你在 6.042J 的 double counting（双重计数）里已经用过：用两种方法数同一个集合，两个表达式必须相等；那里「相等」给出恒等式，却不告诉你两个计数过程是否都无重无漏。这里的参数计数是它的连续版本——两边是同一个矩阵空间 $M_{n\times n}$ 的两种参数化。一句话收束：这个等式能在一分钟内抓出写错的系数、抓出漏掉的约束，却抓不出重根、退化、需要行交换这些真正让分解失败的情形；那些要交给 pivot（主元）与谱定理。再补一句与 6.042J 的 bijection（双射）判据的对照：那里用双射证明两个集合等势，这里连「等势」都只是 necessary condition（必要条件）——计数相等是 bijection 存在的必要条件，却不是它存在的证据。

> <span style="color:#1e8449;">**[note] rank-$r$ 矩阵的 $(m+n-r)r$ 个自由度从哪来：与 $A=CR$ 的账对上，附 $m=5,n=4,r=2$ 的真跑数值**</span>
>
> 一个 $m\times n$ 的矩阵本来有 $mn$ 个 entry（元素），把 rank（秩）压到 $r$ 是一次「减法」：要求所有 $(r+1)\times(r+1)$ 的 minor（子式）为零。这些方程并不独立，它们把 $mn$ 维的矩阵空间切出一个 dimension（维数）为 $(m+n-r)r$ 的子集——一个 algebraic variety（代数簇）。这一条注要弄清这个数为什么长这样，以及为什么 $A=CR$ 与 $A=U\Sigma V^{T}$ 两条路数出同一个数。
>
> 先走 SVD 那条路。$U$ 是 $m\times r$ 且列 orthonormal（标准正交）：第一列落在 $\mathbf{R}^m$ 的 unit sphere（单位球面）上，归一化花掉一个约束，余 $m-1$ 个 free parameter（自由参数）；第二列再付「是 unit vector（单位向量）」与「与第一列 orthogonal（正交）」两个约束，余 $m-2$ 个；如此递降，得 $U$ 有 $(m-1)+(m-2)+\cdots+(m-r)=mr-\frac{1}{2}r(r+1)$ 个。$V$ 同形，把 $m$ 换成 $n$ 得 $nr-\frac{1}{2}r(r+1)$。$\Sigma$ 只有 $r$ 个 diagonal（对角）元。三项相加就是 $(m+n)r-r(r+1)+r=(m+n-r)r$。
>
> 再走 $A=CR$ 那条路。$C$ 的 $r$ 列直接从 $A$ 里取出，没有任何归一化或正交约束，所以 $mr$ 个 entry（元素）全部自由。$R$ 是 $r\times n$，它含一个 $r\times r$ 的 identity matrix（单位矩阵）——就是 pivot column（主元列）上那几列坐标，这 $r^2$ 个位置被钉死成 $\delta_{ij}$，不能动，剩 $nr-r^2$。合计 $mr+nr-r^2=(m+n-r)r$。两条路的差额值得逐项看清：$C$ 比 $U$ 多出 $\frac{1}{2}r(r+1)$（不正交就不用付那批正交约束），$R$ 比 $V$ 加 $\Sigma$ 少 $\frac{1}{2}r(r+1)$（单位矩阵钉死 $r^2$ 个，比正交约束的 $\frac{1}{2}r(r+1)$ 多钉 $\frac{1}{2}r(r-1)$，再搭上 $\Sigma$ 的 $r$ 个也归 $R$ 出，两者合计 $\frac{1}{2}r(r+1)$）。同一批自由度，$CR$ 把它堆在「方向可以任意斜」的 $C$ 上，$U\Sigma V^{T}$ 把它摊在「方向必须正交」的 $U,V$ 上。
>
> 顺便交代一个容易混的点：$U$ 的列可以整体变号——$u_k\to-u_k$ 与 $v_k\to-v_k$ 同时变号时 $U\Sigma V^{T}$ 一字不变，这是离散的两点对称，不贡献维数，所以 $\frac{1}{2}r(r+1)$ 的扣法里没有它。而注 1 讲的 $X$ 的 $cx$ 是一条连续的直线，那 $n$ 个自由度必须实扣。同样是「分解不唯一」，连续对称要扣维数、离散对称不扣维数，对参数计数的影响完全不同。再回头看 $(m-r)(n-r)$ 这个余维数：它数的是「$A$ 的 $m-r$ 个 left nullspace（左零空间）方向与 $n-r$ 个 nullspace（零空间）方向之间不许有耦合」这件事——任何一个耦合项不为零，rank（秩）就超过 $r$，所以每一对方向贡献一个 independent constraint（独立约束）。
>
> 还有一条不数矩阵、直接数维数的走法：$A$ 只有 $r$ 个 independent（独立）的列方向，其余 $m-r$ 个方向落在 left nullspace（左零空间）里；$A^T$ 那边同理有 $n-r$ 个方向落在 nullspace（零空间）里。把 $mn$ 减去这 $(m-r)(n-r)$ 个「必须为零的耦合」，得 $mn-(m-r)(n-r)=(m+n-r)r$。这一步就是 18.06 的 rank-nullity（秩-零化度）$n=\dim C(A)+\dim N(A)$ 在矩阵空间里的一次重演：$r$ 是 column space（列空间）的维数，$m-r$ 是左零空间的维数，$n-r$ 是零空间的维数。
>
> 把 $m=5,n=4,r=2$ 代进三个式子，下面是真跑输出（脚本 `verify_p418_419.py`，NumPy）：
>
> ```text
> == (m+n-r)r = 14
> SVD side: U 7  V 5  Sigma 2  sum 14
> CR side : C 10  R 4  sum 14
> as formula (m+n)r - r^2 = 14
> rank(A0) = 2
> num 3x3 minors = 40
> singular values of 40x20 minor-Jacobian (top 10): [4.5 4.5 4.5 4.5 4.5 4.5 0.  0.  0.  0. ]
> numerical rank = 6  (expected (m-r)(n-r) = 6 )
> dim of rank-r variety = 14  vs (m+n-r)r = 14
> ```
>
> 读法：$20$ 个 entry（元素）的自由度被 $40$ 个 $3\times3$ minor（个数为 $C(5,3)\times C(4,3)=10\times4$）削掉 $6$ 维，余 $14$；那个 $6$ 就是 $(m-r)(n-r)=3\times2$，正是左零空间与零空间两块。SVD 侧的 $7+5+2$、$CR$ 侧的 $10+4$，两条独立的路都落到 $14$。这个维数在 $A$ 的每一点上都一样，只要那一点的 rank（秩）恰为 $r$；rank（秩）一旦掉落，集合就跳到更低的那一层——所以数参数时必须把「rank（秩）恰为 $r$」钉死，否则数的是另一个集合的维数。
>
> 最后把它挂回本仓。$A=CR$ 的精确陈述与证明在 `Strang_LaLFD_part001_p001-050.md` 的 `### The Factorization $A=CR$（分解 $A=CR$）` 一节（该文件 line 386 起），那里 $R$ 被钉成删零行的 rref（行简化阶梯形），pivot column（主元列）上组成 $I_r$——与本页「$R$ 含 identity matrix（单位矩阵），不是自由的」是同一句话；同文件 line 430 的译者注把 $A=CR$ 定位成「定义 rank 的那一层」，本页的 $(m+n-r)r$ 正是给这一层补上它的维数。18.06 的对应位置是四个基本子空间与 rank-nullity（秩-零化度）那一讲：$r$、$m-r$、$n-r$ 这三个数在四个 subspace（子空间）上被数了两遍，本页只是把它们相乘再移项。
