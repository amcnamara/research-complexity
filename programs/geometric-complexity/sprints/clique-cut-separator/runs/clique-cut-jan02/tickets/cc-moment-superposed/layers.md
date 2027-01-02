# Many layouts, unequal weights and bounded rank of the padding differences

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate coverage theorem.** The [two-row comparison](paired.md) at `0a084f708113aa8f371eb5cfcfaa7ab7f0241dab` is one instance of a sparse linear dependence. Using [intervals within each slot](cover.md#a-lift-with-exceptions-and-intervals) at `3b11ff17ae31ac9ae6d65053b4670caf6451242d` removes the need for comparable mixing weights or a lower bound on a positive coefficient of the dependence after normalization.

## Family and quantifiers

Use the [full signed grid](../../../../MODEL.md#the-registered-test) with $`k=3R`$. Suppose **one** law realizing the pairs is a finite mixture of laws $`W_j`$, each with its own deterministic padding $`P_j`$ of the same cardinality $`R-r`$, $`r\gt0`$. The choice of which deterministic labels to treat as padding is arbitrary. Call all remaining positive labels of that component local. Assume the following.

* The row differences $`\mathbf1_{P_j}-\mathbf1_{P_1}`$ have real rank at most $D$.
* Each label is local in at most $d$ of the components, though it may be padding in any number of others.
* Within any component, conditional on the presence of any one local label, every positive singleton has probability at least $`1/b`$.

All weights, layouts and local laws are unknown. For bounded integers $`D,d,b`$ the price is polynomial. For polylogarithmic bounds it is quasipolynomial. The total number of components need not be supplied. For example take any $s$ superposed clean layers from [the earlier examples](../cc-moment-joint/copies.md#genuine-arrays) at `59572f258be4fdfc9a2a6337fa31eb1ea00a1992`. Even the weights of individual copies within each layer may vary arbitrarily. Take each copy as a component, with $`D\le s-1`$, $`d\le s`$, $`b=256`$. There is no need to identify a marker at all. For the separate extension to unknown supported backgrounds see [the dense result](dense.md) at `3b11ff17ae31ac9ae6d65053b4670caf6451242d`. That result uses the equal-layer scale.

## Generating the list

Put $`l=D+1`$, $`H=D!`$ and $`n=dl`$. Enumerate **all** lists of at most $l$ distinct labels with coefficients in $`\{1,\ldots,H\}`$ and an integer offset $`c\in[0,lH]`$. Complete each coefficient vector $a$ by zeros. From the unnormalized pairs and singleton diagonal generate the scores

```math
                    u_x=\sum_v a_v z_{vx}-c h_x.                         \qquad (1)
```

On the positive scores start at the least one $y$, take all remaining scores at most $`nb\, y`$, and repeat in increasing order. Discard candidates with more than $n$ resulting intervals. Every other candidate gives one [slot](cover.md#a-lift-with-exceptions-and-intervals), with no exceptions, one set per interval and

```math
             q=n,\qquad t=3n^2 b^2,\qquad L=q(t-1).
```

Here $`d_0=0`$ means the global neighborhood tests can be omitted entirely. Include zero slots as needed. An incorrect choice of coefficients or offset is safe since the actual sign proof checks the continuous entries on the sets, independently of how the sets were generated.

## Why the list contains a simultaneous witness

Let $M$ be the matrix of padding differences. Then $`M\mathbf1=0`$. There is a decomposition

```math
       \mathbf1=\sum_\alpha \gamma_\alpha a^\alpha,\qquad
       M a^\alpha=0,\qquad \gamma_\alpha\gt0,                            \qquad (2)
```

using the enumerated vectors. To see this start with the all-ones residual. On its positive positions take a nonzero nonnegative kernel vector of minimal support. Its restricted kernel has dimension one. Otherwise choose an independent vector there, orient it to have a positive coordinate and subtract a positive multiple up to the first zero. This retains a nonzero nonnegative vector with smaller support. Thus the support has size $`j\le D+1`$. On $`j-1`$ independent rows the alternating maximal minors give a kernel vector with one strict sign up to orientation. They are nonzero by minimality and bounded by $`(j-1)!`$ by expansion. The empty minor is one. Use this integer vector in (2) with the greatest coefficient retaining a nonnegative residual. The residual stays in the kernel and loses a positive coordinate each time.

Take $`c_\alpha=a^\alpha\cdot\mathbf1_{P_1}`$, equal on every padding. On a sampled mask $X$ written as a bit vector define

```math
              f_\alpha(X)=a^\alpha\cdot X-c_\alpha
                   =\sum_{v\notin P_j}a^\alpha_v X_v\ge0
                   \quad\text{in component }j .
```

By (2) the sum of $`\gamma_\alpha f_\alpha(X)`$ is exactly $r$ in every component. Split the law by the weights $`\gamma_\alpha f_\alpha(X)/r`$. Its entire mass and each pair are preserved. The slot singleton vector is (1) times $`\gamma_\alpha/r`$, so the order and ratios of positive values are observable. All higher moments needed only to witness pair feasibility can remain hidden.

For fixed $`\alpha`$ the reweighted law is a sum of at most $n$ scaled conditional laws. There are at most $l$ selected labels, each local in at most $d$ components, and conditioning gives the assumed floor. The masses of these laws can have arbitrary ratios. On their sum apply the [interval argument](dense.md#all-smaller-backgrounds-in-one-slot). Each first label in a new interval needs a different largest touching component. For any $t$ labels within one interval of minimum singleton $`y'`$ the touching components have total mass at most $`n^2b^2 y'`$. The hit mean is at least $`t y'`$. The second-moment calculation of [the coverage test](cover.md#a-lift-with-exceptions-and-intervals) gives the required payment. This proves that every positive piece of the witness supplies an admitted slot, including in the presence of coincident layouts or highly unequal weights.

## Cost and checks

One may pay for $`(1+kH)^l(lH+1)`$ proposals. If $`l\gt k`$, use at most $k$ labels. Beyond the cube and decoded signs, generate each score by scaled integer sums, sort by pairwise comparison, and form intervals in at most $k$ scans. With $`V=w+O(\log(kld b+2)+\log H)`$ bits this uses at most $`O((k+l+n)^6 V^2)`$ Boolean gates per proposal by schoolbook arithmetic and padded scans. Here $w$ is the unsigned field width. Use [the stated lift cost](cover.md#generating-the-tests) without the total neighborhood tests. Coefficient lengths are polynomial in $V$. Generating the vectors and writing every gate, bound, membership constraint and subset test costs polynomial work in the displayed budgets. In the polylogarithmic regime $`\log H=O(D\log(D+2))`$, so the proposal count and the small-cut count are both quasipolynomial. The coefficients can require substantial binary precision while the interval count stays bounded by the number of conditional laws. The full signed and per-word guarantees are those of the lift. No cost is assigned to discovering a hidden ordering of components.

Run `python3 -B layers.py` here. [The replay](layers.py) checks 61 small layouts with weights separated by successive powers of two. It builds witnesses by minors, verifies the identity on each supported mask and compares each generated singleton score against direct weighting. It includes two through six layouts in one mixture, an example needing coefficient two for a minimal relation, and up to seven intervals. The script constructs one witness using known pads to test list inclusion. The actual list generator does not use them. These checks and [the earlier finite sum and moment lemmas](Paired.lean) leave the rank, coverage and price proofs as hand arguments.

The nonnegative kernel decomposition is classical. Compare [Rockafellar, The Elementary Vectors of a Subspace, Theorem 1, p. 109](https://sites.math.washington.edu/~rtr/papers/rtr020-ElemVectors.pdf#page=6) in the 1969 volume. I checked the primary scan. I searched the local indexes for elementary vectors, minimal dependencies and positive support, with [these snapshot limits](paired.md#checks-and-comparison). A full-text scholar query exhausted its temporary allowance. The narrower title search identified neither a preprint nor a publication identifier for this chapter. Its citation graph remains unverified. The application here is to generate observable scores with bounded numbers of conditional laws. Independent review and priority are open.
