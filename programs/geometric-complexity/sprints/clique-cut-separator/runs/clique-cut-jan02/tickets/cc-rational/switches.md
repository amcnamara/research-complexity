# A single pair array can require exponentially many splits if every hidden law must be respected

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author method obstruction and adaptive comparison on the [registered grid](../../../../MODEL.md). This uses the parity ambiguity directly. There is **one input**. All computation may see every bit, use arbitrary discontinuities and real coefficients, and choose unrelated denominators. The additional requirement under test is compatibility with the hidden law.

## Decision

For a nonnegative submeasure $\nu$ on masks let $`f_\nu(X)=\sum_A \nu_A g(|A\cap X|)`$. A split is a list of nonzero such functions adding to $F$. It is compatible with a law $\mu$ if there exist nonnegative measures $`\nu_i`$ adding to $\mu$ with $`f_i=f_{\nu_i}`$ on all words. **The measures may change** with the realization. The functions of the word are fixed for a given split. This allows fractional allocation of every mask. It does not require a partition of the support.

Require a rational proof for each piece as in [the separate identity](adaptive.md#result-and-cost-model) at `4affb93125513dbc92c6ca9140d6864814a57889`. Thus at each positive value some identity $`f_i Q=P`$ on the word cube has sums of squares on the right and in the denominator, with $Q$ positive there. Different words can use different tests. No regularity in any observed quantity is required.

For all sufficiently large $r$ there is a full-support genuine input and a finite family of its realizing laws with these properties.

* A single split compatible with every law in this family cannot have short rational proofs. **Even allowing a menu** from which each law chooses a compatible split, at least $`2^{\Omega(r)}`$ splits are necessary if all the proofs are short.
* Allow a dictionary of individual functions, with arbitrary nonnegative real reweighting and recombination to obtain each law's split. Its length must be at least $`2^{\Omega(r^{2/7})}`$. With a second parameter choice the bound is $`2^{r^{1-o(1)}}`$ against every quasipolynomial expanded budget.
* On the very same examples a **polynomial** input test can choose *one* substitute law, certify its losses separately, preserve all ties and pass the input. A common winner and the exact word losses can survive changing the hidden allocation.

For the first parameters, short means base degree $`o(r^{1/7})`$, **or** $`\exp(o(r^{1/7}))`$ distinct ordinary multilinear monomials in the bases per identity. Either cost convention works by itself, including arbitrary sharing within one identity. This is not a lower bound on the cost of generating a split from arbitrary advice, or on unrestricted separation. The required answer to the registered test is independent of which of the hidden laws was used.

## Many indistinguishable laws

Take $`m=1+256t^2`$, $`q_0=65536m^2t`$, $`q=2q_0`$ and the largest $t$ with $`5mq\le r`$. Then $`t=\Theta(r^{1/7})`$. Write $`L=\lfloor r/(5q)\rfloor\ge m`$, $`Lq=\Theta(r)`$. Use a loopless multigraph on $q$ vertices with degree $`4L`$ and $`E=2Lq`$ edges with distinct labels. We need two properties.

1. Disconnecting the graph costs at least $`2L`$ edges.
2. Every cut with one side of size between $`q/4`$ and $`q/2`$ has at least $`Lq/256`$ edges.

Use $L$ parallel copies of a cycle, then $`2L`$ independent uniform perfect matchings. The cycle gives property 1. For a fixed side in property 2, in each of the first $L$ matchings expose $`q/16`$ pairs by taking an unmatched vertex on that side and revealing its mate. There is always such a vertex and conditional probability at least $`1/4`$ of crossing. Thus for the number $Z$ of observed crossings,

```math
 \mathbb E 2^{-Z}\le (7/8)^{Lq/16},\qquad
 2^q\Pr[Z\le Lq/256]\le 2^{q+Lq/256}(7/8)^{Lq/16}\lt1
```

eventually. The union bound proves existence. The constructive test below accepts every graph of this format and needs no search for a graph with large cuts.

Give each vertex a disjoint block of $`2m`$ data labels. Give each edge four more labels arranged in two signed pairs, called $U_e$ and $V_e$. Use the same letters for the plus bit minus the minus bit in a mask. Reserve a common core of $`r-2m-8L`$ labels. These sizes are nonnegative eventually, and the total fits since $`(2m+8L)q\le2r`$. Order the two endpoints of each edge.

For each sign pattern $`\sigma\in\{-1,1\}^E`$ take a uniform vertex $v$. Include its block and the core. Each incident edge contributes one choice from each of its two pairs, with $U_e$ a fair sign and

```math
 U_e V_e=\sigma_e(\mathbf1_{v=i}-\mathbf1_{v=j})\qquad(e=(i,j)).\qquad (1)
```

All nonincident edge labels are absent. Only pairwise independence of the incident $U_e$ is needed. Use $`N=2^{\lceil\log_2(4L+1)\rceil}`$ seeds at each vertex, assigning distinct nonzero binary linear forms of a uniform seed to the incident sign bits. Two distinct forms are independent by linear algebra over the two-element field. This gives exactly $`qN=O(r)`$ equally weighted rows with repetitions allowed.

Pair data are independent of $\sigma$. Given the vertex, every single incident choice is uniform, and any choices from distinct edges are independent. For the two pairs on one edge, the endpoint probabilities are equal and the signs in (1) are opposite, giving every joint sign pair the same unconditional probability. Core and block readings use only the vertex and single sign means. Denote the common integer sum of row pair indicators by $`Y_*`$.

Use the grid input

```math
 Y=2^{16r}Y_*+\sum_{|A|=r} e_A . \qquad (2)
```

The entries have $`O(r+\log r)`$ bits and fit the fields with room for cancellations. Every uniform row in the sum adds one copy of its pair indicator. Each resulting law $`\mu^\sigma`$ has full support, and the uniform component has mass $`\epsilon\le2^{-13r}`$ after normalization. We may keep the two sources tagged in a proof. Any decomposition of the combined measure can be lifted to a tagged decomposition by splitting the allocation at each mask in proportion to its two contributions. The same argument also works with no uniform term.

## What one piece reveals

The mass of a piece is its value at the empty word. Divide by that mass. The normalized function determines every singleton probability by the losses at one label, then every pair probability by the losses at two. Thus it fixes the probabilities $p_v$ of one designated data label in each block and the signed edge readings $`s_e=\mathbb E U_e V_e`$.

Call a realization of this normalized piece good if at most $`\eta=2^{-8r}`$ of its mass comes from the tagged uniform part. Write $w_v$ for the normalized piece's clean mass at vertex $v$, without renormalizing the clean part. Then for each edge from $i$ to $j$,

```math
 |p_v-w_v|\le\eta,\qquad
 |s_e-\sigma_e(w_i-w_j)|\le\eta . \qquad (3)
```

No conditional independence in the piece is needed. Equation (1) holds mask by mask. If good realizations exist for a set of patterns, **every edge whose sign varies** on that set has $`|p_i-p_j|\le3\eta`$ by comparing (3) at opposite signs. Within a connected component of the varying edges, in any one good realization the $w_v$ differ by at most $`(3q+2)\eta`$ along paths.

Suppose there are $q_0$ vertices $I$ in one such component with $`a=\sum_{v\in I}w_v\ge1/3`$. Restrict the word to free choices in these blocks, one fixed selected label in **each** other block and no other selected labels. All the other clean losses vanish. Divide the normalized piece on this subcube by $a$. The result differs uniformly from $`G=q_0^{-1}\sum_{v\in I}g(J_v)`$ by at most

```math
 3r^2\eta(1+q_0(3q+2))\le2^{-4r}
```

eventually, by replacing the weights on $I$ by their mean and bounding the tagged loss. Here $J_v$ is the hit count on that block. In particular the word with no free labels selected has positive value.

An identity covering this word now contradicts [the product estimate](blocks.md#the-product-retains-a-negative-sign-under-every-short-square) at `c3c4a716ad809f0fd14d18a2c1cff8d7c5d2149d` if its bases have degree at most $t$ or use at most $`2^{t/2}`$ distinct ordinary monomials. Indeed in the sparse case retain a common random $m$-subset per block to kill all monomials of larger degree, as in that proof. Fixed ones and zeros cannot increase the count. After rescaling the numerator, $`\|P-GQ\|_\infty\le 2^{-4r}\|Q\|_\infty`$ on this restriction and $Q$ is nonzero. The [quantitative form](menus.md#a-quantitative-form-of-the-product-obstruction) at `9413301a6e653de9abb7ffb0d2cd34de5e999423` gives

```math
 0\le \Lambda(P)\le
 \big(-2^{-2mq_0}/1024+2^{mq_0-4r}\big)\|Q\|_\infty\lt 0 .
```

This is the step preventing an arbitrarily large number of independently rescaled tests from repairing a compatible piece.
## Counting compatible choices

**Whole splits.** Suppose a single split covers more than $`2^{E-Lq/256}`$ sign patterns. Fewer than $`Lq/256`$ edges have constant sign on them, since each fixed sign halves the possible count. The varying graph has a component of size greater than $`q/2`$. Otherwise a component or a union of components has size in $`[q/4,q/2]`$, by accumulating components smaller than $`q/4`$ if necessary. This contradicts property 2. Fix $q_0$ vertices $I$ in the large component.

For each covered pattern fix a compatible allocation. Piece masses are independent of pattern and sum to one. In any one allocation the pieces not good have total mass at most $`\epsilon/\eta`$. Discard pieces failing in **any** of the allocations, of total mass at most $`2^E\epsilon/\eta\lt1/12`$. For the first allocation the clean mass on $I$ is $`(1-\epsilon)/2\ge5/12`$. Thus at least one retained piece has $`a\ge1/3`$ after normalization. Apply (3) across the covered patterns and the product contradiction on this piece. Consequently covering the whole family takes at least $`2^{Lq/256}`$ splits.

**Reweighted dictionary.** In each pattern's split at least one piece has a good realization. A particular normalized dictionary entry cannot have good realizations in more than $`2^{E-2L}`$ patterns. Otherwise the varying graph is connected by property 1. In a good realization take the $q_0$ vertices of largest clean mass. Together they have at least $`(1-\eta)/2`$, giving the same contradiction. At least $`2^{2L}`$ dictionary entries are necessary, even with no limit on reuse, zero weights or changes of allocation for each pattern.

For the second dictionary bound use $`t=\lfloor 2^{\sqrt{\log_2 r}}\rfloor`$, with the same definitions of $`m,q,L`$. Now $`q=r^{o(1)}`$ and $`L=r^{1-o(1)}`$. All fit and error estimates still hold, and $`2^{t/2}`$ eventually exceeds every quasipolynomial budget. This trades the stronger per-identity bound for the larger dictionary bound.

## A polynomial test when a substitute is permitted

Fix the positions for the data blocks, edge quartets and core, but allow **any** incidence graph with the displayed degrees. The test needs no sign pattern. Use the first parameter choice for an explicit polynomial generator. Decode the signed fields, reject a negative entry and accept zero. On the remaining inputs perform the following sufficient test.

1. Subtract $`\binom{3r-2}{r-2}`$ from each entry and divide exactly by $`2^{16r}`$, failing the branch if the results are not nonnegative integers.
2. For each edge read its endpoints as the two blocks with positive residual pair entry between a designated data label and the plus label of its first pair. Verify the incidence counts and orient by increasing endpoint. Generate the $qN$ masks above with all signs positive, assigning seed forms by increasing incident edge index.
3. Compare the sum of their pair indicators with the entire residual input. Accept on equality. For the version with no uniform component, omit its subtraction and match the corresponding scale.

Correctness follows directly from the equality check. For (2) the readout succeeds by the uniform single sign at each endpoint. The chosen masks use the pure identities of [the model](../../../../MODEL.md#an-alternative-to-reconstructing-the-law). The normalized uniform component has loss $`1-j/3+zj(j-1)/2`$ at word size $j$, where $`z=(r-1)/(3(3r-1))`$. Its discriminant is negative since $`1/12\le z\lt1/9`$ and $`(1/3+1/18)^2\lt1/6`$. Completing the square gives a rational positive combination of ordinary squares with denominator one. Thus (2) has a split of $`O(r)`$ pieces with base degrees at most three. That split need only agree on losses. It may disregard how an alternative law would allocate its hidden masks.

For an explicit cost let $w$ denote the field width and $k=3r$. Form the binomial by Pascal addition. All integer operations can use $`O(w+k)`$ bits. Endpoint tests, the deterministic form choices, mask construction and all pair counts fit in $`O(k^5)`$ such operations even with direct scans, using integer comparisons for the parameter choices. Thus $`O(k^5(w+k)^2)`$ Boolean gates suffice by schoolbook arithmetic, with polynomial time and output bits to generate them. The pure square lists also fit since there are $`O(r)`$ masks and $`O(k^3)`$ triples per mask. Uniform normalization and rational weights use polynomial bit lengths. Use cube constraints on all bits and wires, three inequalities per AND, equations for NOT and output one. The resulting lift has $`O(k^5(w+k)^2+N_{\rm grid})`$ inequalities for the branch including the input cube, where $`N_{\rm grid}`$ is the registered bit length. The all-encodings statement follows by subtracting the fields first.

Negative entries and strict violations never pass. The branch accepts only genuine inputs, including ties, and can reject free inputs. It does **not** include every required input. In particular these bounds on hidden-law compatibility have no implication requiring exponential cost for a separator, an arbitrary choice of substitute law or a redesign of the added body.

## Coverage

Run `python3 -B switches.py` with [checks.py](checks.py) present. On four vertices the script checks 64 parity patterns, 6,144 signed readings, reconstruction with fixed positive signs, and 4,096 data words. The symbolic multiplication by the uniform scale and the finite matching estimates are additional controls. [Switches.lean](Switches.lean) checks the opposite-sign error bound, the weighted selection of a retained piece and the error of replacing weights by their mean. Use the [Lean command](blocks.md#verification-boundary) with `Switches.lean`. The three printed declarations report only `propext`, `Classical.choice` and `Quot.sound`. The family, counting argument, probability estimates, tensor application and gate costs are hand derivations. This is a method result awaiting independent review. Priority remains open.
