# What a single ignored filling preserves

**Confirmed** for the deterministic window in [sim-band-faces, equation (1) under (2)](https://github.com/amcnamara/research-complexity/blob/47a692262246f2de44a29a96287821710af74dd6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/face.md#the-face-and-its-two-prices), with both restricted branches nonconstant and both graph answers present. At the original individual cut price $s$, the retained run count satisfies

```math
1+w_s(\mathrm{HC}_v\!\mid_I)\ \le\ M_I\ \le\ M-D. \qquad (1)
```

This is a check for [partition](../../../../../../OBLIGATIONS.md). The premise is an exact deterministic K3 circuit on the stated window. No ordinary polynomial upper bound is used or established. The proof supplies no small circuit for such a window and no way to combine separate cut budgets at the price of one cut.

## What I checked

The [review record](../../results/sim-check-faces.json) preserves the original adverse test, exposure and six-file manifest. I compared every SHA-256 with `git show` at `47a692262246f2de44a29a96287821710af74dd6` on main. There was no parent result record at the pin. The SHA-256 of `face.md` is `878b2f34eb7a4494208219c7784058ea116519a70f56ecbfd91d4f24c9bbb74e`. This verdict covers only the stated loss and common filling. It excludes constant branches, other applications and subsequent work.

**Prior exposure.** I had substantial familiarity with the program, earlier reviews including [the full-cube decoder](https://github.com/amcnamara/research-complexity/blob/5e30bcb7f6efc77df2b69d245d7721f5a0650e67/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/review.md), Fathi's width argument, padding and related reports. The statement-only freeze preceded disclosure for this ticket. Before reading the pinned proof I recorded a test using two profiles at consecutive vote counts. I also challenged the identification of extreme keys with extreme graph weights. These are different orders.

## One filling for every eligible circuit

Use [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$ with the given seeds, full length $n$, $`v=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom v2`$ labelled edges and clique threshold $`k=\lceil v/2\rceil`$. With binary logs put $`L=\log n`$, let $m$ be the least prime at least $`L^2(\log L)^3`$ and set $`j=\lfloor\log(Q/m)\rfloor`$. The designated active count is $`A=2(2^j-1)m+Q\le3Q\le3n/16`$. The window $`[P,P+d-1]`$ lies in the middle third. Thus $`A\le P`$ and $`P+d-1\le n-A`$.

Write $`I=[a,b]`$, $`w=b-a+1`$ and let $c,e$ be the minimum yes weight and maximum no weight in $I$. We need $`c\le e`$. The least possible yes weight is $`W=\binom k2`$. Adding edges gives $`c=\max(a,W)`$. If $`a\ge W`$, any no in $I$ suffices. Otherwise $W$ belongs to $I$. A balanced complete bipartite graph has $`\lfloor v^2/4\rfloor\ge W`$ edges and no such clique for $`k\ge3`$. Delete edges down to $W$. This proves the required overlap for all sufficiently large lengths without computing the maximum no weight.

Keep the stipulated branch pins. Put the $U$ free bits of the left branch $X$ low and the $V$ free bits of the right branch $Y$ high. Nonconstant increasing branches give answers zero and one. Let $F$ count active ones outside the graph on this face, including the $V$ ones. Write $`x_+=\max(x,0)`$. The hypothesis is

```math
w+(V-(c-a))_+ + (U-(b-e))_+ \ \le\ d. \qquad (2)
```

Set $`z=P-a+(V-(c-a))_+`$. Use one fixed order of ignored positions. Set its first $`z-F`$ bits to one and the rest to zero. To see why this works, the four extreme requirements on the total $z$ outside the graph are

```math
P\le z+a,\quad z+b\lt P+d,\quad P+V\le z+c,\quad z+e+U\lt P+d.
```

Our $z$ is the smallest allowed by the two lower bounds. Substitution in both upper bounds gives exactly (2). The filling exists since $`F+Q\le A\le P`$ gives $`F\le P-a`$ and $`z\le P+d-1\le n-A`$. It depends on the pins and the window alone.

For a graph of weight $`g\in I`$, raising $i$ left bits and lowering $h$ right bits gives weight $`z+g+i-h`$. The corners allow every such change with $`0\le i\le U`$, $`0\le h\le V`$, subject to $`i=0`$ if $`g\gt e`$ and $`h=0`$ if $`g\lt c`$. In particular each no exposes the entire left cube, each yes exposes the entire right cube, and a no of weight $e$ exposes their whole product. A circuit may read ignored bits. Exactness at **all** promised words justifies the same filling for every circuit.

## Paying for one cut

Fix any allowed nonuniform DAG of size $`S\le s`$. Binary AND and OR and unary NOT cost one each, including input negations. Wires, fan-out and constants are free. There is no depth constraint. Keep all $q$ NOT gates in one topological order. A row is a distinct attained key comprising their incoming bits and then the output $f$, sorted lexicographically. Both output bits at one address occur in order zero then one. Missing addresses contribute nothing.

Let $R$ count adjacent output drops through the current row, starting at zero. Each step makes both $R$ and $`R+f`$ nondecreasing. Thus $`2R+f`$ is nondecreasing and each threshold is a suffix. For a nonempty suffix take its first key $`(t,\eta)`$. Freeze the NOT outputs to the complements of the address $t$. Start with the frozen final wire if $`\eta=1`$, otherwise one. Sweep the frozen incoming wires backwards, using OR for a target zero and AND for a target one. At the first differing address bit the frozen incoming value is correct by causality, and this gate forces the comparison result regardless of later errors. Earlier matches pass it through. Full agreement tests the final bit. The empty and full suffixes also admit constants.

There is one shared copy of the $`S-q`$ binary gates and at most $q$ further binary gates for this cut, including when $`q=0`$. In particular the even cuts imply $R$ is nondecreasing on comparable promised inputs. No intermediate chain through the promise is required. The width $`w_s`$ minimizes the range bound of **one** integer rank starting at or above zero, with a separate positive design of size at most $s$ allowed for every threshold of twice that rank plus the answer. An infeasible width is infinite.

Apply the suffix construction afresh on the retained rows, freezing the face coordinates to constants. Their output is the graph answer by majority. The retained drop rank has width at most $`M_I-1`$, proving the left side of (1). For the right side use the **original** promise rank, bounded by $`M-1`$.

## Two profiles pay for every ballot

On a restricted cube whose output $B$ is nonconstant, let $p$ be the minimum rank of a yes and $t$ the maximum rank of a no. Put $`u=(t-p)_+`$ and $`R'=\min((R-p)_+,u)`$. For every integer $`1\le l\le 2u+1`$,

```math
[2R'+B\ge l]=[2R+B\ge 2p+l].
```

Below $p$ all answers are no. Above $t$ all answers are yes. This also proves the identity for $`p\ge t`$, when only the cut at $`2p+1`$ is needed. The remaining cuts are constants, so $`w_s(B)\le u`$.

Fix a no graph of weight $e$. On the exposed product the answer is $`X\land Y`$. Each chosen ballot can decide the output by fixing all siblings along its path. At a quota of $`k_0+1`$ set $`k_0`$ siblings high and the rest low. Disjoint blocks and nonconstant increasing ballots make this possible. Restrict the same original rank and all its cuts. Every leaf width is therefore finite, even though the definition allows infinity.

Give a subtree the sum of its leaf widths as its charge. In any context exposing that subtree on its whole cube, I claim that a **positive** charge $B_0$ gives a yes profile $x$ and a no profile $y$ with $`R(x)+B_0\le R(y)`$. At a leaf use the two extrema just proved. For an internal quota, choose a child of positive charge as pivot. Leave $`k_0`$ others high and all remaining children low. By induction on the pivot obtain profiles at exactly $`k_0+1`$ and $`k_0`$ yes votes, paying the pivot charge. Now process each sibling once.

* For a high sibling, use the current yes profile. The other votes total $`k_0`$, so the sibling decides. The local no of an inductive pair has rank at most the old rank since the sibling was high. Replace it by the pair's yes, lowering the yes rank by at least the sibling charge.
* For a low sibling, use the current no profile. Again the other votes total $`k_0`$. The local yes has rank at least the old rank since the sibling was low. Use the pair's no to raise the no rank by at least the sibling charge.
* Leave zero-charge siblings alone.

Each change preserves both tallies and the endpoints of unprocessed siblings. This proves the claim at every quota, including an AND or OR. A zero total only requires the trivial span bound. In particular the product at weight $e$ proves $`D_X+D_Y\le M-1`$, where the two sums are over the selected leaves of $X,Y$ and $`D=D_X+D_Y`$.

## Count the drops in the original order

At **every yes** on the face, keep $X$ low and vary $Y$. The answer is $Y$ and the face has the largest rank in this cube. At **every no**, keep $Y$ high and vary $X$. The answer is $X$ and the face has the smallest rank. Apply the subtree bound separately on each cube. This gives

```math
R(\text{face yes})\ge D_Y,\qquad R(\text{face no})+D_X\le M-1.
```

If there is a retained drop, take the first retained yes $i$ and the last retained no $j$. Each retained drop crosses at least one drop in the original list. The intervening sets of original steps are disjoint, even if many rows were deleted. Consequently

```math
D_Y+(M_I-1)\le R(i)+(M_I-1)\le R(j)\le M-1-D_X.
```

A no before $i$ or a yes after $j$ can fall outside these endpoint bounds. Neither affects the count. If there is **no** retained drop, $`M_I=1`$ and the product bound gives (1) directly. This separate argument matters. For example, the abstract ordered answers $`0,1,0,1`$ with just the first and last retained satisfy both endpoint bounds for $`D_X=D_Y=1`$, yet their full rank span is only one. Such a list cannot meet the product requirement with those charges.

## Independent evidence and limits

[Quota.lean](Quota.lean) proves the two-profile induction step at arbitrary finite arity with different child spaces, assuming local positive gaps in every pivotal context and the rank comparisons at endpoints. [Window.lean](Window.lean) proves the uniform filling, the implication from the four corners to (2), clipping for an abstract cut budget, and run loss from the two charges and the product bound. It derives the drop comparison for a subsequence directly from both lists. [Suffix.lean](Suffix.lean) proves the fixed comparison and binary sweep count for arbitrary causal incoming wires, using the [earlier convention for transcript values](https://github.com/amcnamara/research-complexity/blob/5e30bcb7f6efc77df2b69d245d7721f5a0650e67/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/Read.lean). The mapping of an actual DAG to those wires, sharing of the remaining gates, graph facts, restriction to pivotal cubes and assembly of the theorem are hand arguments.

From the checkout root, use the pinned Lean 4.19.0 toolchain and a built Mathlib checkout in the indicated project at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-faces
sh "$dir/check-lean.sh" ../math
python3 -B "$dir/stress.py"
```

All twelve axiom reports with trust zero and warnings as errors are subsets of `propext`, `Classical.choice` and `Quot.sound`. The pinned [Face.lean](https://github.com/amcnamara/research-complexity/blob/47a692262246f2de44a29a96287821710af74dd6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/Face.lean) also passed with the same settings and axiom bound. The pinned [face.py](https://github.com/amcnamara/research-complexity/blob/47a692262246f2de44a29a96287821710af74dd6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/face.py) replayed 93,849 key tests, 143,640 padding tests and 33,792 labelled graphs.

The independent [finite checks](stress.py) use contextual overlap charges to exercise the gap proof. The example ballots themselves are projections of width zero. No intrinsic positive width is inferred from this computation.

* For each of two quotas, all 7,581 increasing three-valued rank tables on two two-bit children passed. Five three-child rules, including two asymmetric trees, each passed 16,000 generated cases counting repetitions.
* On a four-bit surrogate graph predicate and two branches of four bits each, 17 of 66 window choices failed the padding test and exactly those failed brute force. Seven shared circuits on the remaining 49 windows gave 343 cases. The circuits read ignored positions and err on some unpromised words. Every attained suffix on each domain agreed with the fixed sweep at the original gate price.
* All 343 had both labels at some address, 294 had missing addresses, 226 had no retained drop and 147 had both contextual charges positive. In 48 cases the first retained yes or last retained no in a list with a drop could not come from its corresponding weight extreme. In 127 cases the first or last retained rank lay outside the interval between charges.

## Attribution and remaining decision

[Fathi v1, Lemma 7, equation (6), Lemma 8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) give the fixed cut construction, width, overlap and quota addition. The two-profile argument checks the addition step independently. [Nunley, Section 11](https://hexagonmath.org/pdf/2612.04373v1#page=18) uses a related backward comparison in a different gate model. The [related full-cube report](https://github.com/amcnamara/research-complexity/blob/47a692262246f2de44a29a96287821710af74dd6/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/face-runs.md) considers laws over circuits and a larger seed cut budget. I used none of its probabilistic estimates here.

Priority remains open. Shared program, lexical, semantic and academic searches covered attained transcripts, inversion complexity and quota widths. Some vectors were stale. The offline academic sources included arXiv updates through 25 December 2026, S2AG CS v2 dated 10 November 2026 and Crossref links to arXiv through July 2026. Citation lookup did not resolve S2AG records for the two recent primary sources Kardeş and Fathi. I checked the texts directly.

The supervisor can use (1) when the actual deterministic window, branch pins and common filling meet these hypotheses. The unresolved step for a simulation is to obtain sufficiently cheap window circuits with a common size bound. The run loss alone gives no such construction.
