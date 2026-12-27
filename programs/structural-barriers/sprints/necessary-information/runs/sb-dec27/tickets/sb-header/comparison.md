# Which steps need a common report?

## A fixed partition

Fix the first map in the [model](endpoint.md). Make one partial binary row for every pair of a nonempty first class $F$ and an observer value $y$. Its specified columns are the questions $z$ allowed by $`Q(y,z)`$ and admitted by some supplier in $F$. Enter $`D_1(y,z)`$ there. Two rows conflict when they disagree at a column specified in both.

The number of different reports required is the chromatic number of this single graph. One report cannot cover a conflict. In the other direction, all rows of any one color agree wherever they overlap, so their union extends to one total answer vector. The public decoder can use that vector. If we give the reader the first message for free, the same reasoning applies separately to each class. The number required in that different model is the maximum of the individual chromatic numbers.

This is the usual argument with partial functions. Compare [Alon, Hanneke, Holzman and Moran, full version v2, Lemma 32, PDF p. 28](https://arxiv.org/pdf/2107.08444v2#page=28) and the [FOCS publication](https://doi.org/10.1109/FOCS52979.2021.00070). They extract a coloring from any disambiguation of a graph-derived partial class. For the related single-instance source recovery argument see [Alon, Graph Powers, Section 3, p. 5](https://web.math.princeton.edu/~nalon/PDFS/cap2.pdf#page=5). Here the reader needs only the requested value. Merely sharing a permitted question creates no conflict if the values agree.

[Cheung, Hatami, Hatami and Hosseini, ICALP 2023, Theorem 6, p. 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.42/LIPIcs.ICALP.2023.42.pdf#page=3) bound the dimensions of disambiguations from below even for small Littlestone dimension. The [Ramsey follow-up](https://arxiv.org/abs/2609.16359) addresses forced patterns in completions. The optimization here changes the partial rows by choosing the first partition, and prices the **number** of complete rows sufficient under that choice. The [pair example](pairs.md) forces a clique after every first map. Its crossing questions disappear from the comparison if we separate the graphs first. The [ordinary table calculations](../sb-array/result.md) instead use a single symbol on the reader side. A pair can meet two different projections at different symbols.

## Changing the partition

[Fabiański, Pilipczuk, Siebertz and Toruńczyk, STACS 2019, Section 2, p. 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.27/LIPIcs.STACS.2019.27.pdf#page=4) define the semi-ladder index. Complement the supplier relation and reverse both sequences to obtain the [triangular parameter](endpoint.md). That identification and the [previous local progress inequality](../sb-triangular/upper.md) are inputs. The extension here uses a different order of operations. Record sets of questions admitting cheap reports for all suppliers, charge them by a single increasing list, then split on the residue where every large supplier set passes the test. This avoids sending a leaf identifier. The [format obstruction](limits.md) quantifies the cost of restricting how much of a report the supplier can change.

## The previous lower bound beyond the former budget range

In the same exact model, for every integer $`p\ge0`$,

```math
W(R,b,p)\ge\max\left\{b,\frac{b^2R}{65536(p+b)}\right\}. \qquad (1)
```

The [one-word example](endpoint.md) gives $b$. For $`R\lt1089`$ or $`b\lt512`$, the [ordinary row proof](../sb-triangular/controls.md#ordinary-indexing) works unchanged at all budgets. It uses $`p+1`$ rows if $`p+1\le R`$ and otherwise uses one word. Its bound $`bR/(4(p+1))`$ is sufficient for $`b\lt512`$, and $b$ is sufficient for small $R$.

For the other parameters, the [tagged proof at the assigned revision](https://github.com/amcnamara/research-complexity/blob/f5eb9646ebb56e8d87825124c066cc4cdab93c94/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-triangular/lower.md) uses $`p\le b\sqrt R`$ to certify $`t=\lfloor32p/b\rfloor+1\le R`$. If $`t\le R`$ directly, then $`D=\lfloor R/t\rfloor\ge R/(2t)`$ and $`D\ge1`$. Its construction, inequalities (2) through (5), and final class count use just these facts, $`t\gt32p/b`$ and $`t\le32(p+b)/b`$ about the size of the row parameters. If $`t\gt R`$, then $`32p/b\ge R`$ and $b$ alone implies (1). This extension is a deduction from the earlier proof. Its same-class lower witnesses also work if the reader receives the first message.

## Separate comparison with a free first message at the reader

Write $`W_{\rm seen}`$ for the worst optimum with this extra input. In the binary case, for $`1\le p\le R`$,

```math
W_{\rm seen}(R,1,p)=O\big(R/p+\log\log(R+2)\big).
```

Use (1) of [the new upper proof](peeling.md#the-local-test) at the **same** $`h=\lceil R/p\rceil`$ throughout, including small ranks. Split as long as possible on the entire question set. The potential $`2^{m/h}`$ bounds the number of leaves at the root by $`2^p`$. At each leaf, apply the [binary calculation](peeling.md#one-separate-bit) to its incident questions as a single set with $J=h$. All the calculation needs is failure of the split test and the local first-incidence blocks. Its list now depends on the leaf, available to both observer and reader. This gives the claimed bound with fixed padding. Ordinary indexing gives the matching $`\Theta(R^{1/4})`$ at $`p=\lfloor R^{3/4}\rfloor`$. The extra input is essential to this particular argument. There may be exponentially many different lists.

## Search scope

On 27 December 2026 UTC the shared semantic and lexical searches covered the program records and paper index using private and common decoders, zero error, side information, graph coloring, semi-ladders and partial concept disambiguation. The offline discovery sources reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 with metadata through 25 December and July Crossref links. I inspected the primary statements linked above and checked recent related records. [Communication Complexity of Universal Features](https://arxiv.org/abs/2610.27402) studies prediction under a distribution from an encoding formed before the task is specified. It does not supply the second exact private report used here.

The local citation and reference counts were 81 and 69 for arXiv:2107.08444, seven and eleven for arXiv:2303.17578, and 30 and zero for arXiv:1811.06799. The corresponding FOCS, ICALP and STACS proceedings identifiers did not resolve to local S2AG records. I used the full preprint for Lemma 32 and the published versions for the other two locators. Older citations, alternate editions, recent preprints and other terminology remain incompletely covered. No priority finding follows from this search.
