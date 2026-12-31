# What a single fiber over the hit average forces

**AMPLIFY · structural lower bound · author candidate.** This tests the remaining option in [Independent single-hit tests](https://github.com/amcnamara/research-complexity/blob/fde57993faf24aaa0849adb92c8a1829aeee3098/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-amplify/independence.md). Can arbitrary hidden inequalities enforce independent choices on shared bits while permitting translations to change?

**Obstruction.** Even one whole fiber over a positive mixture of the intended winners forces the exact test back down to the target. On the shared bank with the [sprint's sparse columns](../../../../SPRINT.md), a positive exponential rate of independent choices forces a loss bounded away from zero in some such fiber. This holds for the explicit law with uniform selector and then uniform sparse single hit. The translations on **every atom** may change with the entire test. The quantitative statement allows missing gaps of small total weight.

The direct sum on fixed coordinates in the first note would cost at least $`p\binom m2`$ physical inequalities for independent calibrated tests on $`p`$ selectors and $`m`$ bits. At the balanced split that would exceed every subcubic budget. This note rules out forcing that independence by tests required to be valid across the indicated fiber. It gives no cubic bound from one favorable representative of each output.

## Why a hidden test must pay

Let $`C`$ be the target on the chosen common face, $`Q`$ the corresponding addition and $`R=C+Q`$. Common projections are allowed. Work with **any** lifts of the two summands of the support difference, $`R`$ and $`Q`$. Write $`K`$ for their product after face equations, with outputs $`(y,q)`$. Use the affine reading $`(x,q)=(y-q,q)`$. For every $`x\in C`$ and $`q\in Q`$ the fiber $`K(x,q)`$ is nonempty. The product uses the original $`a+b`$ physical inequalities, including if the lifts are unrelated. It is used only to test a lower-bound implication.

Let $`f`$ be any affine function of **all lift variables**, nonnegative on the fibers for $`C\times Q`$. It can depend on the test and need not be a price reading. Choose a finite law with positive masses $`\mu_v`$ on intended hits $`x_v`$ and any $`q_v\in Q`$ per hit. Write $`(\bar x,\bar q)`$ for the mean of $`(x_v,q_v)`$. Suppose

```math
                  f\le \eta\quad\text{on } K(\bar x,\bar q). \qquad (5)
```

**Affine consequence.** There are nonnegative affine functions $`g`$ on $`C`$ and $`s`$ on $`Q`$ with

```math
 f\le g(x)+s(q)\ \text{ on }K(x,q),\qquad
 g(\bar x)+s(\bar q)\le\eta.                                    \qquad (6)
```

Indeed apply affine Farkas to (5) on the feasible polyhedron with the mean equations. The difference $`\eta-f`$ there is a nonnegative constant plus a nonnegative combination of slacks and signed multiples of the equations. On the product retain the signed multiples of the mean equations as an affine function of $`(x-\bar x,q-\bar q)`$. This gives an affine majorant of $`f`$ on all fibers with value $`\eta`$ at the mean. It is nonnegative throughout $`C\times Q`$. Subtract the minimum of its $`q`$ part from that part and add it to the $`x`$ part, giving (6). Equivalently it suffices to use the product slack affine hull and the equations. Bounded fibers, simplicity and strict feasibility are unnecessary.

At $`\eta=0`$ it suffices even to know $`f=0`$ at a **relative interior** point of that one fiber, since a nonnegative affine function then vanishes throughout it. Each hit satisfies $`g(x_v)=s(q_v)=0`$. Suppose for each disjoint atom $`x'`$ there is just one used translation $`q_v`$ and some preimage in $`K(x',q_v)`$ with positive loss. Then $`g(x')\gt0`$. Thus one true target face contains all the hits and excludes all the disjoint atoms. The quadratic bound (1) of the first note applies on every fixed affine correlation encoding. Neither the chosen translations nor preimages must agree across tests. The observation concerns only the hit and disjoint conditions, with no inference about double-hit calibration.

## A quantitative test on one shared bank

Use $`p`$ selector labels and $`m=4h`$ common physical bits with $`h\ge4`$. At selector $`i`$ let $`c(i,B)`$ be the one-hot correlation atom with local data support $`B`$. Permit a fixed permutation and complementation of bits at each selector. Name the local bit positions by their physical indices after permutation. Complements remain in the map $`c`$. Any other bits are fixed per label. Use a common affine projection if desired. The target contains all these atoms, including words larger than $`h`$.

Choose arbitrary nonempty masks $`A_i`$ on the bank. Define

```math
 H_i=\{B:|B|\le h,\ |A_i\cap B|=1\},\qquad
 \mu_{i,B}=\frac{1}{p\,|H_i|}\quad(B\in H_i).
```

Use (5) at this mean with one arbitrary $`q_{i,B}`$ per hit. If $`r`$ is the unique hit of $`B`$, choose **any** witness in $`K(c(i,B\setminus\{r\}),q_{i,B})`$ and write $`d_{i,B}`$ for its $`f`$ value. A single witness reaching unit loss suffices for that deletion. Define its shortfall and the ordered conflict count by

```math
 \epsilon=\sum_{i,B}\mu_{i,B}(1-d_{i,B})_+,\qquad
 L_{ij}=|A_i\setminus A_j|,\qquad
 \delta=\frac{\sum_{i,j} L_{ij}(L_{ij}-1)}{p^2m^2}.
```

**Claim.** For every choice above,

```math
                         \delta\le164\eta+\epsilon .               \qquad (7)
```

The normalization uses the actual loss at disjointness. If this loss is uniformly at least $`\gamma\gt0`$, one can divide $`f`$ and its cap by $`\gamma`$ first. The test also works under exact padding $`(Q+R,2R)`$, since it uses only the sum identity for the new pair. In particular no face of the addition has to collapse.

### Exchange of four atoms

Give mass $`1/(p^2m^2)`$ to each ordered $`i,j,r,s`$ with distinct $`r,s\in A_i\setminus A_j`$. The retained mass is $`\delta`$. For each retained choice, put $`e=\{r,s\}`$.

* At $`i`$ sample $`T`$ uniformly among subsets of the complement of $`A_i`$ of size at most $`h-1`$. Take the two hits $`T\cup\{r\},T\cup\{s\}`$ and replace them by $`T,T\cup e`$ respectively. The first new word is the designated deletion. The second can be larger than $`h`$ and only needs nonnegative loss.
* At $`j`$ sample uniformly a word $`B`$ having exactly one hit on $`A_j`$, avoiding $`e`$ and of size at most $`h-2`$. Both diagonals of the square on $`B,B\cup\{r\},B\cup\{s\},B\cup e`$ consist of hits in $`H_j`$. Exchange one for the other to cancel the change at $`i`$.

To see the cancellation, at fixed label and base the sum on the empty and double corners minus the sum on the one-bit corners vanishes on every coordinate except the physical pair $`rs`$. On that coordinate it is the product of the two bit signs, each $`+1`$ for an uncomplemented bit and $`-1`$ otherwise. At $`j`$ exchange in the reverse direction if the signs of the differences agree, and in the same direction if they differ. This preserves the four-atom sum even with unrelated base words and after projection.

Carry each old translation to its replacement, using either bijection at $`j`$. This preserves both full projected sums and the mass of **each** translation separately. In particular the first replacement at $`i`$ keeps the translation used to define its $`d`$ value.

### Paying each removal from the original law

Each of the two removals at $`i`$, separately, has marginal bounded pointwise by $`\mu`$. For a specified first hit $`(i,T\cup\{r\})`$, at most $`pm`$ choices of $`j,s`$ contribute, each with the given uniform choice of $`T`$. The resulting upper bound is $`1/(pm)`$ times the probability of $`T`$. Under $`\mu`$ the factor before this probability is $`1/(p|A_i|)`$. The argument for $`s`$ is identical.

For label $`j`$ write $`L=m-|A_j|\ge2`$ and $`S_n(k)=\sum_{d=0}^k\binom nd`$. Given the retained indices, either removed corner has point probability at most $`1/(|A_j| S_{L-2}(h-3))`$, since its base is recoverable. The corresponding conditional uniform hit probability is $`1/(|A_j| S_L(h-1))`$. Their ratio is at most $`81`$. Indeed,

```math
 S_{n+1}(k+1)=2S_n(k)+\binom{n}{k+1}\le9S_n(k)
 \quad\text{when }n\le7(k+1),
```

using $`(k+1)\binom{n}{k+1}\le n\binom nk`$. Apply twice from $`n=L-2,k=h-3`$, for which $`n\le4h-3\le7(h-2)`$. The total mass of choices with a specified $`j`$ is at most $`1/p`$. Hence each of these two removals is bounded by $`81\mu`$.

Start with $`164\mu`$. The four removals together fit pointwise, leaving a nonnegative remainder. Retain the remainder and insert the four replacements, then divide all masses by $`164`$. The resulting probability law has the same mean outputs. Lift each new point separately, using the specified witnesses for the first deletions. Nonnegativity applies at all remaining points. The average of the lift points belongs to $`K(\bar x,\bar q)`$ and its loss is at least

```math
 \frac{1}{164}\sum_{i,B}\nu_{i,B}d_{i,B}
 \ \ge\ \frac{\delta-\epsilon}{164},
```

where $`\nu`$ is the unscaled first removal of total mass $`\delta`$ and $`\nu\le\mu`$. This proves (7). The preimages used to form this average can differ from any preferred lifts of the original hits.

### Consequence for independent choices

Average over ordered pairs of labels. By Cauchy–Schwarz the mean $`u`$ of $`L_{ij}/m`$ satisfies $`u^2\le\delta+u/m`$, so $`u\le \sqrt{\delta}+1/m`$. Thus one physical mask $`A_j`$ has total Hamming distance to the list of at most $`\rho pm`$, where

```math
 \rho=2\sqrt{164\eta+\epsilon}+2/m .
```

The number of possible tuples at these caps is at most

```math
 2^m\sum_{l=0}^{\min(pm,\lfloor\rho pm\rfloor)}\binom{pm}{l}.
```

Choose the center and then the differing bits. In particular if $`p,m\to\infty`$ and $`\eta+\epsilon=o(1)`$ this is $`2^{o(pm)}`$. It remains so under a union over $`2^{o(pm)}`$ fixed encodings. For the sparse sprint $`h=\lceil24\log_2 D\rceil`$, one can use $`p=n-4h`$ selectors in one face. The obstruction applies across all label permutations, bit complements and real lift designs **fixed before the tuple**. Losses, translations and deletion witnesses can be chosen anew for every tuple.

**Boundary.** A low loss at a separately chosen preimage for each hit only ensures a low loss at the average of those preimages. The replacement average may be a different point over the very same outputs. Inequality (7) then forces variation inside that fiber if the deletion gaps hold. It supplies no count of distinct inequalities causing the variation over different fibers. A lower proof continuing this route would have to charge such variation, or use a dependent family of tests. Neither unconditional cubic size nor any decision about algorithms follows.

## Sources and checks

The local swap is the basic move for a three-way table with two-way margins, with selector as the third index. Compare [Almendra-Hernández, De Loera and Petrović, §4, pp. 17–18, Figure 3](https://arxiv.org/pdf/2306.06270#page=17) and [the journal article](https://doi.org/10.1080/01621459.2024.2310181). The comparison is local. The other fixed bits may differ between labels. The argument here keeps the entire correlation projection, charges a common sparse law with changing translations, and bounds losses in one product fiber. The earlier [mixed-fiber review](https://github.com/amcnamara/research-complexity/blob/41c0ad7ac0656dc48c13f1996df6291a1fdd28f5/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-fibers/review.md) measures affine dimension for a different family of prescribed mixed faces. This argument concerns simultaneous single-hit losses and makes no dimension inference from one fiber.

Search included the published and semantic indexes, three-way moves, binary marginal tables, fiber averages, and references and citations for arXiv 2306.06270 and DOI 10.1080/01621459.2024.2310181. Coverage dates are in [the first note](independence.md#comparisons-and-coverage). The academic graph did not resolve an S2AG corpus ID for either seed. Edition reconciliation, priority and independent review remain open.

[Mixtures.lean](Mixtures.lean) checks the two sign exchanges from the differences, the binomial estimates, coverage from the four pointwise bounds, one-coordinate mean preservation and the final shortfall inequality. All six reports use only `propext`, `Classical.choice` and `Quot.sound`. The geometry, choice of probability space, domination of the marginals and entropy deduction are hand proofs.

[Exact replay](check_mixtures.py) checks 50 swaps of each sign with 16,474 base differences, preserving all 190 physical coordinates and 2,648 translation tags. The new disjoint mass was $`25/94464`$. It also checks 4,590 volume ratios. These finite checks do not establish the asymptotic claim.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-amplify
python3 -B "$t/check_mixtures.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Mixtures.lean"
)
node graph/github_math.cjs "$t/mixtures.md"
```
