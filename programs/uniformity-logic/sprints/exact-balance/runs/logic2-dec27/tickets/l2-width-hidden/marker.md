# One hidden marker on true square histories

WIDTH · [Geometric construction](stretch.md) · [Fixed-winner test](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#tests-and-scope)

## Separation

Fix the [universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and the [one-isolate square](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). There are infinitely many arithmetically easy **accepted** sizes $`n=2cs^2`$ with common head movements on every legal inner prefix and interaction width $`w=O(\log n)`$ for which the following holds.

Two distributions on actual balanced graphs produce **identical joint laws** of every set of up to $`k_0=\Omega(n^{1/(8d)})`$ named centres, including all row comparisons. They even agree if each cell's true time is revealed at every queried name. Yet the root name of one specified timer mark, indexed in order from the cut, has disjoint distributions. The two distributions give different deterministic values to one geometric digit at that very mark. There is a separate example of the same digit and root separation on a row carrying an actual select instruction.

Moreover, on a mixture of the graphs, there is no positive local identification of that mark of the following kinds at the small observation cost. These statements include procedures chosen **after** seeing the local laws.

* No positive observation of at most $`k_0`$ names retaining a candidate root can pin the correct conditional horizontal rank after all single-name refinements.
* No sums of nonnegative local weights of this arity can consistently choose a named root for every horizontal position of that one row, using the conditional unit property and horizontal joins specified below. This holds even with the time given, and uses only checks through $`2k_0`$ names on the mixture.

This separates the proposed site-selection operation. It does not rule out testing the existence of a history without selecting those sites.

## The laws and their cost

Use the observed induced balls of radius $`R=10c(W+5)`$ on the fixed names, including all boundary edges. Require name one to be the sole isolate and the first half to be precisely the winners among queried names. Use the full queried-root preorder of the [reviewed test](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#tests-and-scope). There is no inventory. Every outcome below comes from a single graph satisfying **all** the votes, so also passes the simultaneous extension and support conditions.

Use the [long nested stream](https://github.com/amcnamara/research-complexity/blob/79497682bdd3452c92151649c11e0cef48aa0798/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-history/cost.md#a-long-nested-stream) in its positive mode, $`m\ge1`$, $`N=2^m`$, $`a=m+\lceil\log_2(m+1)\rceil+c_1`$. The initial input is the mode bit followed by $m$ ones. Each counter pass is complete independently of carry. Write $N$ independent bits and later read them in reverse, accepting on even parity. This fixed table has $`2^{N-1}`$ accepting choices. Pairing a push with the corresponding pop and taking neighbouring groups gives width $`O(m)`$ including counter passes and time edges. Complete the unused suffix by stays. When constructing the graphs we may fix the all-zero execution, including the actual physical choices of records. Thus the obstruction already occurs at fixed machine payload.

Let $1y$ be the binary expansion of the [clock guess](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#exact-outer-times) $j$, with $y$ the validated frame. We have $`\log n=\Theta(m)`$ and $`s=2j+4+(j+2)^d`$. Use [the moving packets](stretch.md) with

```math
 g=\lfloor j^{1/4}\rfloor,\qquad P=1,\qquad
 B'=2^{B+1},\qquad k_0=\left\lfloor\frac{g-2}{2B'}\right\rfloor ,
```

where $B$ is its constant per ball, including the optional revealing name pairs. The enlarged constant $`B'`$ bounds the union of switch indices on **all branches** of the binary tree for one fixed name. Take $m$ sufficiently large. First set $`t_*=\lfloor j/2\rfloor`$. During the guess at time $t$, each timer and the data tape have marks in columns one through $`t-1`$, with their heads at $t$. The unused work tapes are blank there. Begin was the first transition. The rectangle has width $`(2g+1)L=O(j^{3/4})`$ and half-height $`96g`$. It fits starting at column $`\lfloor j/8\rfloor`$, strictly inside that homogeneous marked region in every affected row and away from the sign diagonal. All constants are effective, for example the width is at most $`12\cdot10^7 j^{3/4}`$ for $`j\ge1`$. Use the central $`x_*`$ in the [digit calculation](stretch.md#one-geometric-digit). It is a fixed index for that instance, independent of the sampled bits. Its timer mark is the $`x_*`$-th from the left starting at one. These nonblank markers are subsequently traversed by the real physical heads.

For a separate construction choose $`t_*`$ at a select tick of a simulated step. The pre-hold time is at most $`2j+3+C(j+2)^6`$ with $`d=6+C`$. The spare rows and a blank interval starting beyond $`t_*+96g+2`$ fit with the same width for large $j$. No one-sided head from the origin can have reached this interval. The sign is positive there. This gives a hidden position at an indexed selection, with the distinction in the root and geometric digit. The constant row tag itself can be read elsewhere. The example at this time makes no claim to hide a simulated write in the blank suffix.

## Agreement even with distant observations

In either construction take the two uniform laws on switch strings of opposite parity. Each fixed set of $l$ named balls can be read by a decision tree of depth at most $Bl$ in the switches. Along a path repeated requests use the same value. Each leaf fixing $u$ distinct bits with $`u\lt g`$ has exactly $`2^{g-u-1}`$ completions of each parity. This follows by toggling one unused bit. All comparisons and extra time readings are deterministic from the names and observations. Hence the laws agree even through $`2k_0`$ centres. They agree on restrictions and all affordable positive conditional tests, also when the next centre is chosen from the preceding answers. The proof does not multiply separate distributions for different rows. It uses the very same switch string in every lookup.

At $`(x_*,t_*)`$ the root belongs to the central packet whose original index was $`x_*-\sum_i z_i`$. The possible root names at opposite parities are disjoint. The physical digit is one on one parity and two on the other. Therefore even an arbitrary function of the entire common local-law table cannot always recover the original name distribution or the original full-letter distribution at that coordinate. This is an exact separation between two sources of the observations, independent of computational time. Even with random output the larger of the two total variation errors for either task is at least $`1/2`$.

## A conditional rank is not pinned

For this and the next argument use the uniform law on **all** switch strings with the optional single-query tests of the individual bits. Fix a full positive transcript on up to $`k_0`$ names including the proposed root. Even for an adaptive transcript, its requests are now fixed. The event giving these answers depends on at most $`B'k_0`$ switches, by the union bound on decision-tree nodes. An index unused on just one branch of an auxiliary tree would not suffice for this step.

Row membership is fixed. At the distinguished row a root outside the central list cannot have rank $`x_*`$ in conditional mean on all single-name refinements. The central list contains this target strictly in its interior for all displacements. Packets transferred between right and left blocks need one additional check, since they can lie on opposite sides of the central list in different outcomes. If a candidate is such a packet, query its pair's switch to fix the side. The resulting conditional position is strictly to that side. For any other outside packet the side is already fixed.

For a central packet of original column $y$ the horizontal rank from zero is $`y+\sum_i z_i`$. Choose an index unused by the **whole transcript**. This bit remains fair and independent of all the others conditionally. Adjoin the name revealing this bit. Its two bit classes give conditional ranks differing by exactly one in expectation. Further details of that name can be averaged out. Therefore the supposed rank cannot equal $`x_*`$ on every permitted refinement. This proves the assertion even when the candidate and transcript were chosen with full knowledge of the family.

The rank in this test is measurable in **conditional expectation** at small extra cost. For a retained root sum the indicators of tied roots before it in horizontal order, over all names. Each summand can be tested with a bounded number of the [comparison strips](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#what-a-comparison-determines) of length $`2\lceil\log_2(6s+1)\rceil`$, inserting the first root with conditional unit mass. On these genuine squares it gives the actual comparison. Thus the expectation is computed from the same named laws. There is one extra persistent name in the disputed refinement, plus $`O(\log n)`$ temporary centres used afresh for each summand. No numerical column or full row is queried. For large instances that reserve fits between $`k_0`$ and $`2k_0`$.

## A stronger obstruction to a positive coordinate system

Consider a proposed row reconstruction by positive local weights. For each column $i$ allow a finite sum $`S_i`$ of terms $`c_e{\bf1}_{E_e}`$ with $`c_e\gt0`$. A term specifies a proposed root name at the distinguished time and a visible transcript $`E_e`$ on at most $`k_0`$ names including it. Auxiliary searches, extra names and test outcomes can be expanded into such terms. The coefficients may depend arbitrarily on the local-law table. Require the following properties.

1. $`\mathbb E[S_i\mid E]=1`$ under every positive external transcript on up to $`k_0`$ names, including the empty transcript. This is the unit identity used to discard a reading while preserving an overlapping external event.
2. The selected names are checked roots in the specified row. At zero they have $X$. For consecutive columns, any two terms with positive joint mass give actual horizontal neighbours in order. These are support requirements on joint readings. The local move is determined by the ball and its terminal name.

Here there is a genuine common probability space, even though it is not part of the data supplied to a test. Expanding one copy of $`S_i`$ term by term and using condition 1 on each transcript gives

```math
 \mathbb E[S_i^2]=\sum_e c_e\Pr(E_e)=\mathbb E[S_i]=1 .
```

Thus $`S_i=1`$ on every graph in this finite support. This is an ordinary zero-variance argument **on the underlying mixture**. It assumes no positive semidefinite moment axiom on general local laws. All mixed terms used in the equality involve at most $`2k_0`$ names.

On any of the graphs there is now a positive term at each column. By condition 2 every positive term at zero selects the actual first root. Induction on consecutive columns forces every positive term at the target to select the actual target root. This contradicts the preceding rank test on a positive target transcript. Equivalently, changing one unused bit while fixing its entire transcript moves that central root by one.

The same reasoning excludes a single positive normalized selector required to choose the actual targeted site on the genuine graphs, or required to certify its conditional rank term by term. The argument using all columns derives this faithfulness from local overlap tests. No uniqueness axiom for separate terms at the same column is needed.

## Limits

Preserving a site across refinements costs more here than evaluating a known machine field. For example, all the timer marks in the interval have the same symbol. In the second construction the indexed select tag is identical along the row. Neither example gives a wrong transition or false acceptance. The graphs themselves admit a lift with numerical columns if their latent choices are kept. What fails is the local weighted reading with the stated normalization and compatibility, even allowing the weights to depend on the law.

For this family $`w+\lceil\log_2 n\rceil=O(\log n)`$. Every fixed multiple, including a constant number of simultaneous temporary strip measurements, eventually fits inside the obstruction range. Yet a size algorithm simply inverts $`n=2c(2j+4+(j+2)^d)^2`$, checks the frame and reads the mode bit. Acceptance in that mode is immediate by choosing all zeros. This takes polynomial time in the numeral length after counting the size. The marker lower bound therefore does not price unrestricted size decision.
