# Repeated small pools give a sublinear deterministic test

COINS · `j20-coins-fixed-pools` · 20 December 2026 · start `6681bcc8d`

**Yes.** A deterministic design with $`O(n^{2/3})`$ records works for every promised array, even when the rows are chosen after the entire design is published. This is a short transfer of the [anonymous fourth cumulant estimate](j20-coins-anonymous-price.md#histogram-upper-bounds) `c6a07c0ce`.

## Design and decision

Use the [half-uniform price promise](j20-coins-public-pools.md#what-is-observed-and-what-is-priced) of `564eb6b91`. There are $n$ fixed rows $`p_i`$ on $`\{000,011,101,110\}`$, numbered one to four. Low means every row omits a letter. High means at least $`\lceil n/2\rceil`$ rows are uniform. This distinguishes one component from an exponential number of components at whole-word TV at most $`1/8`$ in the known-law private quadratic Gibbs representation. The decoder components have only visible sites, arbitrary pair interactions and free private randomness, with no common seed. The decision uses data and does not synthesize the representation.

A record draws independent fresh letters from the rows, and returns both histograms of a prescribed bipartition. Sizes may differ and partitions may recur. There are no indexed letter observations. The records, including new draws at every site on repeated partitions, are independent. Only their number is charged. No design or decision randomness is needed.

Choose a sufficiently small constant $`\gamma\gt0`$ and $`L=\lfloor\gamma n^{1/3}\rfloor`$ for large $n$. Divide the indexed sites into consecutive groups of size $L$ with a possible shorter final group. For **each group**, use the group and its complement as the two pools in four successive records. Discard the complement counts. This fixes all $`4\lceil n/L\rceil`$ partitions in advance.

For a group $G$ take the first two group count vectors and subtract the second from the first to get $D$. Take the analogous difference $F$ of the last two. Set

```math
 J_G=D_1D_2D_3D_4-D_1D_2F_3F_4-D_1D_3F_2F_4-D_1D_4F_2F_3,\qquad  T=-\frac{1}{12n}\sum_G J_G.
```

Write $`Q=n^{-1}\sum_i\prod_a p_{ia}`$. Decide high if $`T\ge1/1024`$. The gap is between $`Q=0`$ and $`Q\ge1/512`$.

## Verification

For one site the difference $X$ of its indicator vectors in the first and second draws is centered with at most two nonzero coordinates. For distinct letters $a,b$,

```math
 \mathbb E X_a X_b=-2 p_{ia}p_{ib},\qquad X_1 X_2 X_3 X_4=0.
```

The expectation of $`J_G`$ is the fourth joint cumulant of $D$, since $F$ is an independent copy. To see additivity directly, in the expansion of the first product, any site occurring just once gives zero in expectation. Each surviving two-site term pairs the letters and cancels with the corresponding term in a subtracted product. At one site the first product vanishes and each subtracted expectation is $`4\prod_a p_{ia}`$. Therefore $`\mathbb E J_G=-12\sum_{i\in G}\prod_a p_{ia}`$ and $`\mathbb E T=Q`$.

For $`s=|G|`$, each difference coordinate has eighth moment at most $`4^8s^4`$. In its expansion, surviving terms have at most four distinct sites since singletons vanish. Cover their index sequences by choosing four sites with repetition and then one of those four slots for each factor. Each expectation has magnitude at most one. Hölder bounds the second moment of each displayed product by $`4^8s^4`$, even when factors are dependent. Thus $`\mathbb E J_G^2\le16\cdot4^8s^4`$. Group estimates use disjoint records, so

```math
 \mathrm{Var}(T)\le\frac{4^8}{9n^2}\sum_G |G|^4  \le\frac{4^8 L^3}{9n}\le\frac{4^8\gamma^3}{9}.
```

Choose $`\gamma`$ such that this last expression is below $`1/(3\cdot1024^2)`$. Chebyshev gives success at least $`2/3`$ uniformly for all large $n$. The asymptotic claim is unchanged by repeating the four-draw experiment sufficiently often at the finitely many smaller lengths with singleton groups. Only the **global** average needs to concentrate. An adversary can concentrate the uniform rows in particular groups without changing the bound.

## Why this differs from fresh fair memberships

The [lower bound for fresh iid signs](j20-coins-pool-converse.md) `6681bcc8d` uses a linear number of fair binomial reserve trials in every count coordinate. The small pool here contains at most $`L=o(n)`$ positions in total. Also the zero-mean log derivative in its (2) averages one record's signs while the other signs are fixed, using fresh independent fair memberships. The present design repeats the same deterministic partition within a batch. The hypotheses giving the $`\Omega(n^{3/4})`$ lower bound for fresh fair signs fail. The comparison identifies the role of the observation design without pricing a random seed or asserting optimality here.

[Scarlett and Cevher, Section 1.1 and Theorem 1](https://arxiv.org/pdf/1710.06766#page=4) require recovery of a fixed vector of labels with specified proportions. We test a promise on the laws of labels that are redrawn on every use. [Smith, Theorem 2.2](https://arxiv.org/pdf/2005.08373#page=8) gives unbiased estimation of a fourth joint cumulant from four iid observations by a multivariate k-statistic. The difference formula above supplies a direct estimator and variance bound. The observation-cost step simply sums these estimates on deterministic groups. No earlier exact decision for this stochastic pooling model was found in the archive and primary checks. Literature priority and independent review remain open.

The initial checkpoint, after exposure to `564eb6b91`, `c6a07c0ce`, `6681bcc8d` and the recovery comparison, predicted a linear obstruction by trying to match projected means and variances. Small pools were the stated falsifier. The present upper bound invalidates that prediction. Reopen if the observation rules change or if an error in the group variance estimate appears.

[Exact Python](j20-coins-fixed-pools.py) enumerates 83,432 pairs of difference vectors from heterogeneous four-draw experiments and checks 186 length and residual charges. [Lean](j20-coins-fixed-pools.lean) verifies the one-site algebra, four-term square bound and aggregate group charge at trust zero with standard axioms. The probabilistic argument is by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-fixed-pools.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-fixed-pools.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-fixed-pools.md
node --test graph/test_markdown_math.cjs
```
