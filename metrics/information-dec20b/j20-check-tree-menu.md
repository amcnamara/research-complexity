# Independent check of the cost of using fewer variable trees

CHECK · `j20-check-tree-menu` · 20 December 2026 · start `49fb89823`. Verified [COINS (1)–(5)](j20-coins-tree-menu.md) at `653e0d793`. Before reading I knew the ticket synopsis and other cut comparisons. I recorded adversarial selector changes, overlapping supports, differing balanced partitions and the total cost of shared gates as risks. After reading I tested a separate argument by splitting the common probability mass, and a cut calculation by counting orthogonal rows.

**Verdict.** For this family and the stated nonnegative circuits, the error achievable by dropping the signal outside the heaviest $K$ labels is optimal up to an exponentially small term for polynomial size. The error is whole-law TV on the visible selector, extra bit and data together. The proof permits arbitrary new root mixtures over at most $K$ trees, even with multiple terms on each tree. It does not assign each label to a unique tree in a competing mixture.

## Signal and cut checks

Use the paths, $`H_j`$, $Q$, $`\pi`$, $`\alpha`$ and $`t_K`$ from (1)–(2). For a given balanced data cut, a random path sees a uniform binary string of the specified weight. A string with at most $`n/20`$ transitions is specified by its first bit and a subset of transition sites. The standard binomial tail count gives at most $`2^{1+nh_2(1/20)}`$ choices. The fixed-weight denominator is at least $`2^{nh_2(1/3)}/(n+1)`$ by the binomial mode. Since the entropy gap exceeds $`3/5`$, the union over at most $`2^n M^2`$ cut and path pairs after squaring the single-path probability is $`O(M^2(n+1)^2 2^{-n/5})`$. This tends to zero for each polynomially bounded list size. One successful list works for all priors, tolerances and competing trees. The list is nonuniform and has polynomial description length.

For (3) remove single-side signs and write the crossing term as $`(-1)^{x_L^\top B x_{L^c}}`$ with the crossing incidence matrix $B$ between the sides, taking parity in the exponent. The normalized matrix has entries $`2^{-n/2}`$ times these signs. Rows with equal parity coefficient vectors coincide, and the rest are mutually orthogonal by cancellation of one bit. If the binary rank is $r$ there are $`2^r`$ such vectors, each with $`2^{|L|-r}`$ preimages. The Gram blocks therefore have top eigenvalue $`2^{-r}`$. The crossing graph is a union of paths. Take alternating edges in each run of crossing edges to form a matching covering at least half the edge count in number of matched pairs. The corresponding square minor has just one perfect matching, as two would yield a cycle. This bounds rank from below by the matching size. Conversely any nonzero minor requires a matching. Consequently the operator norm on an uncovered cut is at most $`2^{-n/80}\le\eta_n`$. I use the parent's $`\eta_n=2^{-n/120}`$ below.

Descending through children of weight above $`2n/3`$ and then taking the heavier child produces the asserted balanced subtree when only data leaves have weight one. In a smooth structured circuit each contributing product above this scope passes through just one child containing it. Expand sums linearly down that branch and stop at the first gate of the chosen scope. All other factors use the complement. Combining all coefficients at each stopped gate yields a nonnegative product decomposition. Grouping multiple outputs on the same tree just sums their outside coefficients. Zero terms need no state. Fixing the selector and the extra bit preserves each product. Thus $`R\le KS`$ for size $S$ with sharing, $`R\le S`$ for separate charges, and $`R\le KD`$ for grouped networks with edge dimensions at most $D$. Unrestricted sharing of representation data between trees need not be charged as disjoint copies.

## Different cuts via common mass

Let $`\beta`$ be the prior mass of positive labels with at least $`n/20`$ path crossings on **every** chosen cut. At most one label per cut can fail, so $`\beta\ge t_K`$. Set $G$ to the signal sign on these labels and zero elsewhere. Under $Q$ the expectation is $`\alpha\beta`$, using the free uniform extra bit in the reference.

For any competing law $W$ let $`C=\min(Q,W)`$ pointwise and $`d=\mathrm{TV}(W,Q)`$. Both $`Q-C`$ and $`W-C`$ have mass $d$. On a tested fiber fixing label and extra bit write $`\lambda=\pi_j/2`$. Expand the proposal as a sum of products, each at its own cut. For each product $P$ let

```math
 C_P(x)=P(x)C(x)/W(x)
```

when the denominator is positive, and take zero elsewhere. This notation suppresses the fixed fiber. These contributions sum to $C$ there, are bounded separately by $P$ and by $Q$, and the sum over all tested terms of the mass of $`P-C_P`$ is at most $d$. These facts do not require exclusive support. Unused selector codes and zero prior labels need no division and contribute no signal.

For a term of mass $`m\gt0`$ write $`P=mab\,U`$ with $a$ and $b$ probability densities on the two sides relative to the uniform marginals. For any common $`\kappa\gt0`$ use a **term-specific** threshold $`T=\kappa\lambda/m`$ and retain the rectangle $`A=\{a\le T,b\le T\}`$. Its complement has uniform probability at most $`2/T`$ by Markov. Hence

```math
 C_P(A^c)\le 2(1+\alpha)\lambda/T=2(1+\alpha)m/\kappa .
```

On the rectangle the truncated densities each have squared $`L^2`$ norm at most $T$. By (3) the absolute retained signed mass of $P$ is at most $`m\eta_n T=\eta_n\kappa\lambda`$. Replacing the retained $P$ by its common part costs at most its lost mass, and the discarded common part costs the tail just bounded. This gives

```math
 \sum_x G(x)C_P(x)\le \|P-C_P\|_1+2(1+\alpha)m/\kappa+\eta_n\kappa\lambda .
```

Even $`T\lt1`$ or a completely empty rectangle causes no difficulty. The $m$ values sum to at most one. Summing $`\lambda`$ per term costs at most $R$ since each original cut product appears at most once per fiber. Adding the loss on $`Q-C`$ gives

```math
 \alpha t_K\le 2d+2(1+\alpha)/\kappa+\eta_n\kappa R .
```

This implies (5) with room. Choosing $`\kappa=2\sqrt{(1+\alpha)/(\eta_n R)}`$ proves (1). For the original common test I also checked (4). Each marked marginal pays its reference mass at the threshold and each table pays twice in all. Lowering the test to minus one on any marked cell makes it at most each individual rectangle restriction, including when just another term marked that cell. Simply setting it to zero could raise a negative test on another retained rectangle.

## Operational and external scope

In path order the previous bit and running parity suffice to generate the final bit after independent uniform data. One suffix circuit per state per step and a point mass on the selector cost $`O(n+\lceil\log_2 M\rceil)`$ per branch. The point masses ensure disjoint selector supports. Keep the heaviest $K$ branches and generate uniform data and bit on all others on any kept order. The latter fibers lose exactly $`\alpha/2`$ in conditional TV. Unchanged selector probabilities give $`\alpha t_K/2`$ overall. For uniform $`M=n`$ on powers of two with $`K\le n/2`$ and $`\alpha=1/2`$, TV at most $`1/16`$ therefore requires $`R\ge 2^{n/120}/1536`$. This is exponential gate or state count and only a linear lower bound in bits to index that many states. A one-tree table gives the matching exponential order. Arbitrary real parameter bit costs are outside the comparison.

On intact four-letter leaves the second bit cancels the perturbation when any site is summed away. Conditioning on the selector letters only changes the path and a global sign. Conditioning on data second bits costs no spectral factor by averaging the side second norms. The sampler retains selector parity and uses the last second bit for the final bias. The argument requires cuts to respect those paired sites. In the [earlier one-tree control](j20-coins-asymmetric-orders.md#simpler-control-and-external-scope) `329516e71` any two matching specialists could instead share one order by reading each path or cycle of their union consecutively. The pairwise path incompatibility here is essential to count one covered label per tree.

[Zhao et al. v1, Theorem A.4](https://arxiv.org/pdf/2605.12940v1#page=16) assumes that the two small specialists cannot share a polynomial-size tree representation, then conditions on their binary selector to rule out one exact tree. For the normalized branch laws the joint selector law is **half** the unweighted function in A.4. This accounts for the sum-weight convention in [their equation (3)](https://arxiv.org/pdf/2605.12940v1#page=3). Their [vtree rule](https://arxiv.org/pdf/2605.12940v1#page=6) uses the two child scopes at a product. With normalized univariate leaves and normalized weights, a law of mass one is smooth after pruning zero contributions. Indeed mass on a gate's scope is at least one by induction. Products multiply masses, and each missing binary variable in a sum child doubles that child's mass on extension. Equality forces equal scopes on positive sum branches all the way down. For $`M=2`$, fair selectors and $`\alpha=1/2`$, polynomial-size representations on one common tree would give a single tree for the joint law by adjoining the selector, contradicting TV at least $`1/8-o(1)`$. This supplies the incompatibility premise in the stated model.

[Zhang et al., Definition 3.7 and Theorem 3.8](https://starai.cs.ucla.edu/papers/ZhangAISTATS25.pdf#page=4) give an exact restructuring upper bound for a specified destination tree, with state and size exponents controlled by unions of cover labels. Here the comparison allows optimized trees, altered selector masses and fixed TV. Neither cited implication supplies this lost-mass curve. No general lower bound for signed mixtures, arbitrary combinations of different trees inside the circuit, or priority claim follows.

**Coverage.** I replayed the parent controls. [Independent Python](j20-check-tree-menu.py) runs via `python3.13 -B metrics/information-dec20b/j20-check-tree-menu.py`. It checks 720 six-site Gram matrices and 63 exact rational cases including a positive label of mass $`2^{-40}`$, spurious codes, 5,124 overlapping cells and 231 trims with positive discarded common mass. The small instances test the local comparison, without assuming the asymptotic simultaneous path property there. [Lean](j20-check-tree-menu.lean) checks proportional sharing, the signed cell bound and finite aggregation with Lean 4.19.0, repository Mathlib, `--trust=0 -DwarningAsError=true` and standard printed axioms. Path existence, spectral analysis, term bounds and model interpretation remain hand proofs. Reopen if a permitted tree gate breaks the cut decomposition or a probability charge is reused across products.
