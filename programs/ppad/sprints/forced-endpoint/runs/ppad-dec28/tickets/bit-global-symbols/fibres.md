# Counting full lines without fixing the ambient dimension

**Result.** On the [cycle family](lines.md#removing-the-graph-and-the-tests), for three symbols and $`k=\max(0,r-p)`$ at most nine, the optimum $`v+\ell`$ with $p$ adaptive global calls is exactly $`C_3(k)`$. At ten it lies between $`\min(C_3(10),102)`$ and $`C_3(10)\le104`$. The argument proves equality of two costs through nine without assigning a numerical optimum to every ordinary covering problem.

## The count with a strict shortfall

Use [the fixed-witness reduction](capacity.md#a-necessary-covering-by-lists). For a list $P$ of length $m$, write $`s=|X(P)|`$ for the number of witness words whose entire boxes are covered. The question here is whether $`s\ge n^k`$ is possible under the hypothesis $`m\lt C_n(k)`$. For each $k\ge1$ compute bounds on $s$ inductively on $m$ **under this hypothesis**. It automatically passes to shorter lists. The bounds for $m=0,1$ are zero and one.

Strip constant coordinates, leaving $d$ varying coordinates. If $d\le k$ then

```math
s\le n^k-(n-1)^k.
```

For $d=k$ some index is uncovered, ruling out every word in its box. For $d\lt k$ even $`n^{k-1}`$ obeys this bound.

Otherwise choose a word uniformly from $X(P)$, assuming $s\gt0$. For any coordinate the nonempty fibres of $X(P)$, with all other coordinates fixed, have size either one or $n$. If two different entries work, any index avoiding a third proposed entry also avoids one of those two, so its membership in the covered union is already guaranteed.

Let $`f_i`$ be the fraction of the $s$ words on full fibres along coordinate $i$. The conditional entropy of digit $i$ given all others, in base $n$, is exactly $`f_i`$. The chain rule and the fact that conditioning on more digits can only decrease entropy give $`\sum_i f_i\le\log_n s`$. Equivalently one can expose the digits in a fixed order. Each distribution conditioned on an initial segment is an average of distributions conditioned on all other digits, so concavity of entropy gives the inequality. Thus some varying position has

```math
f_i\le\frac{\log_n s}{k+1}.
```

Take the split at **that** position. For every digit appearing there, discard its rows and project the remaining rows. Bound the witness counts of those shorter lists by the inductive bounds, arranged in increasing order $`b_1,\ldots,b_t`$, with $t\ge2$. The raw bound $`R=(n-1)b_1+b_2`$ holds by the [section formula](capacity.md#counting-in-any-dimension), using the two smallest bounds even if their ordering differs from the multiplicity order. With $`q=n^k`$ we may bound $`f_i`$ above by the rational number

```math
u=\min\left(1,\frac{k+\max(0,R-q)/q}{k+1}\right).
```

For $s\le q$ this is immediate. For $s\gt q$ use $`\ln(s/q)\le s/q-1`$ and $`\ln n\ge1`$.

Among any $j$ projected sets, a full fibre contributes one point to each. A singleton contributes one to at least $j-1$ of them, since only deletion of its own digit could lose its point. There are $`s f_i/n`$ full fibres and $`s(1-f_i)`$ singleton fibres. Consequently for every $`2\le j\le t`$,

```math
\sum_{h=1}^j b_h
\ \ge\ s\left(\frac{j}{n}f_i+(j-1)(1-f_i)\right)
\ \ge\ s\left(\frac{j}{n}u+(j-1)(1-u)\right).
```

For each partition of $m$ into $t$ positive digit counts, take the smallest of $R$ and the integer upper bounds from these inequalities. Maximize over all partitions and the low-dimensional case. One may also keep $R$ in that case because the section formula applies to every varying coordinate. The all-constant case contributes at most one. This is the recurrence in [fibres.py](fibres.py). Its indexing counts rows with multiplicity, so no monotonicity assumption on the new bounds is needed.

## A small refinement for three symbols

A four-row list in any dimension has at most eleven witnesses. To see this, suppose it had more. By the [raw recurrence](capacity.md#counting-in-any-dimension), a varying coordinate with digit frequencies $`(3,1,0)`$ gives at most eleven, and $`(2,2,0)`$ gives at most nine. Thus any varying coordinate has frequencies $`(2,1,1)`$. The two projected lists discarding the respective singletons have three rows each. Both must have more than five witnesses, since two sections are bounded by three from the double deletion and the last is bounded by both triple lists.

For a three-row list with more than five witnesses, each varying column has three distinct digits. This again follows by the raw recurrence. The [distinct-coordinate assignment argument](capacity.md#four-symbols-and-the-first-loose-count) then gives exactly two varying positions. More explicitly, with three or more such positions any word other than the rows and agreeing with the constant columns differs from each row somewhere. For any two rows the union of their differing positions includes all varying columns. Assign distinct positions to the rows by Hall's condition to meet all three while avoiding the word. One varying position alone would allow at most three witnesses.

The two projected triples share two rows, hence their varying positions coincide and their constants agree. Including the split coordinate leaves just three varying positions for the original four rows. On the ternary cube the largest count for four different rows is eleven, verified by the direct subset check in `small_ternary`. Fewer distinct rows give at most nine. This contradiction proves the refinement. The direct check has $`\binom{27}{4}=17550`$ cases.

## Certificates

From this directory run `python3 -B fibres.py`. The script uses integer arithmetic for the entropy bounds and explicitly checks the covering property of the upper examples on every index.

| $k$ | Verified ordinary cover size | Largest short list length checked | Maximum bound through that length | Required $`3^k`$ |
|---|---|---|---|---|
| 7 | 29 | 28 | 2065 | 2187 |
| 8 | 44 | 43 | 6327 | 6561 |
| 9 | 68 | 67 | 19462 | 19683 |
| 10 | 104 | 101 | 58835 | 59049 |

For each of the first three rows, any list strictly shorter than the ordinary minimum is within the tested range and cannot give the required count. The [earlier bounds](capacity.md) cover $`0\le k\le6`$. At $k=10$ the bound at 102 is 59483. This is a gap in the estimate. It supplies no tree beating the ordinary cover cost.

The upper examples extend small graphs by one or two vertices and use the graph construction of Kuang and Wang, [v1, equation (3) and Lemma 2.2](https://arxiv.org/pdf/2608.13252v1#page=3). The graph masks in `fibres.py` specify the examples completely. For comparison, Adriaensen et al., [v1, p. 4](https://arxiv.org/pdf/2602.01080v1#page=4), report intervals with upper endpoints 30 and 54 for lengths seven and eight. The same ordinary covering problem was studied earlier as the inverse football pool problem. Brink, [2011, Theorem 4](https://cs.uwaterloo.ca/journals/JIS/VOL14/Brink/brink3.pdf#page=3), reports the exact values 29 and 44. Kolev and Baicheva, [2013, Theorem 1 and conclusion](https://www.moi.math.bas.bg/oc2013/a21.pdf#page=6), report 68 at nine. Thus these ordinary upper bounds are already known. The fixed-witness argument proves equality of the adaptive and ordinary costs without needing their numerical lower bounds. The entropy argument and projection refinement are by hand and the finite inequalities are computational. There is no assumption that each adaptive path uses the same actual witness.
