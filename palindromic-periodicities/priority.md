# 查新记录：回文周期词的渐近计数

**结论（2026-12-01）：** 在下列可检索来源中未发现与本笔记相同的全体线性词奇偶渐近式，也未发现可直接代入得到它的跨周期交集求和定理。这不是全球首证声明。最应交由领域作者复核的是[证明 §2–3](asymptotic-count.md)：所有不同「周期长度、切点」对的总碰撞数是否已有等价估计。

| 一手来源 | 已有结果与本题的区别 |
|---|---|
| [Fici、Shallit、Simpson，CPM 2025，§7](https://doi.org/10.4230/LIPIcs.CPM.2025.11) | 明确提出长度为 $n$ 的二元回文周期词有多少这一渐近问题，并给出小规模计数和来自回文子类的下界。[2024 预印本](https://arxiv.org/abs/2407.10564)是同项工作。题目和对象不是本笔记首创。 |
| [Kemp，Discrete Mathematics，1982](https://doi.org/10.1016/0012-365X%2882%2990123-6)；[Guo、Shallit、Shur，§3](https://arxiv.org/html/1503.09112v1) | 对象是**整词**可分成两个回文的语言。用本文符号，这是固定 $m=n$、对切点去重的子类；不能直接把各个 $m$ 的词数相加，因为同一长度 $n$ 的周期前缀可能出现多次。 |
| [Simpson，Australasian Journal of Combinatorics 92 (2025), 450–462](https://ajc.maths.uq.edu.au/pdf/92/ajc_v92_p450.pdf) | 已研究两个回文周期表示的相互作用，包括 Fine–Wilf 型周期结论。不能声称首先使用双见证或反射对称性；本文需要的是对包括接近 $n$ 的长周期在内的所有长度与切点求和后的数量界。 |
| [OEIS A374495](https://oeis.org/A374495/internal) | 收录的定义、有限项、已有构造枚举程序与本题一致；不能把这些当作本笔记的原创贡献。条目未列奇偶渐近式。 |
| [Hamoud，2026](https://arxiv.org/abs/2611.20221)；[Amarilli 等，STACS 2026](https://doi.org/10.4230/LIPIcs.STACS.2026.5) | 前者数一个给定标准 Sturmian 词的回文前缀；后者研究独立位置概率模型中的语言成员问题。与数整个字母表上全部长度 $n$ 的回文周期词不同。 |

**检索边界。** 以论文题名、作者、序列号 `A374495` 查找直接后继工作，并组合 `palindromic periodicities`、`symmetric word-period`、`palindrome pairs`、`overlapping palindromes`、`palindromic prefix and suffix` 与 `counting`、`enumeration`、`asymptotic` 进行异名检索。分别检查[会议版](https://api.semanticscholar.org/graph/v1/paper/DOI:10.4230/LIPIcs.CPM.2025.11/citations?fields=title,url,year)和[预印本](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2407.10564/citations?fields=title,url,year)的前向引文入口，以及原论文列出的相邻文献。不同版本引文不全合并；未覆盖私人流通稿、尚未收录的稿件或所有其他术语。GitHub 上的公开时间记录的是这份稿件的版本，不证明学术优先权。
