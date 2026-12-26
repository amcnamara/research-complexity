# Independent check of the K3 and HALF-CLIQUE transfer

**Confirmed under the stated eventual source assumption.** I checked [ROOT's bound (2) and the two eventual implications](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/transfer.md#one-inversion-budget-for-the-full-root) at `40ee8b94d0988157f75059c3344fc976b24ac424`. The linked parent is `sim-root-restrictions`. The seven pinned files include its result record. This verdict excludes the separate middle-interval equivalence and other extensions.

**Consequence for `family`.** It suffices to find exact native graph circuits of one polynomial size with $`2^q=o(N)`$ at every large vertex count. The transfer proves no such saving from ordinary size alone. The argument below uses separate bands for every seed and inverts all internal cuts together. This also gives a direct check on the subtraction of one slot.

## Statement and model

Use [Kardeş v1, equations (1) and (6), Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$, the fixed admissible seed choices at each length, and all ignored bits. Logs are binary. Let $`H_v`$ ask for a clique of size at least $`\lceil v/2\rceil`$ on $`N=\binom v2`$ labelled edge bits. The parameters are

```math
\begin{aligned}
w&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad
m=\min\{p\text{ prime}\mid p\ge(\log n)^2(\log\log n)^3\},\\[0pt]
j&=\lfloor\log(Q/m)\rfloor,\quad b=m(2^j-1),\quad
D=\lfloor\log n/\log m\rfloor,\quad K=\lceil 2b/D\rceil .
\end{aligned}
```

Assume $`C(F_n)\le n^A`$ eventually for fixed $A$. For every sufficiently large $n$, given an exact $`H_w`$ circuit of size $S$ with $q$ NOTs and $`R=2^q=O(n)`$, the following bounds hold for one exact output computing $`F_n`$ on the full cube.

```math
\text{size}=O(n^3+R(S+1)),\qquad
\#\mathrm{NOT}\ \le\ \lceil\log(R+K-1)\rceil .
```

The circuits are nonuniform with unrestricted depth. Charge each binary AND, binary OR and unary NOT once, including input NOTs. Constants, wires and fan-out are free. Correctness is exact. No uniform construction is asserted.

## Reconstructing the costs

**Why a small local seed is available.** The root is the majority of two disjoint positive trees and $`H_w`$. Each tree uses $`2^j-1`$ copies of the same $m$-bit seed. With the fixed $c,k$, the seed asks whether some polynomial over $`\mathbb F_m`$ of degree below $c$ maps $`1,\ldots,k`$ to an image of size at least $`k/2`$ contained in the input support. It is increasing, rejects zero and accepts all ones eventually, since $`2\le c`$ and $`k\le m`$ allow the identity polynomial. These endpoints propagate through each majority. At length $`8v^2`$ set the trees to opposite endpoints and discard the ignored bits. This leaves exactly $`H_v`$, with no increase in either gate count. In particular $`C(H_v)\le(8v^2)^A`$ for every large $v$.

Here is a separate check of the required part of [the local restriction argument](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree). Only an ordinary polynomial in $m$ is needed. Hardwire the current seed parameters. A polynomial-size Boolean verifier takes the input and proposed coefficients, checks their ranges, evaluates the polynomial on the specified points, counts distinct images and checks both support and the required image size. All counts and evaluation loops are polynomial in $m$ by the [seed definition on page 6](https://arxiv.org/pdf/2612.00464v1#page=6).

Encode each verifier gate by constantly many bounded-width clauses on its incident wires and require the output high. Use one part per clause, with one vertex per literal occurrence, and a singleton anchor. Add tautological clauses to ensure at least $m$ parts. Between clause parts allow all pairs except opposite literals. An edge to the anchor is the literal's value for an input literal and constant one otherwise. No edges lie inside a part. For $p$ parts including the anchor on $U$ vertices, a $p$-clique picks consistent true literals exactly when an accepting witness exists. Add $U$ mutually adjacent vertices joined to every old vertex, then $`2p`$ isolated vertices. The resulting half threshold is $`U+p`$, attained exactly when the original graph has a $p$-clique.

This uses $`v'=2(U+p)=m^{O(1)}`$ vertices with $`v'\to\infty`$. Repeated labels use free wires, and all complemented input labels together cost at most $m$ gates. Thus the ordinary seed size satisfies

```math
s\le m+(8(v')^2)^A=m^{O_A(1)}\le n
```

eventually, since $m$ is polylogarithmic by Bertrand's postulate. The graph at the auxiliary length carries the desired verifier. Its own seed need only have the two endpoints. The single restriction at length $n$ would give just $`n^A`$ and would not by itself justify the cubic accounting.

**Local positive circuits.** For a seed interval $`[a,e]`$ of $`d=e-a+1\le D`$ weights, I checked [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) by using the opposite restriction. Make a positive circuit in both input signs by computing both polarities of every gate, at most doubling ordinary size. For the negative literal at position $i$ let $t$ be the weight of the other positions. Recursively compute a positive answer $z$ for the restriction setting that bit to one, on $`[a,e-1]`$. Use zero on an empty interval. Substitute

```math
[t\ge a]\land\bigl([t\ge e]\lor z\bigr).
```

On a promised yes input with bit zero, $`a\le t\le e`$, and increasing the bit preserves yes. The replacement is high. On a promised no input with bit one, $`t\le e-1`$, and the replacement is low, either by the lower guard or by correctness of $z$. Thus the literal vector only increases on yes inputs and only decreases on no inputs. Positivity in the literals proves agreement.

Share each replacement across all uses of that literal. Charge the two guards to the corresponding child, even if its interval is empty. The positive counting table updates each threshold by retaining the old test or combining the incoming bit with the next lower test. The recursion has at most $`1+m+\cdots+m^d\le 2m^d`$ nodes including threshold leaves. Each costs $`O(s+m^2)`$ by restriction and the prefix counting recurrence. The constants are independent of $d$. Each local answer therefore costs $`O(n^2)`$ since $`m^D\le n`$ and eventually $`m^2,s\le n`$.

**One common list of cuts.** Write $`J=2b/m`$ for the total number of seeds and $`B=\lceil m/D\rceil`$. Give each occurrence $B$ bands starting at weights $`1,1+D,\ldots,1+(B-1)D`$, truncating the last. Each occurrence uses just $`B-1`$ internal threshold wires. Weight zero is suppressed by the first positive threshold. There are $`JB\le Jm=2b\le n`$ local answers. This costs $`O(n^3)`$ in total, including the positive threshold tables.

For the graph circuit let $h$ encode its NOT inputs in topological order, most significant first. For each label $`0\le u\lt R`$, replace all NOT outputs by the complementary bits of $u$. Keep its frozen answer and form a test by ANDing just the frozen NOT inputs at positions where $u$ has a one, starting at constant one. At $`u=h`$ the test succeeds and the answer is exact. For $`u\gt h`$ the first differing bit requires a one but sees a zero. The later frozen inputs cannot rescue it. Smaller labels can survive. Suffix ORs of the tests give exactly $`[h\ge u]`$, including unattained labels. Each removed NOT pays for at most one AND and each label pays one suffix OR. All frozen answers and cuts coexist for $`R(S+1)`$ gates.

Concatenate the internal cuts of the seeds and graph. Their number $L$ satisfies

```math
L=J(B-1)+R-1,\qquad DJ(B-1)\lt Jm=2b,\qquad
L+1\le R+K-1.
```

The strict inequality handles divisibility and shortened bands alike. In particular a zero input needs no extra slot. To complement the whole list, count its ones $T$ by positive prefix thresholds. Decode the $`L+1`$ possible totals with [the checked pair decoder](https://github.com/amcnamara/research-complexity/blob/3d7a447baf23e513efaeadef4132cf9cdee1e655/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-intervals/Interval.lean#L168-L209) with its guard tied high. Recursively identify the pair containing $T$ using even cuts. Within each complete pair, AND its flag with the odd cut to obtain the right flag. The complement of the OR of all right flags selects the left member of the active pair. An unpaired last flag passes through. This uses three gates per complete pair including its share of the OR and one common NOT per round. The decoder spends at most $`\lceil\log(L+1)\rceil`$ NOTs. For each cut wire $`y_i`$ form

```math
\neg y_i=\bigvee_{t=0}^L\bigl([T=t]\land [\text{count with position }i\text{ zeroed}\ge t]\bigr).
```

Removing one position preserves the count exactly when that bit is low. This works even for identical wires. The full cost including NOTs is $`L(L+1)+3L+L(L(L+1)+2L+1)`$, cubic since $`L=O(n)`$. Now mask each local answer between its lower and complemented next cut, using constant one as the last upper mask. For the graph the first lower mask is constant one. OR within each list and feed the recovered bits through the original positive majorities. This remaining work costs $`O(JB+R)`$ gates and no NOTs. The construction yields the stated bounds, including $`q=0`$.

## Adverse test of the pinned construction

The parent uses one global rank $r$ for both trees, the index starting at zero of the band containing their combined weight. Assign weight zero to rank zero. On a band $`[a,a+d)`$, let $u$ count one seed and $t$ the other tree-input coordinates. Each enabled start $s$ satisfies $`s\le u`$ and $`a\le s+t`$, hence $`u\lt s+d`$. The start $`s=u`$ works. At total zero the first band enables no start. All seed-start circuits can be reused at every global start. There are $`J(m+1)=O(n)`$ of them and at most $J$ complementary weight tables of quadratic cost. The combining gates for all global starts are quadratic.

In the pinned backward comparison, an earlier matching bit combines zero by OR or one by AND and preserves the accumulated answer. The first disagreement in forward order forces the comparison, even for unreachable graph labels. Equality leaves the initial one unchanged. At a proposed sum $`\ell`$ the guarded pairs form the intersection of $`i+j'=\ell`$ with the rectangle $`[0,r]\times[0,h]`$ of allowed ranks. This intersection is nonempty exactly up to $`r+h`$ and at that endpoint contains only $`(r,h)`$. For example, at $`(r,h)=(1,0)`$ the tied pair $`(0,1)`$ fails its graph test. Off-rank answers cannot leak. In the pinned bisection, only the active interval contributes to the OR of the guarded midpoint tests. Its result and one shared NOT activate just the correct child. Padding on the right leaves this invariant intact. All $`KR`$ pairs cost only $`O(n^2)`$ additional gates because they use wires from the same frozen copies. I found no missing premise in the assigned claim.

## Eventual equivalence

At length $M$ the difference $`\lceil\log M\rceil-q`$ tends to positive infinity exactly when $`2^q=o(M)`$. Here $`w\to\infty`$, $`Q\sim n/16`$ and $`D\to\infty`$, so $`K\le 2b/D+1=o(n)`$. An eventual native saving gives $`R=o(Q)`$ and hence $`2^{\lceil\log(R+K-1)\rceil}\le 2(R+K-1)=o(n)`$. A native size bound $`Q^P`$ gives size $`O(n^3+n^{P+1})`$ with one degree. Conversely $`n=8v^2`$ gives $`w=v`$ exactly and $`n/N=16v/(v-1)\le32`$ for every $`v\ge2`$. Restricting to the graph preserves the NOT cap and any one polynomial degree up to constants. Thus the implication reaches every sufficiently large vertex count, including odd counts. No alignment of separate subsequences is presumed.

## Evidence and attribution

I had reviewed unequal intervals in this session and seen the benchmark, transcript ideas and related literature. I had no prior exposure to the transfer proof. The public review record preserves the frozen rival test and exposure. I reproduced the pinned Python and Lean runs. The following checks are separate.

* [Transfer.lean](Transfer.lean) verifies `slots`, the simultaneous inverter `invert`, and `graphTable` including the total positive graph gate count for arbitrary circuits in the imported store model. `upperReplacement` checks the pointwise substitution step. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` across these results. The verifier embedding, induction charging the local circuits, final assembly and asymptotic equivalence are hand arguments.
* [replay.py](replay.py) passed 32,767 inverter words through 14 wires, 87,381 actual and proposed transcript pairs with extreme tails, 5,733 rank pairs, 88,836 local literal cases on all increasing bits through four inputs and 72,900 rounding tuples. It checks both ends of square steps through 4,096 vertices and six exact least-prime samples. Synthetic perturbations of the floor boundaries hold the other parameters fixed.
* [Kardeş v1, 30 November 2026](https://arxiv.org/abs/2612.00464v1) supplies the family and the band precedent. [Fathi v1, Lemma 7 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) give transcript cuts and a common rank. Proposition 31 applies growing bands to a different collection of blocks. See also [the earlier schedule comparison](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/schedule.md). These comparisons concern attribution. The check needs no external lower bound.
* **Priority open.** I checked the preprint and indexed primary text, including Fathi pages 8–11 and 21–22. The live Zenodo copy was unavailable. Searches included the program index, semantic matches, arXiv metadata through 25 December 2026, November 10 S2AG CS and July Crossref. Older vectors were stale and citation coverage for both recent preprints was incomplete.

Replay from the repository root with [check-lean.sh](check-lean.sh), which builds the prior module from its pinned Git bytes.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-transfer
sh "$dir/check-lean.sh"
python3 -B "$dir/replay.py"
```
