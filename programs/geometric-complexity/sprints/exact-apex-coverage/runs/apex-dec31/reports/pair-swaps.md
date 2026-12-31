# Prescribing choices separately for each pair can still cost linearly many comparisons

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** GLUE's [per-pair test](../tickets/ac-glue-local/groups.md) survives the earlier forest change. Here a different change makes it expensive even for a supplied graph of minimum size. One can know both the row and the column before prescribing choices, then try to separate using just one positive slot. Almost every separated pair still requires linearly many prescribed maxima in the changed graph. The cost of the change is a constant factor plus quadratic work. It leaves the question about **minima themselves** open.

## The test

Use the [full model](../../../SPRINT.md). Prices are $`w=(a,y)`$, with height $a$ and singleton and pair prices $y$. Write $`H_x=e-c_x`$, with $e$ the height vector and $`c_x=(0,p(x))`$ recording bits and distinct pair products. A simple wall has $`H_x w=0`$ with all other gaps strictly positive. At every generic point of every such wall some physical maximum must have a nonpoint face. Genericity removes nonparallel within-wire ties. All real prices and arbitrarily small positive margins count. Use zero and raw coordinates, counting every binary addition and maximum once with unlimited reuse, including discarded wires. No output is specified.

A complete choice takes one input per physical maximum. Its closed cone imposes all weak comparison inequalities after substituting these choices. Call it high if the cone is full dimensional and contained in $`\mathcal X=\{w:H_xw\ge0\ \forall x\}`$. A slot slack is the actual maximum minus one specified input. A prescription $E$ fixes choices at a subset of the maxima. It admits a row if some high choice extending $E$ has that row in its cone.

Fix $`k\ge n=4r`$, $`r\ge2`$. Rows $B$ and columns $X$ are $2r$-subsets of the first $n$ positions. Extend $X$ by zeros. The price $`w_B`$ has height $`r^2`$, singles $`c=2r-1`$ on $B$, pairs $-2$ within $B$, spare singles $-1$, other coordinates zero. This price is high since for every word the gap is the squared difference of its overlap with $B$ from $r$, plus its number of spare ones. In particular

```math
 H_X w_B=(|B\cap X|-r)^2 .
```

A mark has overlap $r$. A separated pair has overlap $`r-t`$, with integer $`1\le t\le n/8`$. Let $`h_G(B,X)`$ be the fewest choices to prescribe so as to admit $B$ and either admit no mark for $X$ or exhibit one slot positive at $`w_B`$ and zero on every admitted mark for $X$. Both the prescription and the slot may depend on the pair.

## Statement

From **any** supplied exact cover $G$ of total size $s$ with $g$ maxima, there exists one exact cover $G'$ of size at most $`8s+O(k^2)`$ with at most $`2g+O(k^2)`$ maxima. For each allowed $t$, under the uniform law on separated pairs,

```math
 \Pr\!\left[n/128\le h_{G'}(B,X)\le r\right]\ge 1-(n+1)^3\exp(-n/16384). \qquad (1)
```

The finite bound can be vacuous for small $n$. The graph is the same for all $t$. In particular there is an unconditional example by starting with one comparison per word. If polynomial covers exist, the change preserves polynomial cost.

Using the [comparison lower estimate (3)](wall-rank.md) as a separate input, starting from a minimum for total size gives cost at most $`(8+o(1))L(k)`$. Starting instead from a minimum for the number of maxima gives at most $`(2+o(1))M(k)`$ maxima. The respective minima dominate the quadratic term. There is no claim that the same starting graph minimizes both measures.

## Two price arrays

Pair the first $n$ positions consecutively. Index each pair by its first member $i$ and let $j=i+1$. Put $`A=(a)_+`$ and define

```math
 \begin{aligned}
 z_i&=r^2(y_j-y_i),&
 d_i&=\min((4z_i-2A)_+,A),\\[0pt]
 b_i&=(\min(4z_i-A,4A-4z_i))_+ ,&
 Q&=\left(A-\sum_i b_i-\sum_\ell ((y_\ell-2A)_++(-y_\ell-2A)_+)\right)_+ .
 \end{aligned}
```

The last sum uses **all** base coordinates, including pairs. The two arrays start at $y$, keep height $a$ and have respective widths $`M_i=16d_i`$ and $`M'_i=\min(M_i,32Q)`$. In each array, in fixed order, act on the fields exchanged by transposing $i,j$. This includes their two singles and, for each other position, the two pairs incident to it. For each exchanged field pair $u,v$ use its pre-step values and the width $m$ of this stage to set

```math
 \begin{aligned}
 S(A,m,D)&=\min((D+8A)_+,m)-\min(8A,m),\\[0pt]
 (u,v)&\longmapsto (u+S(A,m,v-u),\,v+S(A,m,u-v)).
 \end{aligned}
```

At zero width the fields are unchanged. At width $16A$ with $`A\gt0`$ and $`|v-u|\lt6A`$ this is the literal exchange. Put a copy of the supplied graph on each array. Include also the $n$ comparisons $`(2r^2y_l-cA)_+`$ for individual positions $`l\le n`$. These counted, discarded gates make the upper bound in (1) immediate below. The lower bound works without them.

Use ordinary wires for signed pairs, representing $u$ by $`u^+-u^-`$ with no sign assumption on either component. Add componentwise, negate by exchanging components and implement a maximum by

```math
 \left(\max(u^++v^-,v^++u^-),\, u^-+v^-\right) .
```

The physical comparison has exactly the intended gap and both slacks. A minimum uses negation. This costs at most four gates and exactly one maximum per old maximum, and two additions per old addition. Each stage has $`O(k)`$ fields and bounded work per field. Doublings and additions for the integer multiples involving $r$ cost $`O(n\log n)`$ in total. This proves the two cost bounds.

**Exact coverage.** If $Q=0$ the second array is unchanged. If $`Q\gt0`$ then $`A\gt0`$, all $`|y_\ell|\lt3A`$ and each $`b_i\lt A`$. This excludes $`2A\le4z_i\le3A`$, hence each $d_i$ is zero or $A$. The first array is a permutation, by induction since each step preserves the field bound. This permutation is fixed locally by the strict exclusions.

Suppose all physical maxima have point faces at some simple wall price. Every physical wire is then locally linear, including the components representing $Q$. If $Q$ vanishes at this price, nonnegativity forces the locally linear difference to vanish throughout a neighborhood. Thus in either case one array is a fixed permutation locally, possibly the identity. Every old wire would be locally linear at the image price since it is represented by a difference of locally linear wires and the permutation is invertible. But that image lies on a simple wall, with generic points of that wall arbitrarily close. This contradicts exact coverage. The argument handles the boundary of the two regimes and allows any number of irrelevant breaks.

## Transport of the choices

At $`w_B`$, $`A=r^2`$ and $`|y_\ell|\le A`$. Each $z_i$ is $`-cA,0`$ or $cA$, with $`c\ge3`$. Hence $Q=A$. Both widths are $16A$ precisely when the second member alone belongs to $B$, and zero otherwise. Both arrays act locally by the **same** permutation $`P_B`$ putting a lone member first in each pair and fixing equal bits.

Every auxiliary comparison is strict here. Its sign is constant over all rows or depends on the membership pattern in **one** position pair. Indeed the choices for $d_i,b_i$ and the two indicators are local to that pair. The price bounds and outer guard have fixed signs. Capping by $32Q$ is always strict. In each exchange $`6A\le D+8A\le10A`$, regardless of any earlier exchanges. Thus the positive part is strict and the comparisons with the width depend only on whether this stage exchanges. This last check is needed for fields indexed by two different position pairs.

Call a position pair useful if it joins $`B\setminus X`$ to $`X\setminus B`$, and let $N$ count them. We claim

```math
                         N-t\le h_{G'}(B,X)\le r .                         \qquad (2)
```

Take any prescription of $q$ choices admitting $B$, with $`q+t\lt N`$. Protect the controlling pair for each of its auxiliary choices, and for any one proposed positive auxiliary slot. Copied gates need no protection. At most $q+1$ pairs are protected. Exchange any $t$ unprotected useful pairs by a permutation $`\tau`$. Now $`B'=\tau B`$ is marked, and $`P_{B'}\tau=P_B`$ on all coordinates, including pair fields.

For clarity, a full-dimensional choice cone with interior meeting the high interior is high. Otherwise a generic segment in its interior would cross a simple wall there. Distinct wall normals are pairwise independent, so crossings of two at once can be avoided. Every wire would be linear on the cone, contradicting dense generic coverage there. Every high price admits a high choice by approaching from open regions in the high interior and taking a constant subsequence of the finitely many choices.

Start with a high choice through $B$ extending the prescription. Interior prices of its cone approach $`w_B`$ through open sets in the high interior. Transport them by $`\tau`$. All auxiliary choices near $`w_{B'}`$ are strict, and the prescribed ones agree with those at $B$. On these open sets both copies have identical signed gaps to the corresponding original copies before transport. All their choices transfer, including ties. This gives a full-dimensional high choice through $B'$ by the cone fact and closedness. A proposed positive slot remains positive, by its protected strict sign or the identical copied gap at the row itself. Thus neither separation option works. More generally any list of $p$ positive slots survives together if $`q+p+t\le N`$.

For the upper bound pick $r+1$ members of $`B\setminus X`$. Prescribe the positive branch of the membership indicators at the first $r$. These choices hold at $B$. A marked row includes only $r$ positions outside $X$, so its last indicator must take the zero branch if admitted. The slack of the zero input there vanishes and is positive at $B$. This proves (2).

## Fraction of pairs

Give each position independently one of four types, with probabilities equal to its prescribed frequency. The counts for $B$ only and $X$ only are each $r+t$, and those for both and neither are each $r-t$. Before conditioning on counts, $N$ is binomial with $n/2$ trials and success probability $`2((r+t)/n)^2`$. Its mean satisfies

```math
 \mu=(r+t)^2/n,\qquad \mu-t=(r-t)^2/n\ge n/64 .
```

With $`u=1/64`$, apply Markov's inequality to $`\exp(-uN)`$. Using independence, $`1-e^{-u}\ge u-u^2/2`$ and $`\mu\le n/2`$ gives

```math
 \Pr[N\lt t+n/128]\le
 \exp\!\left(u(\mu-n/128)-(u-u^2/2)\mu\right)
 \le \exp(-n/16384).
```

The prescribed count vector is a multinomial mode. Moving a unit from an excess count $a_i$ to a deficit count $a_j$ multiplies the mass by $`a_i p_j/((a_j+1)p_i)\ge1`$ for the given type probabilities. There are at most $`(n+1)^3`$ count vectors. Conditioning therefore costs at most that factor and gives the uniform separated law. This proves (1).

## A one-bit exposure removes the extra rank

Set $`a=y_1=1`$, all else zero. Exactly the words with first bit one are tight. Here every auxiliary comparison is strict, all $d_i$ vanish and $Q=1$. Both arrays are locally the identity. Keep the exposed faces and lift smaller directions by zero on the first singleton and incident pairs. This retains the whole smaller cube with unchanged height. The [exposure argument](projected-shifts.md) gives coverage.

All auxiliary slots have linear exposed readings. In each supplied copy the second slots stay linear by induction. The first slots of corresponding gates thus agree up to linear terms, with identical exposed comparison gaps. Take the same pure height choices for corresponding ties in the two copies. At every smaller wall contact use the extreme height readings giving a nonpoint face. The resulting [wall table](wall-rank.md) has rank at most $g$ modulo raw columns, including all the cross sums. Thus the per-pair obstruction coexists with a loss of at least half the comparison count in this projected rank test. No such loss is established for comparison minima.

## Evidence and remaining question

GLUE's [groups, (16)–(19)](../tickets/ac-glue-local/groups.md) at `5a73de129754419f9f1a5c119812cea011406226` defines the test and gives its conditional use. CHARGE's [orders](../tickets/ac-charge/orders.md) at `46a0ffed72ccc0c6d8e91e8679d34e8b930f286e` uses two partially permuted price arrays for a different set of prices. The change here is to keep each auxiliary sign local on the balanced rows and transport the full high choices after the prescribed gates are known. The rank comparisons use [wall rank](wall-rank.md) at `7f71c903cfc97f875f0634547ac8c871c8c4bb04` and [projected shifts](projected-shifts.md) at `fd32acf1db454f3ab087fead8c69dc9cbf299278`. No outside theorem on rectangles is needed for (1).

[Lean](PairSwap.lean) checks the binary width rule, both exchange formulas, canonical arm inequalities, the spare-pair count, the change of overlap and the two numerical tail bounds. Nine axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The [integer replay](pair_swaps.py) checks 4,096 prices, a one-bit center and 90 signed perturbations, 384 strict auxiliary comparisons at each of 70 balanced rows on eight positions with one spare, 1,120 separated pairs and 4,896 exchanges including perturbed prices. It tests the arrays and choice signs. The full geometry, probability argument, gate accounting and rank consequence are written deductions. Independent review and priority remain open.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 "$D/pair_swaps.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/PairSwap.lean")
```

Retire the inference from exact coverage alone to short prescriptions. A bound $`h=o(k/\log k)`$ on a fixed positive fraction at $t=1$ for one minimum graph at each large size, with $`n=4\lfloor k/4\rfloor`$, would still suffice by GLUE's conditional argument. A charge for large $h$ in **every** such minimum is missing. There is no unrestricted superpolynomial bound or class conclusion here.
