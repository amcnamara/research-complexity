# What actually fails in two-list rounding

For the [mixed-width family](density.md) at `118ba07dc2140ecf3f61baf4ada16d4b38a860c1`, there are three distinct obstructions. The first allows arbitrary integer correction matrices. The second counts nonzero multipliers for nearest rounding with arbitrary inputs satisfying the premises. The third proves a lower bound on the **merged output** for explicit inputs to the [previous procedure](../ge-unary-ratio/ceiling.md) at `6204b221ac26a48b900125dae39ea18399075da9`.

Use the same $h,m,n,d,D,Q,T$ and the signed measure $`\Lambda`$ from the family proof. For reference,

```math
m=h^2,\quad n=2^m,\quad d=m+4h+1,\quad D=d+m-1,\quad
Q=\binom n h/\binom D h,\quad T=n+n^2.
```

Write $`Z=(1-(-2)^{n^2})/3`$ and $`V=6\cdot2^{T+h}`$. For **any fewer than** $Q$ designated violation cubes of degree at most $D$, a single measure has total $Z$, total variation at most $V$ and absolute evaluation at most $`2^h`$ on each designated cube. This follows by avoiding their hole-label sets. We may also avoid a list of signed pivot pairs grouped by variable set, since the two cubes in a pair touch the same labels. The bound per pair then doubles.

## Independent assignments give a lower bound before multiplication

Consider a proof of the following form on $r$ independent copies of the variables. Its sum is one for **all** tuples of assignments. Each term is a signed integer times a product of one cube per copy. At one chosen copy its cube extends a violation and has degree at most $D$. The other factors can be arbitrary literal cubes of unrestricted degree. Constants are allowed there. Count total absolute integer mass after collecting equal products on these separate copies. A surviving product still has at least one eligible choice of the designated copy.

For $`1\le r\le n/2`$, the mass is at least $Q$ for all sufficiently large $h$. Suppose it were smaller. By integrality fewer than $Q$ products remain, so use the stated measure for their designated cubes, regardless of the copy chosen. Test the identity with $`\Lambda^{\otimes r}`$. A term of unit weight contributes at most $`2^h V^{r-1}`$ in magnitude. Thus the mass is at least

```math
\frac{|Z|^r}{2^h V^{r-1}}
\ge
\frac{2^{n^2-(r-1)n-rh}}{4^r 6^{r-1}}
\ge 2^{n^2/3}\gt Q
```

for large enough $h$, where $`|Z|\ge 2^{n^2}/4`$. This proves the claim. The argument does not assume how the products were obtained.

In particular write the binary list as $`\sum_i w_i F_i=1`$ and the rational list as $`\sum_j r_j H_j=1`$, with each outside factor a signed pair or singleton on degree at most $D$. For **every integer matrix** $N$ define

```math
T_i(y)=w_i-\sum_j N_{ij}H_j(y),\qquad
S_j(x)=\sum_i N_{ij} F_i(x).
```

The elementary cancellation already holds before identifying the assignments,

```math
\sum_i F_i(x)T_i(y)+\sum_j S_j(x)H_j(y)=1.
```

Any integer literal expansions of the multipliers therefore have combined mass at least $Q/2$ by the two-copy bound, since each outside factor costs at most two. The same conclusion applies to alternative decompositions that retain the independent-assignment identity under the precise product condition above. A circuit computing large intermediate integers in binary need not spend this much time. The lower bound counts the expanded signed units. **Setting $x=y$ can introduce new cancellations**, so a general lower bound after that identification needs another argument.

## Nearest rounding needs many nonzero multipliers

For this paragraph take any polynomial-support integer witness and any polynomial-mass rational witness, both at degree $d$. Apply the top-degree pivot step independently to obtain the outside lists above. The family proof forces at least $Q$ rational groups on $B$ with $`|r_j|\ge\tau=2^{-2n}`$. Let $k$ be the number of binary groups. Fix the measure for the binary groups only. The two-list procedure rounds $`w_i r_j`$ to nearest integers $`N_{ij}`$.

For each such $j$,

```math
|\Lambda(S_j)-r_j Z|\le
\sum_i |N_{ij}-w_i r_j|\,|\Lambda(F_i)|\le k2^h.
```

But $`\tau |Z|\ge 2^{n^2-2n}/4`$ dominates this bound. Hence all those $`S_j`$ are nonzero integer polynomials. This holds for every tie rule, even after complete cancellation **within** each multiplier. It precludes a polynomial bound on their number in terms of the CNF size, the binary input bits and rational mass. It makes no sparsity assumption on the rational witness.

## Nearest rounding can leave many terms after the final merge

Now take the specific seed-zero proof on $A$ and the seed-$`\delta`$ proof corrected by $`-\delta Y_I`$ times the selector list on $B$, as constructed in [density.md](density.md). Merge identical input cubes, pivot separately on every degree-$`d`$ support, round products, collect ordinary multilinear coefficients within each multiplier, print positive extra literals, then remove contradictions, collapse repetitions and merge all identical cubes across sources. We show that at least

```math
(n)_h=n(n-1)\cdots(n-h+1)
```

distinct nonzero output cubes remain. The conclusion allows every pivot choice and either tie convention.

### Isolate a selector pattern

Choose an ordered selection of $h$ distinct labels. In the expanded selector proof use only the descents selecting those labels, with each hole descent choosing hole one. Call the resulting cube $`\beta`$. The selector parts alone distinguish all ordered selections. Each selector cut has disjoint variables and an individual step pattern uniquely identifies its position and direction among the nonempty patterns. Since the labels are distinct the hole cuts also use disjoint variables. Thus this exact cube comes from only one input summand with coefficient one. It contains a negative $B$ literal, in particular the first-hole descent for $`h\ge 3`$.

Fix one odd word of the initial leaf and let $L$ be its full indicator. The associated rational term is $`H_j=L\beta`$ with coefficient $`-\delta`$. It has width below $d$ and is never paired in the pivot step. The multiplier $`S_j`$ uses only $A$ variables.

### The multiplier survives the initial leaf

Every raw $A$ pattern has a private nonempty padding block. Its degree-$`d`$ support group consists exactly of all pad completions of that pattern with one common weight after merging. For an exposed pattern of index $v$ this weight is $`w_v`$. On every nonpivot member nearest rounding gives the same $`z_v=\mathop{\mathrm{round}}\nolimits(-\delta w_v)`$. Restoring the pivot from signed pairs gives that same coefficient, since the top signs sum to zero over the pad words.

There is no half tie for these exposed coefficients. During the delay the weights are zero or one. Later the nonzero $a$ weights and their $b$ copies are odd, the $c$ weights after a nonzero predecessor are twice an odd integer, and $`w_u=1`$. None can have the factor $`2^{n-1}`$ needed for a half tie. Also all global terms from $K$ round to zero. Their unweighted coefficients are bounded by the total polynomial mass of the unweighted gate lists and $`|\delta|`$ is exponentially small. Separate private padding prevents mixing different raw patterns at any pivot.

At least one stage $`k\ge n`$ has a row $i$ with $`\sum_{v\in S_i}z_v\ne0`$. Otherwise the homogeneous recurrence on those stages gives $`z_{a_{k+1}}=-2z_{a_k}`$ starting at $`z_{a_n}=0`$. This contradicts $`z_{a_T}\ne0`$ since $`|\delta Z|\gt 1`$.

Choose an assignment with $L=1$, leaf $i$ also odd and all other leaves even. Evaluate all additions by positionwise XOR with correct flags. The initial row uses $`u,a_0`$, disjoint from every row of a stage $`k\ge n`$. No index tree sees two odd leaves. Its internal clauses therefore vanish. The global tree can have a carry but all its coefficients rounded to zero. The extra pair gates have no binary weight. The two exposed weights on the initial row also round to zero. Consequently

```math
S_j(x)=\sum_{v\in S_i}z_v\ne0,\qquad L(x)=1.
```

This proves survival as a function, so the literal expansion of $`LS_j`$ cannot merge to the empty list.

### No other part cancels the surviving pattern

In each printed term from $`H_jS_j`$ the exact $B$ part is $`\beta`$. Any other right-hand term with the same $B$ part must have come from the same selector branch, possibly with another full odd word of the initial leaf. Such a word cannot yield an identical surviving cube, since all its original literals remain. All right-hand terms from $A$ have no $B$ variables. All left-hand terms $`F_iT_i`$ have only positive $B$ literals if they have any, by the ordinary monomial convention of the conversion. They cannot match $`\beta`$. Thus each ordered injection supplies a separate nonzero output cube even after the final merge.

This last result uses the specified positive monomial expansion. Changing the representation of a Boolean function can allow other cancellations. For example, recognizing the entire selector sum as the constant one is an operation beyond merging identical cubes. The independent-input bound applies to any replacement still satisfying its hypotheses. The direct higher-degree proof in [density.md](density.md) uses a different identity.

## Checks and implications

[Density.lean](Density.lean) proves `UnaryDensity.independent` for every correction matrix and `UnaryDensity.dualBound` for a finite sum after evaluation. Both use `propext`, `Classical.choice` and `Quot.sound`. The functional construction, products of measures and survival arguments are hand proofs. The source code and replay commands are in [the family record](density.md). In [density.py](density.py) the controls check all pivot choices on private pads through length five and verify the exposed-row obstruction at delays $4,8,16,32$ with subsequent lengths equal to their squares. On a smaller gate expansion with delay four, nine subsequent steps and two share positions, the 24 marked selector branches for four labels and three selectors leave 456 distinct cubes for one initial word. This check enumerates the marked part of the right output. The argument excluding cross-cancellation with the rest of the output is analytic.

The width and mass distinction matters for [Göös et al., §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10). The rectangular method still runs in polynomial time in its **explicit** input and $`2^d`$ plus any required output time. Reading the rational list can itself exceed every polynomial in the binary input and formula size. Here both the rational list and the nearest-rounding output can be that long despite polynomial rational mass. To settle the unrestricted implication one needs a different argument, for instance a general way of controlling the result only after identifying variables, or a lower bound covering those identifications as well. The examples establish neither such result. The [prior-art comparison](density.md) records the search coverage and unresolved priority.
