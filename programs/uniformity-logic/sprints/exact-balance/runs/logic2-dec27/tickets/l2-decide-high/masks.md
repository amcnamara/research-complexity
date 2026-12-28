# When a single high label costs as much as all subsets

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Word deletions](Continuity.lean) · [Positions and side information](Menus.lean) · candidate for review

## Which task is addressed

In the [parent problem, (7)–(19)](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#machine-quantifiers), let $`N=2^n`$, $`0\le i\lt N`$, $`r_i=N+i`$. Each $`A_i`$ is a set of binary words of length $`r_i`$. A word counts once. Write

```math
 p_i=\frac{|A_i|}{2^{r_i}},\qquad
 H=\{i:p_i\ge2/3\},\qquad S=\{i:p_i\gt1/3\}.
 \qquad (1)
```

The output is a single set $O$ satisfying $`H\subseteq O\subseteq S`$. The new promise bounds only $`|H|`$. On a **literal** input one printed CLOCK source supplies all sets by legal accepting paths within the specified deadlines. Its description is available to the algorithm. We first study a **finite population** version with arbitrary sets of these very word lengths. This version drops the source width restriction and hides the sets from the readout. The same sets must still serve every question. A proof for the finite version needs an additional argument to reach a class of printed inputs.

Use $W$ positions, $m$ cells at each one and $`V=mW`$. Each cell represents an experiment with success probability $p$ on a uniform binary word. Force zero for $`p\le1/3`$, one for $`p\ge2/3`$, and allow either reply otherwise. Up to $E$ unknown common positions may give arbitrary replies in all their cells. The output must work against every allowed reply array. The experiments are fixed before replies. At each external word their Boolean functions are monotone in the incidence bits of the $`A_i`$. The decoder sees only indexed replies and the known layout. More generally allow a hint in a set of size $Q$, chosen even with full knowledge of the population before errors. It can select both layout and decoder. A block-dependent choice of one layout for **all** populations uses $`Q=1`$.

**Consequence.** In either observation model below, under its stated size condition, at most one high label already requires

```math
 N+1\le Q\left(1+\left\lfloor\frac{mW}{2E+1}\right\rfloor\right).
 \qquad (2)
```

Without a hint, a decoder for this promise would actually recover **every subset** of the labels on a family of clean encodings with the same edit guarantee. With $`W=8N`$, $`m=2^{\lceil n/8\rceil}`$ and even just $`E=\lfloor W^{1-\gamma}\rfloor`$, $`12/25\lt\gamma\lt1/2`$, (2) requires $`Q=\Omega(N^{1-1/8-\gamma})`$. This tests the robust use of a specified error budget. A procedure making fewer errors need not realize the adverse arrays.

## One underlying population per comparison

For each $i$ fix a base set $`B_i`$ of $`b_i=\lceil 2\cdot 2^{r_i}/3\rceil`$ words, for example the initial interval in binary order. For **every** subset $J$ of labels consider the full population using $`B_i`$ on $J$ and empty elsewhere. It is an auxiliary input, possibly outside the promise. For each hint $a$, record the clean set $`F_a(J)`$ of cells whose probability on this input is at least $`1/2`$. It increases by inclusion with $J$.

Delete a single word from each included label, then restore it on any chosen subset $`D\subseteq J`$, possibly empty. Because no power of two is divisible by three, for $`r_i\ge2`$

```math
 1/3\lt (b_i-1)2^{-r_i}\lt2/3\lt b_i2^{-r_i}.
 \qquad (3)
```

Thus the actual sets in (1) are $`H=D`$ and $`S=J`$. We will arrange that for every hint and cell the probability drops by **strictly less** than $`1/6`$ under any of these deletions. All ones in $`F_a(J)`$ then remain above $`1/3`$, and all zeros remain below $`2/3`$. The very same array is legal, even if the empirical experiments for different cells or labels are correlated. This uses only the freedom of genuine intermediate replies.

### The actual shared samples

Suppose each cell sees the word sets only through at most $T$ fixed observation slots per label, each marginally uniform at that label. Slot values may depend on the external word and the layout but are fixed before seeing the sets. Polynomially many trials, arbitrary positive combinations and selection among all positive alternatives are allowed. On the parent [shared walk](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#amplifying-three-comparisons-on-the-same-word) the initial $2N$-bit observation is uniform and independent increments retain uniformity. Restarting on the same seed reuses slots.

On the $4N$-bit seed the preimage of one word at label $i$ in **one** slot contains exactly $`2^{4N-r_i}`$ seeds. On an actual length $`\ell\in[8N,16N)`$ with a separate map field and ignored tail this becomes $`2^{\ell-r_i}`$ words, summing over map choices. This count also holds conditional on a fixed map after dividing by the number of maps. The union bound, for **any** chosen deletions, is

```math
 \Pr[\text{some removed word is observed}]
 \le T\sum_{i\in J}2^{-r_i}\lt 2T\,2^{-N}.
 \qquad (4)
```

It suffices that $`12T\le2^N`$. This covers $`T=5184n`$ and the [shrinking gaps](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/scope.md#how-much-of-the-middle-has-to-be-sparse). No probability of order $`2^{-4N}`$ per changed word is assumed. The same lexicographic last word can be deleted at a label for every $J$. In particular the chain below has precisely the earlier labels just below the endpoint, one new label just above and all later ones empty.

### Even with nonuniform observations

An alternative condition uses a bound $B$ on the number of positive word incidences sufficient to certify a true experiment at a fixed external word. This can be much smaller than the number inspected across all possible branches. The property must hold for the common Boolean layout over arbitrary sets. Just knowing a time bound for an algorithm on a printed program does not give this property.

For each fixed $J$, pad all experiments by ignored bits to the common seed space $`\Omega=\{0,1\}^{16N}`$ in the parent dimensions. This is a counting device. Every word at length $\ell$ has $`2^{16N-\ell}`$ extensions and no extra seed is read. For every one of the $QV$ cells across all hints and every seed, fix one sufficient certificate at the full population when true. Use the empty list otherwise. If

```math
 6NQVB\lt\min_i b_i ,
 \qquad (5)
```

then at each included label $i$ there exists a word used on fewer than $`|\Omega|/(6N)`$ seeds **in each cell**. Indeed the summed use count over words, cells and seeds at this label is at most $`QVB|\Omega|`$. Choose a minimum-total-use word separately for each label. These choices can depend on $J$ but work simultaneously for all hints. In a fixed cell the union of seeds losing a selected certificate has size less than $`|\Omega|/6`$. Everywhere else all true outcomes retain their special witness, and a false outcome cannot become true. This proves the deletion claim under (5). It covers polynomial $Q,V,B$ eventually. It does not supply a short algorithm for finding the deletions.

A continuity hypothesis matters. A formal monotone row allowed to inspect the entire set can compute the exact high predicate $`|A_i|\ge b_i`$ by a cardinality threshold. With at most one high, a presence test and binary name bits on these predicates would take just $`(n+1)(2E+1)`$ repeated cells if $`2E+1\le W`$. The predicate can jump on one word. This example has neither the slot bound in (4) nor small positive certificates in (5).

## Recovering masks and counting positions

First let $`Q=1`$. For every $J$ and **any** array within $E$ positions of $`F_1(J)`$, take $`D=\varnothing`$ to see that the output is contained in $J$. Taking $`D=\{i\}`$ for every $`i\in J`$ shows that the same output must include all of $J$. Thus the finite recovery task contains exact subset decoding, even if all but one of the nonempty sets at every tested input have intermediate fractions. This gives an implication about a family of reports. It need not preserve a time budget for preparing hidden inputs.

Now allow hints. Take $`J_j=\{0,\ldots,j-1\}`$, $`0\le j\le N`$. At $`j=0`$ take no high label. Otherwise restore only $`j-1`$. Fix one successful hint per input. For $`j\lt k`$ using the same hint $a$, label $`k-1`$ must be rejected at $j$ and included at $k$. The clean vectors $`F_a(J_j)\subseteq F_a(J_k)`$ are legal on the respective inputs by the deletion calculation. They must differ at more than $2E$ positions. Otherwise split those positions into two sets of size at most $E$ and take the whole position from opposite arrays on the two sets. Each input could receive this same array. This is the [common-position argument](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#the-distance-that-the-promise-supplies), with no independent error budget for each column.

Hence the cell weights differ by at least $`2E+1`$. The map

```math
 j\longmapsto \left(a,\left\lfloor |F_a(J_j)|/(2E+1)\right\rfloor\right)
 \qquad (6)
```

is injective, giving (2). The **full** populations supply monotonicity along the chain. The **actual** populations need not be nested. In particular the previous high drops by one word at each step. This is the extra step beyond the [exact-support chain with separate errors](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/limits.md#how-many-monotone-tables-must-a-transcript-distinguish).

## How much a supplied index can buy

Assume $`t=2E+1\le W`$ and $`L=\lfloor mW/t\rfloor\ge1`$. In the finite experiment one singleton test can use the first $`r_i`$ bits of a uniform external word to test membership in $`A_i`$. Its population is exactly $`p_i`$. Pack each run of $t$ copies across the $mW$ cells, advancing the position first and then the column. The positions in a run are distinct even across a column boundary.

* On the specified chain the bound (2) is attained. Split the $`N+1`$ possible indices into consecutive groups of size at most $`L+1`$. Given the group, test the at most $L$ labels that can be the new high except at the first index in the group. Return the prefix ending at the greatest positive majority, or the prefix for the first index if there is none. Later labels are forced low. At the actual index the newest label is forced high whenever that test was needed.
* On **all** populations with at most one high, $`\lceil N/L\rceil`$ hints suffice. Partition the labels into groups of size at most $L$. Supply a group containing the high if one exists and any group otherwise. Test each label in it, returning only positive majorities. No low label can pass.

The hint varies with the hidden input and must reach the experiment as well as the decoder. Shared advice depending on $N$ alone cannot select different groups on the same shell. These constructions give no such hint for free and do not put its bits into a literal CLOCK table.

In particular, a codeword of at most $`n/32`$ bits used merely as a hint on **all** finite populations gives fewer than $`2N^{1/32}`$ choices and fails (2) at the parent powers. The set of actual printed sources has at most that many members in total. It cannot be presumed to realize the $`N+1`$ profiles at one shell. The difference between these two quantifiers prevents an unrestricted lower bound.

[Continuity.lean](Continuity.lean) checks the selection and union inequalities, the finite gap step and the pullback bound given the individual sizes. [Menus.lean](Menus.lean) checks exact recovery from the common obligations, the split of positions using the [pinned lemma](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/Distance.lean), and (6) through (2). The machine interpretation and attaining layouts are hand deductions.
