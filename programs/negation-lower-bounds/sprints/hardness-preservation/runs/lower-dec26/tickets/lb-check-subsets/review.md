# One winner and one loser for overlapping subset thresholds

**Confirmed at [the assigned revision](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md).** For each fixed $`t\ge1`$ and $`\sigma,A\gt0`$, at every sufficiently large length and for every allowed choice of observers and control, there is a single pair with

```math
h(P)=1,\qquad h(N)=g(P)=g(N)=0,\qquad F_j(P)\le F_j(N)\quad(1\le j\le t).
```

I inspected `thresholds.md` and [comparison (3)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md#the-comparison) by `git show` at `66e5a839b37631e1df797e034d21fffae1f71cb0`. The comparison is on the **answers**. All supplied bits across all observers together could reveal the entire input.

The prime $m$ is the least prime at least $`(\log_2 n)^2(\log_2\log_2 n)^3`$. Keep the assigned constants and rounding in $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$. A witness is the image of $`\{1,\ldots,k\}`$ under a polynomial over $`\mathbb F_m`$ of degree below $c$ with at least $`\lceil k/2\rceil`$ distinct values there. The bit $h$ tests containment of such a witness.

Only the full-cube control $`g\le h`$ pays a circuit budget of $`n^A`$ binary positive gates with free constants, wires and fan-out. The readouts are arbitrary increasing Boolean functions of at most $`m-\sigma k`$ bits apiece. Each bit is constant or $`[|S\cap x|\ge l]`$ with $`S\subseteq\mathbb F_m`$ and $`1\le l\le |S|`$. I use no bound on the size of these readouts, support overlap, circuit depth or sharing.

## Finding points in all panels

For observer $j$ let $`q_j`$ count positions absent from its singleton wires. Even after ignoring constants and duplicate wires there are at most $`q_j-\sigma k`$ nonsingleton slots, so $`q_j\ge\sigma k`$.

Use an independent product background $R$ of sufficiently small fixed density $u$ as in [the input checks](inputs.md). Set $`D=\lceil C\ln m\rceil`$ with $`C\gt24/u`$. For each unwired point sum $`1/d`$ over its occurrences in ORs of sizes $`2\le d\le D`$. Total charge is at most $`q_j`$, so at least $`q_j/2`$ positions have charge at most two. At such a point $x$, test $`J_x`$ asks that every such OR already hits the background elsewhere. It reads at most $`2D^2`$ other bits. Its probability is at least

```math
v=\exp\left(-2\sup_{d\ge2}\{-d\ln(1-(1-u)^{d-1})\}\right)\gt0 .
```

The supremum is finite by exponential decay. Increasing events on independent bits have joint probability at least the product of their probabilities. Indeed for two indicators, condition on one bit and induct on the rest. Their conditional means are increasing functions of that bit, hence have nonnegative covariance. Iterate for the intersection. This also handles ORs sharing a center or repeated many times.

Independently of the row and background experiment, draw disjoint lists $`H_j`$ of length $`h_0=\lfloor\sigma k/(4t)\rfloor`$ sequentially from the eligible points, uniformly without replacement. There are always at least $`q_j/2-th_0\ge q_j/4`$ possibilities, giving $`\Pr[x\in H_j]\le4h_0/q_j`$. With lists fixed, each passing fraction has mean at least $v$ and reaches $`b=v/2`$ with probability at least $b$. These events are increasing, so all occur with probability at least $`\delta=b^t`$.

Sample $L$ independent uniform polynomial images $`Y_i`$, with $L$ sufficiently large and fixed. Write $U$ for their union. The [row and common-map checks](inputs.md#one-affine-map-for-all-the-selected-rows) give a set $`R\subseteq X\subseteq R\cup U`$, a witness $`W_i\subseteq X`$ per row and private sets $`K_i\subseteq (W_i\cap Y_i)\setminus R`$ of size at least $`k/3`$. Each private point is necessary for every witness of its type in $X$ and absent from the other chosen witnesses. Fix these choices from the rows and background alone. On failure use empty sets for estimates.

Apply one independent, uniform invertible affine map to all these objects. Primes indicate relabelled sets. Postcomposition preserves the seed. With probability at least a constant $`\kappa\gt0`$, at least $`a=(t-1)2^t+1`$ rows have for each $j$ some

```math
x_{ij}\in K'_i\cap H_j,\qquad J_{x_{ij}}(R')=1.
```

This is (8). Its lower bound is uniform for fixed lists, so also holds after averaging over them. Choose $L$ depending only on the fixed parameters and the desired row count $a$. The private sets can depend on all sampled rows and the background. The common-map proof covers all sufficiently large subsets before any of these choices are used.

## Trying to break a threshold

Consider one retained row and remove its point designated by an observer. The prospective loser contains the background and the rest of that row's witness. Any falling slot must contain the point. Wires and short ORs cannot fall by the way it was chosen. A different short slot can fall only if at least two points of the sparse witness are present.

Except with probability $`o(1)`$, every support $S$ of size $`d\gt D`$ contains at least $`ud/2`$ background points. The binomial lower tail is at most $`e^{-ud/8}`$ per support, summed over at most $`tm`$. Thus a falling long slot would have to contain strictly more than $`ud/2`$ witness points, forcing $`d\le2k/u`$. These two necessary intersection events are the exceptions below.

For one slot and row let $`Z=|S\cap W'_i|`$. Conditional on the original object choices, the affine map acts uniformly on ordered pairs of distinct elements. Hence

```math
\mathbb E[Z(Z-1)\mid R,Y_1,\ldots,Y_L]
=\frac{d(d-1)|W_i|(|W_i|-1)}{m(m-1)}
=O(d^2/k^2).
```

For a short exception the factorial count is at least two. For a long exception it is at least $`u^2d^2/8`$ eventually. Either exception indicator $E$ has mean at most $`\eta=O_u(D^2/k^2)`$. This step needs only two-point uniformity, even when the witness was chosen using the whole background.

**Independent check on selection.** Put $`Z_0=|S\cap Y'_i|`$ for the original row. For $`d\le2k/u`$, $`\mathbb E Z_0^4=O_u(1)`$. Bound by the fourth moment of the count of evaluation hits, grouping four indices by their number $r$ of distinct arguments. The contribution is $`O((kd/m)^r)`$ by interpolation through order four. This uses the original row law without any conditioning on success in (8).

Expose all randomness except the lists. For one observer and row the conditional chance $B$ of any exceptional support meeting its listed original row is bounded by

```math
q_j B\le 4h_0\sum_{\mathrm{slots}} E Z_0 .
```

Indeed the necessary point lies in the **original** row as well as the private witness. The sum covers the at most $`q_j`$ nonsingleton slots of relevant sizes. With $`T=\sqrt k`$ one has $`T^3 E Z_0\le T^4 E+Z_0^4`$ by splitting at $T$. Therefore

```math
\mathbb E B\le4h_0(T\eta+O_u(T^{-3}))
=O_{u,t,\sigma}\left((\ln m)^2/\sqrt k\right)=o(1).
```

The slot count cancels the factor $`1/q_j`$ even for panels almost full of singleton wires. This proof allows arbitrary dependence between $E$ and $`Z_0`$. The sharper estimate (12) in the pin also checks out. For $`M=\lceil\ln m\rceil\le c`$ the probability of $M$ evaluation hits is at most $`\binom{k}{M}(d/m)^M\le(O_u(1)/M)^M`$, negligible after the union bound over $`Ltm`$ tests. On this cap use $`M E`$ in place of $`E Z_0`$, giving $`O((\ln m)^3/k)`$ for (12). Neither argument conditions on (8) when exposing the lists.

## Getting the same loser

The [positive comparison](inputs.md#the-one-sided-positive-comparison) gives $`g(R'\cup U')=0`$ except with probability tending to zero. Here the joint law remains a product of the two original laws after the common affine relabelling. The bound concerns a circuit with all inputs in $`R'`$ pinned to one, so it still uses at most $`n^A`$ gates. The premise $`g\le h`$ applies on the entire cube.

There are only $`tL`$ row and observer pairs. Removing all exceptional outcomes and the control failure leaves positive probability in (8). Retain $a$ successful rows. For any assignment $`f:[a]\to[t]`$, delete from $`X'`$ the private sets of unused rows and the point $`x_{i,f(i)}`$ of each retained row. The result $`N_f`$ loses because no row type survives. Each retained witness loses just its designated point and the background stays. All these words are below $`R'\cup U'`$, so monotonicity keeps the control zero. The slot comparison therefore gives

```math
F_{f(i)}(W'_i)\le F_{f(i)}(N_f),\qquad g(W'_i)=g(N_f)=0 .
```

Among $a$ winning answer vectors at most $`2^t`$ colors occur. At least $t$ distinct row indices have one color, including when $`t=1`$. Assign one of them to each observer, extending to a single $f$ arbitrarily. Any one of these witnesses as $P$ and this $`N_f`$ as $N$ satisfy every desired inequality. This proves (3) with no restrictions on correlations between the panels.

## Frozen challenge, controls and coverage

**First test.** I tried panels with disjoint or overlapping holes, additional pair tests, shared stars and high thresholds. Separate negative witnesses could require incompatible deletions. In [the exact example](panels.py) take $`m=257,k=4,c=2,t=2`$ and $`\sigma=1/4`$. The five witnesses are four consecutive points starting at $`0,8,24,32,72`$. With background $`\{80,96,104\}`$ these are the only qualifying supports in the union, verified by exhausting the nonconstant four-term progressions. The OR of the remaining progressions is a positive control below $h$ vanishing throughout this interval.

One panel omits singleton offsets zero and two from each witness. The other omits offsets one and three. Each adds five ORs with one common background point, a pair AND and three overlapping count tests, for $`m-1`$ slots. Their combined singleton wires reveal every input. Consequently simultaneous dominance of the two **data vectors** would force containment of the winning word in the losing word, which is impossible.

Across the 32 deletion maps, exactly 160 of 320 individual data comparisons pass, precisely those designated by the maps. The five winning data vectors within each panel are incomparable. For each of the 1,024 joint assignments of Boolean answers to the witnesses, take the least increasing extension on each panel by OR over high answers forced from below. The same-color construction always gives a common losing word even for these least extensions. A second exact affine test at $`m=13`$ gives the probability of an exceptional pair as $`9/26`$, changing to $`13/32`$ after conditioning on a uniform listed singleton hitting the original row within the slot. These are finite diagnostics, independent of the asymptotic parameter schedule.

**Formal checks.** [Subsets.lean](Subsets.lean) proves `privateDeletion` from a minimal row cover, `oneSlot` from marginal moment bounds, and `cancelSlots` from these bounds and the conditional list union inequality. I also replayed the pinned `Colors.lean`, `Slots.lean` and `Thin.lean`, with their earlier `Pivot.lean` dependency. These cover the deterministic color, threshold and list-count steps. The asymptotic estimates and their instantiation remain hand proofs. The three new declarations each report only `propext`, `Classical.choice` and `Quot.sound`. [Replay](replay.sh) extracts the parent sources by revision and uses Lean 4.19.0 with mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
sh programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-subsets/replay.sh
```

**Prior exposure.** I previously reviewed K3, partitions, matching, signed gates, native projections and ranks, covers, distance, movement and the common-rank argument. I knew related directed-gap, polynomial-image and counting methods. I recorded that background before looking at new sources for this assignment. This was a returning reviewer session.

**Premises and attribution.** The input checks rederive the needed parts of the earlier row, embedding and positive comparison arguments. I use elementary finite-field interpolation, linear algebra and probability, including the usual binomial lower tail. No conjectural lower bound or unverified paper result is required. [Kardeş v1, section 3 before (3)](https://arxiv.org/pdf/2612.00464v1#page=6) specifies the seed. [Cavalar, Kumar and Rossman v2, Definition 2.2 and Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=6) compare one random polynomial image with an unbiased product law. The input check needs the union of a fixed number of rows and a small fixed product density. [Aldridge v2, Lemma 4](https://arxiv.org/pdf/1801.08590v2#page=2) gives the shared OR correlation. [Tran, McMorrow and Scarlett v1, Theorem 1](https://arxiv.org/pdf/2607.14448v1#page=3) counts tests for identifying a random set. Here the issue is simultaneous ordering of a fixed number of Boolean answers.

**Priority is open.** I checked the shared program, history and public indexes for overlapping threshold readouts, polynomial images and private sets, read the cited primary statements and sampled references and citing work for Aldridge and Cavalar et al. under both preprint and journal identifiers. Historical vectors were stale. Coverage includes S2AG CS from 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv through July 2026 and arXiv updates through 2026-12-25. The graph did not resolve the Kardeş citation neighborhood, and the Aldridge record lacked references there. I compared the indicated preprint versions without auditing later editions.

**Scope.** The verdict covers only this seed comparison. It gives no equality of panel data, claim for arbitrary positive preprocessing, application to the physical prefix or change in negation budget.
