# Linear Algebra and Learning from Data（MIT 18.065）

Gilbert Strang, *Linear Algebra and Learning from Data*, Wellesley-Cambridge Press, 2019；配套 MIT 18.065 *Matrix Methods in Data Analysis, Signal Processing, and Machine Learning*（MIT OpenCourseWare, Spring 2018）。

本仓库是这本书的**中英双语逐句译本**：正文译文、习题课详解、课堂视频字幕三部分。中文为主体，英文术语行内保留，公式保持 LaTeX 原样；英文原文不整句复现（版权原因），原书英文电子版不在仓库内。

## 目录结构

| 目录 | 里面是什么 | 文件数 |
| --- | --- | --- |
| `01-教材/` | 正文双语译文 `.md`（正文 9 个 + p418–419 附录 1 个）与对应的排版渲染 PDF | 10 md + 4 pdf |
| `04-题目/作业/` | MIT OCW 官方 Problem Set 原题 PDF | 6 pdf |
| `04-题目/题解/` | 习题课双语详解（题面 + 推导 + 答案），`.md` | 33 md |
| `视频/` | 课堂视频字幕，中文译文 `.zh.srt` 与部分原始 `.srt` | 38 srt |
| `03-已处理文件/术语核查/` | 术语英汉对照核查表 `terms_z01.md` | 1 md |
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
| `Strang_LaLFD_p418-419_appendix.md` | p418–419 | 270 | 0 |

合计 10 个 md、22,835 行、93 张内嵌图；图全部 base64 内嵌在 md 里，仓库没有外部图片目录。

覆盖范围由文件名给出：`part001`–`part005` 是 p1–250 的 50 页切片，其后 4 个文件依次覆盖 p251–264、p264–322、p322–371、p370–417（相邻切片在 p264 与 p370–371 处有重叠页）。原书 434 页，译文覆盖 p1–419（含 p418–419 附录）；p420 及以后（索引等）未收录译文。

排版 PDF 共 4 个，都是 md 的渲染物（不是原书扫描）：`part001`、`part002`、`part004` 各一份 `*_bilingual_render.pdf`，另有 part002 的自动排版稿 `Strang_LaLFD_part002_p051-100-auto.pdf`。

## 习题课详解（`04-题目/`）

三块材料同属一门课，配合使用：

- `04-题目/作业/` — MIT OCW 官方 Problem Set 原题 PDF 6 份（PS I.1、I.2、I.5、I.6、I.7、I.8），对应 Lecture 1–6。
- `04-题目/题解/` — 33 篇双语详解，命名 `18.065_PS_<分册>_Lecture<N>.md`，覆盖 Lecture 1–27、30–35（Lecture 28、29 缺）。每篇自带题面、逐步推导与结论，答案与教材官方 Instructor's Manual 交叉核验；因此只有 Lecture 1–6 在 `作业/` 里有独立原题 PDF，其余讲次的题面直接内联在题解中。题解只有 `.md`，没有 PDF 排版稿。
- `视频/` — 课堂讲授的字幕转写，为同一主题提供概念背景。视频编号 Lec37–Lec58（22 讲）与题解编号 Lecture 1–35 是两套编号、并不对齐，对照时看文件名里的章节号（如 `Lec40-5.5-特征值与特征向量` 对应 §5.5）。

## 视频字幕（`视频/`）

38 个 `.srt`，覆盖 Lec37–Lec58 共 22 讲：每讲都有一份中文译文 `.zh.srt`；Lec37–46、53–58 另有原始英文字幕 `.srt`；Lec47–52 只有 `.zh.srt`。

## 术语核查（`03-已处理文件/术语核查/`）

`terms_z01.md` 是全书术语的英汉对照与用法核查表，译文里术语的中文取词以它为准。

## 翻译体例

- 中文句子为主体，英文术语行内嵌入，格式固定为 `English（中文）`；**术语每次出现都带括号**，不做「首次出现才标注」的省略。
- 公式环境（行内 `$...$`、块级 `$$...$$` 与 `math` 代码块）保持英文与 LaTeX 原样，不翻译符号。
- 英文原文不整句复现，只保留术语与公式。
- 插图一律 base64 内嵌（`![](data:image/png;base64,...)`），单个 md 自包含，不依赖外部图片目录。

## 说明与版权

- 全部内容为个人学习整理的双语笔记，非官方发布物。
- 教材版权归 Gilbert Strang 与 Wellesley-Cambridge Press；视频字幕来自 MIT OpenCourseWare，按 Creative Commons 许可分发。需要原文请购买正版。
- 仓库只收录译文、题解与字幕，不收录原书 PDF 与视频文件。
