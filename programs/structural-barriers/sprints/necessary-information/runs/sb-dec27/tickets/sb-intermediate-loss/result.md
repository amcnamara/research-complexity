# A growing error allowance still costs almost the whole table

**REUSE · author candidate.** Allowing $`m^2`$ wrong rows per batch gives **no fixed fractional saving** on the specified regular lift. For every diverging degree cap, on every sufficiently large $h$, the optimal report has length between $`h-O(h\log m/m)`$ and $h$ bits. At any fixed report rate below one, average success tends to zero for a uniform permutation, table and nonsingleton request drawn independently of each other and of the public tape. This stronger conclusion holds for any integer allowance $`0\le b=o(e^m)`$.

The [proof](proof.md) counts how often a row occurs among requests disputing one table index. It applies to every supplier map and report code, even granting the reader the entire word in the lower bound. It uses the existing [family and lift selection](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md) without a new draw or any strengthening of the construction.

## Same inputs and timing across allowances

For cap $`s(h)`$ take $m$ largest with $`n=2^{m^3}\le s(h)`$ and $`n^8\le h`$. There are $h$ rows, every singleton and $h$ distinct slots of size and row degree $`D=\sum_{\ell=0}^{m^2}\binom{m^3}{\ell}`$, with no repeated pair. The supplier privately sends $h$ bits about $`x\in[h]^h`$ before demand. The observer sees the private message, slot or singleton, and binary table of length $h$. The reader sees the request, addressed entries and one fixed-length report, including control. On each fixed input, all late answers on one shared public draw must meet the row allowance with probability at least $2/3$. Count mistakes by row including repetitions. Singletons allow none. All maps can be redesigned with free computation and descriptions.

| Mistakes allowed on a slot | Optimal report length | Source |
| --- | --- | --- |
| Zero | $`h-o(h)`$ | [Simultaneous success](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md) |
| One, or any $`1\le b=o(m)`$ | $`h-o(h)`$ | [Common avoided group](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-miss/proof.md) |
| $`m^2`$ | $`h-o(h)`$ | [Equations (10) and (11)](proof.md#report-lengths-and-success) |
| $`\lfloor D/16\rfloor`$ | $`(C_*+o(1))h`$, $`0.19789002\lt C_*\lt0.19789004`$ | [Fixed-fraction formula](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/proof.md) and [numeric enclosure](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/bounds.md) |

The last row is an earlier candidate used for comparison. The separately optimized [exact deterministic cost](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#one-common-decoder-for-the-pairs) of all co-occurring pairs and singletons is $`h/2+o(h)`$ throughout.

## Why selecting a common avoided group loses information

Here is a local obstruction on this very family. Fix one public slot $`S_0`$ in the design and a set of $`L=\lfloor h/2\rfloor`$ indices. A padded one-bit supplier indicates whether exactly $2b$ rows in $`S_0`$ use these indices. This depends only on the word. At demand $`S_0`$ consider the cell of permutations yielding a positive indicator, nonempty for $`b=m^2`$ and large $h$ since $`2b\le D\le h-L`$. Report just the table outside the set. At the omitted entries answer one on the first $b$ such rows in slot order and zero on the rest. For the zero table and the table equal to one precisely on the omitted indices, every word in this cell passes both tests. Thus this pair realizes the maximum possible joint fraction at distance $L$.

The $2b$ hits are uniform over all subsets of that size inside the $L$ disputes. Requiring avoidance of a common group of $r$ disputed indices retains the fraction

```math
\frac{\binom{L-r}{2b}}{\binom{L}{2b}}
\le (1-r/L)^{2b}\le e^{-2br/L}
```

To keep half the words one must take $`r\le L\ln(2)/(2b)`$. The [earlier choice](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-miss/proof.md#keep-one-group-of-disputed-indices) has the right order for this particular local operation. The cell can be rare and this protocol has no pointwise guarantee. The example only limits the operation.

## What replaces that selection

Keep all the flags from the equal-report table pairs. For each index $i$ let $`J_i`$ be the flagged slots disputing it. A row $u$ appears in $`d_i(u)`$ of them. If every $k$ rows miss at most $M$ slots, fewer than $k$ rows can satisfy $`|J_i|\gt M+k d_i(u)`$. Otherwise those $k$ rows together would have too few incidences to hit the required slots.

For each permutation record which indices have inverse rows in these exceptional sets. This adds one bit per index to the counting argument. With the supplier message and slot flags there are at most $`8^h`$ labels. Each marked inverse position has fewer than $k$ possibilities once the label is fixed. For the others, the two error budgets bound the sum of their actual multiplicities by $2b$ times the number of flagged slots. This yields [the finite converse](proof.md#finite-converse-from-a-neighborhood-bound). Only the supplier message travels privately.

In particular, a neighborhood bound with $`k=o(h)`$, $`M=o(h)`$ and $`bk=o(h)`$ suffices for the strong converse on any such incidence graph. The [power estimate before taking logarithms](proof.md#use-the-lift-before-weakening-the-estimate) supplies this on the pinned lift. Bounding the number of missed slots by all $h$ too early loses a factor in the exponent when testing very small row sets.

## Reproducible checks

Run `python3 -B check.py` here. The [exact controls](check.py) use the standard library and passed with Python 3.14.0.

**Twofold lift.** Use the radius-one cube of dimension two with two copies per vertex. This is a small analogue for exhaustive checks. The first choice of identity or swap in lexicographic edge order giving no repeated pair has mask 154. The maximum missed-slot counts for one through eight rows are $`5,3,2,1,1,0,0,0`$. Across all 256 slot sets and seven choices of $`k\lt8`$, the exceptional-row bound is attained at $`k-1`$ for 128 tests with $`k\gt1`$. In 72 tests an exceptional row has positive degree.

For all 40,320 permutations use a constant supplier, the zero table and the indicator of the first five indices. Send the other three bits. Answer zero on the first omission and one on the rest. For one allowed mistake, flag exactly the slots hitting at most two disputes. Take $k=2$ and $M=3$. There are 23,040 words with seven flags and no marked indices. Each of the other 17,280 words has six flags and one marked index whose actual row occurs once in those six slots. Over the 32 classes of flag sets and five disputed indices, all 160 attempts to infer complete avoidance from success fail. The script checks (4) and (6) for every word and the support, volume and aggregate size bounds for all 128 refined labels using exact integer products.

**Actual family at the first nontrivial lift parameter.** Take $m=2$, $n=256$, cap $s=n$ and $`h=n^8`$. Here $D=163$ and $`N=n^7-2n^2`$ is the fiber size. Number rows by table indices and use the identity word. Omit all copies of the 32 base vertices ending in `111`. Report the complement and answer one on the first half of the omissions in slot order, rounded down, and zero elsewhere among the omissions. Test the zero table and the indicator of the omitted set. The same pair and decoder are used in every row of the comparison.

Each core slot sees 6, 16, 26 or 31 omissions, on 32, 96, 96 or 32 base centers respectively. Every matching and allowed switch preserves one neighbor per adjacent base vertex in both directions. Counting on the base therefore gives exact multiplicities for each row of the lift. Remainder slots see no omissions and pass both tests.

| Allowed mistakes | Core slots passing both | Times each omitted row occurs among passing slots |
| --- | --- | --- |
| Zero | 0 | 0 |
| One | 0 | 0 |
| Four | $32N$ | 6 |
| Ten | $128N$ | 54 |

These counts test the intermediate and endpoint losses on the same geometry. They give no bound on other codes. For the separate local obstruction above, the exact largest group keeping half at four mistakes has size $765502587078042472$ out of $`2^{63}`$ disputes.

**Quantitative check.** At $`m=2^{20}`$, $`b=m^2`$, $`n=2^{m^3}`$, cap $s=n$ and $`h\ge n^8`$, use $`k=\lceil h/2^m\rceil`$ in (1). Then $`(m-1)\ln2\le\ln(h/k)\le m\ln2`$. The earlier weakened upper bound on the missed fraction is at least $1/2$. Equation (8) gives $`M/h\lt0.000005`$. Rational estimates with $`1/2\lt\ln2\lt0.7`$ give $`z\lt1/16384`$ in (11). Since $`H_2(2^{-14})\le16/16384`$, the report rate exceeds 0.999. This checks the formulas symbolically.

## Formal coverage

Run `sh replay.sh` with the pinned Lean toolchain and built sibling math checkout. [The script](replay.sh) extracts [BatchError.lean](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/BatchError.lean) and [OneMiss.lean](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-miss/OneMiss.lean) at the assigned revision and recompiles both. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with `--trust=0` and warnings as errors. The `#print axioms` checks for all eleven new lemmas and theorems and sixteen ancestor declarations reported only `propext`, `Classical.choice` and `Quot.sound`.

In [IntermediateLoss.lean](IntermediateLoss.lean), `rare_lt` proves (5), `charge` counts occurrences in (4) and (6), and `total_marks` proves (7) using inverse supports. `all_flags` combines the counts. `converse` uses `BatchError.select_pairs` and `OneMiss.disputed` to prove (1) for each fixed tape. The expression $`h\beta`$ is expanded there as $`M+h(1+3\ln2)/\ln(h/k)`$.

Instantiate the word space by $h!$ permutations with injective inverse tuples. Then `OneMiss.wrong` counts requested erroneous rows exactly. Pad the private alphabet to $`2^h`$, take $`2^h`$ binary tables and at most $`2^q`$ reports. This instantiation, the table ball and neighborhood estimates, the lift and pair construction, averaging over the tape, asymptotics and numerical bounds are hand arguments or separate checks.

## Comparison with earlier work

**Neighborhood size versus averaging.** With rows on the left and slots on the right, the hypothesis of (1) is the ordinary $`(k,h-M)`$ disperser condition in Chen [v1, 17 October 2015, Definition 1.1](https://arxiv.org/pdf/1510.05137v1#page=2) ([SODA](https://doi.org/10.1137/1.9781611974331.ch105)). The rare-row step (5) is elementary incidence counting. The use here is to charge those exceptions across a private partition and all disputed slots simultaneously.

A stronger comparison would need most rows to approximate the global mean of every bounded function on slots, as in Zuckerman [12 December 1997, Definition 2.1](https://www.cs.utexas.edu/~diz/pubs/sampler.pdf#page=6). See also Xun and Zuckerman [CCC 2025, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.6/LIPIcs.CCC.2025.6.pdf#page=3) for efficient strong averaging samplers. **This lift fails the averaging test.** Use the indicator of core slots whose first base bit is zero. For core size $`H=h-t`$ and remainder size $t$, its mean is $`H/(2h)\to1/2`$. The fraction of neighbors crossing this bit for any core row is

```math
\frac{\sum_{a=1}^{m^2}\binom{m^3-1}{a-1}}{D}
=\frac{\sum_{a=1}^{m^2}a\binom{m^3}{a}}{m^3D}\le\frac1m .
```

The local average on each core row is therefore at most $1/m$ or at least $`1-1/m`$. Eventually the error exceeds $1/4$ on a fraction tending to one of all rows. At $m=2$ the two counts are 64 and 99. The strong converse thus holds even on graphs failing this usual sampler criterion.

**Uniform subset retrieval.** Ben-Aroya, Regev and de Wolf [v2, 14 August 2008, Definition 1](https://arxiv.org/pdf/0705.3806v2#page=10) ([FOCS](https://doi.org/10.1109/FOCS.2008.45)) encode a string before an independent uniform subset is queried. Wullschleger [v2, 15 July 2011, Corollary 2](https://arxiv.org/pdf/1012.2291v2#page=3) ([publication](https://doi.org/10.1007/978-3-642-54429-3_11)) gives exact success at most $`2^{-\Omega(D)}`$ for a uniform $D$-subset at any fixed storage rate below one, even for quantum storage. This already implies exponential decay with $`b=o(D)`$ mistakes in that model. Guess a uniform correction among all $`\sum_{r=0}^b\binom Dr=2^{o(D)}`$ masks of weight at most $b$. On success one of them is the exact correction.

In the present problem the table encoder knows both the slot and a private message about the word. Even on permutations a uniform subset need not stay uniform given that message. For instance, flagging whether each entry is in the first half of the alphabet reveals how many positions of a slot lie there. The query law required for that deduction is lost. The uniform sample in Dupuis, Fawzi and Wehner [v3, 15 June 2015, Theorem 6](https://arxiv.org/pdf/1305.1316v3#page=14) and [p. 16](https://arxiv.org/pdf/1305.1316v3#page=16) ([journal](https://doi.org/10.1109/TIT.2014.2371464)) has the same difficulty. Suruga [v1, 13 September 2026, Corollary 5.1](https://arxiv.org/pdf/2609.14658v1#page=23) treats parallel copies of a fixed finite total relation under Condition (C.I). Our problem has one shared table and correlated addresses. The product input assumption is missing.

**Search limits.** The 27 December 2026 comparison used the shared program and historical indexes, Mathlib declarations, semantic and full-text search, the academic graph and primary texts. Terms included dispersers, exceptional vertices, oblivious sampling, random access codes, subset recovery, direct products, Hamming errors and strong converses. Reference and citation checks used preprint and available publication identifiers. The local arXiv supplement reached 25 December 2026. S2AG CS v2 of 10 November 2026 covers CS endpoints with citing years from 2020. Reference lists were incomplete, some historical vectors stale, and the SODA and CCC publication identifiers did not resolve in the local graph. Locators refer to the versions linked above. Priority remains open.

## Decision

Seek an independent check of the order of the three labels and the power estimate before the last relaxation in the lift proof. One distinct follow-up is to decide whether a fixed saving becomes possible on this family at $`b=\lfloor\sqrt D\rfloor`$. This grows faster than $`e^m`$ while remaining a vanishing fraction of the slot. The fixed-fraction upper bound and the present converse leave that question open. No complexity-class implication follows.
