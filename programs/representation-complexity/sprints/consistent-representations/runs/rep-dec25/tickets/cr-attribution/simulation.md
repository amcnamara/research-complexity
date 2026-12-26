# Simulation · what balancing and conversion actually deliver

For TIMING and COINS. [cr-joins](../cr-joins/review.md) at [the assigned snapshot](https://github.com/amcnamara/research-complexity/tree/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-joins) reviewed [cr-branch, (1)](../cr-branch/branch.md) at `15030761e84f113d3be7feee1a8abc3260b38286`. Depth reduction, tensor/circuit conversion and compatible self-products have primary precedents. What remains is constructing one exact amplitude vector with polynomial **total** cost under the two numerical restrictions. The reviewed case leaves the general published question open.

## Order of choices and costs

[Loconte, Mengel and Vergari, AAAI 2025, Definitions 1–4 and §6 Question 1](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6) and [v3](https://arxiv.org/pdf/2408.11778v3#page=6) ask for polynomial simulation of monotone structured-decomposable probabilistic circuits by sums of compatible squares. The branching claim concerns a nonnegative tensor network on a full binary tree with $`n\ge2`$ observed Boolean leaves and hidden bonds of size at most $r$. Within each table any two positive entries have ratio at most $`2^B`$, with leaf comparisons made separately per observed value. Zeros are allowed. The result supplies exact pointwise equality with a sum of real squares on **one** common, possibly redesigned tree. It charges explicit products and the final sum, even compiling terms separately, with total edges

```math
 [nr(1+B)]^{O(r^2)} .
```

This is polynomial for fixed $r$ and polynomial log range $B$, with no bound on real mantissas. The published class need not satisfy either condition. The estimate makes no general bit-complexity guarantee.

* [Quist et al., KR 2026, Theorems 3–4](https://proceedings.kr.org/2026/52/kr2026-0052-quist-et-al.pdf) and [v1](https://arxiv.org/pdf/2605.00106v1#page=6) translate the given outputs between Boolean tree networks and structured circuits. Their gate counts track local bond dimensions. Translating a network for $P$ this way computes $P$. Squaring that circuit computes $`P^2`$. A conversion for a supplied vector of functions still needs a vector $f$ with $`\sum_j f_j(x)^2=P(x)`$ for every $x$.
* [H. Zhang et al., AISTATS 2025, Theorems 3.8 and 5.1](https://proceedings.mlr.press/v258/zhang25f.html) and [v2, §5](https://arxiv.org/pdf/2411.12256v2#page=8) give a log-depth tree with labelling cardinality at most three and bound the restructured circuit size using the hidden cardinality. This is genuine balancing. It neither turns the hidden sums into compatible squares nor directly asserts the positive-message bounds used here. The [local contraction argument](../cr-branch/branch.md#balance-before-increasing-powers) tracks at most two exposed bonds per merged cluster and bounds positive coordinates by expanding nonnegative products after rescaling.
* Given compatible amplitudes, the memoized product construction in [Loconte et al., §2 and appendix](https://arxiv.org/pdf/2408.11778v3#page=11) pays at most quadratic size per self-product. Summing those bounds and paying for the output sum is a short deduction. Applying it to exponentially many terms could still be expensive. The reviewed [identity (3) and compilation](../cr-branch/branch.md) use increasing even powers to absorb the product of two varying child errors, then reuse the same labels throughout. Balancing alone gives none of this identity.

## Why flattening first loses a premise

The earlier [cr-words](../cr-words/words.md) at `eda58162255407edd832231d67d923a100fa4992` gives widths with an exponent growing in the **path** bond. Even the best choice of linear order can make that bond grow polynomially on a source with branching bond two. The following control specializes the median-subtree proof in [Razgon v3, Lemma 2, case of one vertex per tree node](https://arxiv.org/pdf/1308.3829v3#page=11), which treats binary grandchildren. The rank deduction here uses the same visible bits in both models.

Take a complete ternary tree of height $h$ with one Boolean variable per vertex and define

```math
 P(x)=\prod_{uv\in E}(1-x_u x_v).
```

Copy a vertex bit to its incident edges and observed leaf by equality tensors, splitting any high-degree copy into binary copies. On each original edge place the two-by-two forbidden-pair table. It can be absorbed into a copy tensor without changing the nonzero value one. Suppress degree-two vertices or insert an identity root as needed. This gives a binary representation at constant bond two, $`B=0`$. Since $`P=P^2`$, it also gives an immediate branching square.

In **any** vertex order some prefix cuts a matching of size at least $h$. Height one is immediate. For height at least two, take a witnessing proper prefix in each child subtree and order their last positions in the global order. At the middle position the middle subtree supplies $`h-1`$ disjoint crossing edges. An already visited vertex in the earlier subtree and a still unvisited vertex in the later subtree are joined outside the middle subtree, yielding another disjoint crossing edge.

Contract the matched edges and retain only their contracted vertices. This is a forest. One color class supplies an induced crossing matching of size $`j\ge h/2`$. Fix all other bits to zero. The cut table is then a tensor power

```math
 \begin{pmatrix}1&1\\1&0\end{pmatrix}^{\otimes j}
```

of real rank $`2^j`$. Any path network for $P$ in this order factors the table through its cut bond. With $`n=(3^{h+1}-1)/2`$, this forces bond at least $`\Omega(n^{(\log_3 2)/2})`$. Substituting such a parameter into the path estimate no longer guarantees polynomial cost. This is a failure of that inference alone. The source already has a small branching square.

[branching.py](branching.py) checks every prefix subset for the thirteen-vertex tree, minimizing the worst crossing size over orders by removing a possible last vertex. Capped at two, the minima are two for matching and one for induced matching. Dropping the extraction step can overstate the tensor-product witness.

## Counterclaims checked

[Wang and Van den Broeck v2, Theorem 2 and (14)](https://arxiv.org/pdf/2408.00876v2#page=13) exclude a single real square. For their binary-value example, $`1+\sum_i2^i x_i`$ is already the sum of squares of one and the functions $`2^{i/2}x_i`$. Pad with unit singleton tables on any common tree. [A. Zhang v1.1.0, Theorem 4.3 and Corollary 5.3](https://zenodo.org/records/25632540) allow different permutations of chain competitors. The Boolean example retains one branching square by the [earlier support calculation](../cr-scope/projection.md) at `ac3ec6a93c4782a325561964ef29d2cc8df898f1`. The other witnesses in that preprint need their own eligible small monotone source. [Gonçalves and Zuidberg Dos Mártires v1, appendix](https://arxiv.org/pdf/2612.18359v1#page=10) place both classes inside a larger one. Two inclusions into a common larger model give no containment between the two inputs.

These comparisons concern stated hypotheses and consequences. They confer no review verdict on external proofs. Reopen priority for an earlier construction that supplies the common vector and costs under the same range and bond assumptions, or a full conversion subsuming them.
