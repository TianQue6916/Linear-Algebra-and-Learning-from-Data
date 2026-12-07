# Linear Algebra and Learning from Data（MIT 18.065）

Gilbert Strang, *Linear Algebra and Learning from Data*, Wellesley-Cambridge Press, 2019；配套 MIT 18.065 *Matrix Methods in Data Analysis, Signal Processing, and Machine Learning*（MIT OpenCourseWare, Spring 2018）。

本仓库是这本书的**中英双语逐句译本**：正文译文、习题课详解、课堂视频字幕三部分。中文为主体，英文术语行内保留，公式保持 LaTeX 原样；英文原文不整句复现（版权原因）。

另附**教材原版 PDF**（`01-教材/Strang_LaLFD_教材原版_600dpi_A4_448页.pdf`）：原书 600 dpi 扫描重排版心到 A4，与译文 md 的页码一一对齐，用于对照原文与定位。**仅供个人学习，请勿再分发**；需要正式使用请购买正版。

## 目录结构

| 目录 | 里面是什么 | 文件数 |
| --- | --- | --- |
| `01-教材/` | 正文双语译文 `.md`（正文 9 个 + p418–419 附录 1 个）、排版渲染 PDF，以及教材原版扫描 PDF | 10 md + 4 pdf + 1 原版 pdf |
| `04-题目/作业/` | MIT OCW 官方 Problem Set 原题 PDF | 6 pdf |
| `04-题目/题解/` | 习题课双语详解（题面 + 推导 + 答案），`.md` | 33 md |
| `视频/` | 课堂视频字幕，中文译文 `.zh.srt` 与部分原始 `.srt` | 38 srt |
| `03-已处理文件/术语核查/` | 局部术语核查表 `terms_z01.md` | 1 md |
| `_superseded/` | 历史版本归档：一篇旧译注 `V.3_Moments_Cumulants_双语译注.md` | 1 md |

仓库根另有 `README.md`（本文件）、`llms.txt`（给 LLM 的纯文本索引）、`LICENSE`、`NOTICE`、`.gitattributes`、`.gitignore`。

## 正文译文（`01-教材/`）

| 文件名 | 覆盖书页 | 行数 | 内嵌图数 |
| --- | --- | --- | --- |
| `Strang_LaLFD_part001_p001-050.md` | p1–50 | 1558 | 8 |
| `Strang_LaLFD_part002_p051-100.md` | p51–100 | 3393 | 12 |
| `Strang_LaLFD_part003_p101-150.md` | p101–150 | 4283 | 7 |
| `Strang_LaLFD_part004_p151-200.md` | p151–200 | 3743 | 4 |
| `Strang_LaLFD_part005_p201-250.md` | p201–250 | 2529 | 15 |
| `Strang_LaLFD_p251-264.md` | p251–264 | 656 | 9 |
| `Strang_LaLFD_p264-322.md` | p264–322 | 2853 | 9 |
| `Strang_LaLFD_p322-371.md` | p322–371 | 1961 | 18 |
| `Strang_LaLFD_p370-417.md` | p370–417 | 1589 | 11 |
| `Strang_LaLFD_p418-419_appendix.md` | p418–419 | 278 | 0 |

合计 10 个 md、22,843 行、93 张内嵌图；图全部 base64 内嵌在 md 里，仓库没有外部图片目录。

覆盖范围由文件名给出：`part001`–`part005` 是 p1–250 的 50 页切片，其后 4 个文件依次覆盖 p251–264、p264–322、p322–371、p370–417（相邻切片在 p264 与 p370–371 处有重叠页）。原书 434 页，译文覆盖 p1–419（含 p418–419 附录）。p420–432 是 Index of Authors / Index / Index of Symbols，属检索工具，译成中文会破坏检索顺序，故不译。

排版 PDF 共 4 个，都是 md 的渲染物（不是原书扫描）：`part001`、`part002`、`part004` 各一份 `*_bilingual_render.pdf`，另有 part002 的 `Strang_LaLFD_part002_p051-100-auto.pdf` —— 后者是 2026-11 由 `md2pdf-norm.md` 重排的版本（163 页；旧的 `_bilingual_render.pdf` 147 页），两版正文文字约 98% 重合，属同一译文的两代排版，两版都保留。

## 习题课详解（`04-题目/`）

三块材料同属一门课，配合使用：

- `04-题目/作业/` — MIT OCW 官方 Problem Set 原题 PDF 6 份（PS I.1、I.2、I.5、I.6、I.7、I.8），对应 Lecture 1–6。
- `04-题目/题解/` — 33 篇双语详解，命名 `18.065_PS_<分册>_Lecture<N>.md`，覆盖 Lecture 1–27、30–35。每篇自带题面、逐步推导与结论，答案与教材官方 Instructor's Manual 交叉核验；因此只有 Lecture 1–6 在 `作业/` 里有独立原题 PDF，其余讲次的题面直接内联在题解中。题解只有 `.md`，没有 PDF 排版稿。
- **Lecture 28、29 没有题解，不是漏译**：这两讲是课程进行中的 lab session（对应教材 §VII.2 卷积神经网络），MIT 当时没有录像；OCW 课程表对 Lecture 29 标 "No Video Recorded / No Problems Assigned" —— 这两讲本来就没有配套题目。
- `视频/` — 课堂讲授的字幕转写，为同一主题提供概念背景；编号对照见下一节。

## 视频字幕（`视频/`）

38 个 `.srt`，覆盖 Lec37–Lec58 共 22 讲：每讲都有一份中文译文 `.zh.srt`；Lec37–46、53–58 另有原始英文字幕 `.srt`；Lec47–Lec52 只有 `.zh.srt`。

视频编号与课程 Lecture 是两套：**Lec37–Lec58 ↔ Lecture 1–22**（`Lecture = Lec − 36`），按标题逐条与 OCW 课程表对照（22 条全部唯一匹配）。文件名第二段（`2.2` … `23.23`）是该视频合集的章节号，恒等于 `Lecture + 1`。

| 视频文件（`.zh.srt` / `.srt` 共用前缀） | Lecture | 对应题解 |
| --- | --- | --- |
| `Lec37-2.2-A的列向量空间` | 1 | `18.065_PS_I.1_Lecture1.md` |
| `Lec38-3.3-乘法和因式分解矩阵` | 2 | `18.065_PS_I.2_Lecture2.md` |
| `Lec39-4.4-Q中的正交列` | 3 | `18.065_PS_I.5_Lecture3.md` |
| `Lec40-5.5-特征值与特征向量` | 4 | `18.065_PS_I.6_Lecture4.md` |
| `Lec41-6.6-正定矩阵和半定矩阵` | 5 | `18.065_PS_I.7_Lecture5.md` |
| `Lec42-7.7-奇异值分解` | 6 | `18.065_PS_I.8_Lecture6.md` |
| `Lec43-8.8-最接近A的秩为k的矩阵` | 7 | `18.065_PS_I.9_Lecture7.md` |
| `Lec44-9.9-向量和矩阵的范数` | 8 | `18.065_PS_I.11_Lecture8.md` |
| `Lec45-10.10-四种方法来解决最小二乘问题` | 9 | `18.065_PS_II.2_Lecture9.md` |
| `Lec46-11.11-Ax=b困难的研究` | 10 | `18.065_PS_Intro-Ch2_Lecture10.md` |
| `Lec47-12.12-在Ax=b的条件下最小化_x_` | 11 | `18.065_PS_I.11_Lecture11.md` |
| `Lec48-13.13-计算特征值和奇异值` | 12 | `18.065_PS_II.1_Lecture12.md` |
| `Lec49-14.14-随机矩阵乘法` | 13 | `18.065_PS_II.4_Lecture13.md` |
| `Lec50-15.15-A和它的逆的低秩变化` | 14 | `18.065_PS_III.1_Lecture14.md` |
| `Lec51-16.16-矩阵A` | 15 | `18.065_PS_III.1-III.2_Lecture15.md` |
| `Lec52-17.17-逆和奇异值的导数` | 16 | `18.065_PS_III.1-III.2_Lecture16.md` |
| `Lec53-18.18-快速下降奇异值` | 17 | `18.065_PS_III.3_Lecture17.md` |
| `Lec54-19.19-SVD、LU、QR、鞍点的计数参数` | 18 | `18.065_PS_III.2_Lecture18.md` |
| `Lec55-20.20-鞍点继续，Maxmin原则` | 19 | `18.065_PS_III.2-V.1_Lecture19.md` |
| `Lec56-21.21-定义和不等` | 20 | `18.065_PS_V.1_Lecture20.md` |
| `Lec57-22.22-逐步最小化一个函数` | 21 | `18.065_PS_VI.1-VI.4_Lecture21.md` |
| `Lec58-23.23-梯度下降` | 22 | `18.065_PS_VI.4_Lecture22.md` |

第 23 讲及以后没有视频（Lec59 起不存在），对应内容只有题解。

## 术语核查（`03-已处理文件/术语核查/`）

`terms_z01.md` 是 2026-11-23 回收的**局部**术语核查（book page 151–177 / 书页 147–174，共 30 条：❌ 18、⚠️ 9、✅ 3），不是全书术语表。表中 18 条 ❌ 的修正**尚未回填正文**——例如 `part004:312` 仍写 `length-squared（长度平方）`，`CUR decomposition（CUR 分解）` 在全部译文里 0 次出现。待统一修复。

## 翻译体例

- 中文句子为主体，英文术语行内嵌入，格式固定为 `English（中文）`；**术语每次出现都带括号**，不做「首次出现才标注」的省略。
- 公式环境（行内 `$...$`、块级 `$$...$$` 与 `math` 代码块）保持英文与 LaTeX 原样，不翻译符号。
- 英文原文不整句复现，只保留术语与公式。
- 插图一律 base64 内嵌（`![](data:image/png;base64,...)`），单个 md 自包含，不依赖外部图片目录。

## 说明与版权

- 全部内容为个人学习整理的双语笔记，非官方发布物。
- 教材版权归 Gilbert Strang 与 Wellesley-Cambridge Press；视频字幕来自 MIT OpenCourseWare，按 Creative Commons 许可分发。需要原文请购买正版。
- 仓库收录译文、题解与字幕，外加一份教材原版扫描 PDF（`01-教材/Strang_LaLFD_教材原版_600dpi_A4_448页.pdf`）供对照页码与定位原文；视频文件不收录。
- **原版 PDF 的版权归 Gilbert Strang 与 Wellesley-Cambridge Press 所有**，仓库收录它不构成任何授权；如权利人要求，会立即移除。
