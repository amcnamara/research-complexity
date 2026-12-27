# Detecting grid witnesses when the partition can change

**Result.** Regrouping preserves the field threshold. Let $`d=n^2`$ be the number of sites, $B$ the maximum sites in a group, $`q=2^b`$ the field order and $T$ the least worst-case number of observations for error at most $`1/3`$ on each input. On the full dense cube, and separately with at most $C$ enabled rows at each site for **every** $`C\ge2`$,

```math
\log(1+T)=\Theta\!\left(1+\frac{d}{Bq}\right).
\qquad (1)
```

Thus polynomially many observations suffice exactly for $`q=\Omega(d/(B\log n))`$. Below this scale, when $`Bq=o(d/\log n)`$, the cost is $`\exp(\Theta(d/(Bq)))`$. The constants are absolute and unmarked logarithms are natural. The lower bound already holds for expected calls on a single empty input. Each call returns $b$ bits. The [cost of supplying weights and evaluating the sum](#costs-and-the-language-obligation) is separate.

## Model and comparison of adaptive and single observations

Use the [grid and witness convention](../bt-decision/language.md) at revision `ae687a857fea4f6822a2edc20779c72d952a36b5`. The ordinary square grid has side $`n\ge2`$ and edge labels $`0,\ldots,n-1`$. A mask $X$ prints one bit per incident label tuple at each vertex. All strings of the prescribed length are legal on the full domain. With a row cap we restrict the number of ones per table, keeping the same printed length

```math
N=4n^2+4(n-2)n^3+(n-2)^2n^4=\Theta(n^6).
```

A witness $a$ assigns one label to each edge and selects an enabled tuple $`a_v`$ at every site $v$. Its length is $`2n(n-1)\lceil\log_2 n\rceil`$ bits with unused codes excluded. Write $`W(X)`$ for these witnesses. The target bit is $`[W(X)\ne\emptyset]`$.

The observer knows $n$, the domain and the integers $`1\le B\le d`$ and $`b\ge1`$. It has private randomness independent of $X$, free computation and arbitrary nonuniform query descriptions. Its **only** information about $X$ consists of the exact field replies. Based on its coins and past replies it chooses any partition $`\mathcal P`$ of the sites into groups of size at most $B$ and any functions $`w_G`$ of the tuples at the sites in each group. A reply is

```math
Z(X)=\sum_{a\in W(X)}
       \prod_{G\in\mathcal P} w_G((a_v)_{v\in G})\quad\text{in }\mathbb F_q.
```

A group may contain arbitrarily distant sites. Each query can change both the groups and every weight. The same edge label occurs at both incident sites, possibly in different groups. The weights have no access to which other rows are enabled.

Let $p$ be the maximum over distributions on one query of the minimum, over YES inputs, of the probability that $`Z(X)\ne0`$. These are finite spaces. On any of the domains containing both answers, let $L$ be the expected number of queries made by an observer meeting the error guarantee on the all-disabled mask. Then

```math
 L\ge\frac{1}{3p},\qquad
 \frac{1}{3p}\le T\le\left\lceil\frac{\log 3}{p}\right\rceil .
\qquad (2)
```

For the lower bound, take a fixed YES input and use the same coins on it and on the empty mask. Acceptance probabilities differ by at least $`1/3`$. The runs agree up to the first nonzero reply. Thus with probability at least $`1/3`$ some query on the **empty** run hits this YES input. For finite $L$ this forces $`L\gt0`$. Divide each query's expected multiplicity on the empty run by $L$. The resulting distribution hits every YES input with probability at least $`1/(3L)`$. This proves the lower bound even for adaptive stopping. Conversely, independent draws from an optimal distribution miss with probability at most $`(1-p)^t\le e^{-pt}`$ after $t$ draws. Empty inputs only yield zeros. This is a comparison of information costs for classical randomized observations.

## A cover suffices for the upper bound

Put $`h=\lfloor d/2\rfloor`$ and $`g=\lceil h/B\rceil`$. The smaller checkerboard class has $h$ vertices and meets each edge exactly once. Split it into $g$ groups and complete the partition with unit weights on the other class. The list of tuples on the cover determines **every edge label**, so distinct witnesses have distinct group-coordinate lists. A YES input therefore gives a nonzero tensor of zeros and ones indexed by the $g$ groups, regardless of dependencies among the allowed lists.

With independent uniform field entries in each of these $g$ weight tables, a nonzero intermediate tensor survives contraction along the next group with probability at least $`1-1/q`$. Indeed, pick a nonzero fiber before sampling that group. Its inner product with the new table is a uniform field element. Keeping this one component nonzero suffices. Conditional multiplication gives

```math
 p\ge (1-1/q)^g. \qquad (3)
```

This is the standard product-code distance argument. The evaluation vectors for linear forms on a full field vector space form a code of relative distance $`1-1/q`$. See [Tochimani, Vaz Pinto and Villarreal, Theorem 2.1](https://arxiv.org/pdf/1501.01692v4#page=3) for distance multiplication and [Meyer, Swartworth and Woodruff, Theorem 19(ii)](https://arxiv.org/pdf/2502.08029v2#page=12) for the fiber proof. Here the cover identifies the appropriate grid coordinates. No tensor rank promise is needed.

## A single hard distribution against all partitions

Suppose $`n\ge3`$ and $`q\le d/2`$. Lay out $`M=n\lfloor n/3\rfloor\ge d/5`$ vertex-disjoint horizontal three-site paths. Only their two internal edges can vary. Pin every other edge to zero, including edges joining different paths. A state of a path is an ordered pair of labels, with $d$ possible states.

Draw path indices independently and uniformly **with replacement** a total of

```math
m=1+\left\lfloor\frac{M}{48B}\right\rfloor
```

times. Activate each distinct drawn path just once. For each active path independently choose a uniform unordered pair of **distinct** states. Enable exactly these two rows at the center with all external labels pinned. Enable at each endpoint the projection of those rows, keeping a repeated projection only once. At every remaining site enable the all-zero row alone. The center enforces the pairing even if both endpoint projections have size two. Hence there are exactly two choices per active path, independently across paths, with at most two rows per site. Every sample is a YES input. A single varying edge has only $n$ labels. Once $`q\ge n`$ a weight can give each of those labels a distinct value. Using two edges restores a collision bound through $`q=d/2`$.

### Which factors can be multiplied?

Fix one query, with any partition. A path's footprint is the set of groups containing its three sites. It has size between one and three. Each group belongs to at most $B$ footprints since paths are vertex-disjoint. A draw is isolated if no other draw shares a group with it. A repeat spoils isolation.

Condition on the indices, before drawing the pairs. For an isolated path multiply **all** the weights in its footprint, with other sites in those groups fixed to their pinned tuples. This gives a single function $f$ from the $d$ possible states to $`\mathbb F_q`$, fixed independently of the random pair. This product treats the two occurrences of each internal label consistently even if they occur in different groups. No other varying path enters those groups. Summing over the Cartesian product of the path choices factors the reply as

```math
 Z=R\prod_{i\ {\rm isolated}}\big(f_i(u_i)+f_i(v_i)\big).
```

Here $`u_i,v_i`$ are the chosen states and $R$ is the remaining sum. All interactions of nonisolated paths can be left in $R$. The isolated factors depend on independent pairs conditional on the indices.

In characteristic two a factor vanishes exactly on equal colors. If $`c_y`$ counts states sent to color $y$, then

```math
\Pr[f(u)=f(v)]
 =\frac{\sum_y c_y^2-d}{d(d-1)}
 \ge \frac{d-q}{q(d-1)}
 \ge \frac1{2q}.
\qquad (4)
```

The first inequality follows from Cauchy–Schwarz. This is the two-coordinate collision of [Meyer, Swartworth and Woodruff, Theorem 18, part 2](https://arxiv.org/pdf/2502.08029v2#page=10), with subtraction equal to addition here. It applies to one isolated factor. To control the number of such factors we need a bound uniform in the partition.

### The isolation moment

Let $`I_j`$ count the isolated draws in the first $j$ draws and put $`s=1-1/(2q)`$. By (4) the hit probability of this fixed query is at most $`\mathbb E[s^{I_m}]`$. Using just the mean of $`I_m`$ would give Jensen's inequality in the wrong direction.

Given any history of length $`j\lt m`$, at most $`3j`$ groups have appeared. The probability $r$ of touching any of them at the next draw is at most $`3jB/M\le1/16`$. A fresh draw increases the isolated count by one. A collision can remove at most three isolated draws, since their footprints are mutually disjoint and the new footprint has at most three groups. This includes repetitions. As $`3/4\le s\le1`$,

```math
s^{-3}-s=(1-s)(s^{-3}+s^{-2}+s^{-1}+1)\le8(1-s).
```

It follows for every such history that

```math
\begin{aligned}
\mathbb E[s^{I_{j+1}}\mid\text{history}]
 &\le s^{I_j}\big((1-r)s+rs^{-3}\big)\\[0pt]
 &\le s^{I_j}(1+s)/2 .
\end{aligned}
```

Starting at zero and iterating gives for any fixed query, and hence for any mixture by averaging over the **same** distribution of inputs,

```math
 p\le \max_{\mathcal P}\mathbb E[s^{I_m(\mathcal P)}]
 \le \left(1-\frac1{4q}\right)^m
 \le \exp\!\left(-\frac{m}{4q}\right)
 \le \exp\!\left(-\frac{d}{960Bq}\right).
\qquad (5)
```

Indeed some input has hit probability no larger than that mixture's average. In (2) the partition can depend on the entire previous transcript. The comparison via the empty run avoids conditioning the input distribution on earlier misses.

Together (2), (3) and (5) give (1). More explicitly, $`T\ge\max\{1,\exp(d/(960Bq))/3\}`$ in the range of (5), and the upper estimate follows from $`-\log(1-1/q)\le2/q`$ and $`g\le1+d/(2B)`$. For $`n=2`$ or $`q\gt d/2`$ the exponent in (1) is bounded and $`T\ge1`$ suffices for the lower bound. The same order holds for the logarithm of one plus the optimal worst-input expected cost. This determines the order of the exponent. Its optimal leading constant remains open here for $`B\gt1`$.

**Counting sums of products.** If a response is a linear combination of several allowed observations, possibly on different partitions, charge each product term separately. The same lower bound holds for the expected total number of terms on the empty run. A distinguishing response requires at least one nonzero term, so the expected-multiplicity argument in (2) applies to the list of terms. This says nothing about the gate cost when their computation is shared.

## Sharp check for singleton groups and a failed shortcut

For $`B=1`$ on the full cube a matching gives a more precise estimate. Pair consecutive sites on a row-by-row snake through the grid to get $h$ disjoint edges. Independently on each paired edge enable a uniform nonempty subset of the $n$ labels at both ends. Pin all other labels to zero. For a fixed query both endpoint weights multiply into a function of the one label. The sum over any subset is a binary linear map on its indicator vector with rank at most $b$. Including the empty subset, the fraction of nonzero sums is at most $`1-1/q`$. Conditioning away that subset and multiplying over edges gives

```math
(1-1/q)^h\le p\le
\min\left\{1,\left(\frac{1-1/q}{1-2^{-n}}\right)^h\right\}.
```

The ratio of upper to lower is at most $`(1-2^{-n})^{-h}=1+o(1)`$ uniformly in $q$. In particular $`\log T=h\log(q/(q-1))+O(1)`$. This subset distribution can require $n$ rows per site. For cap two one may instead choose a uniform distinct pair of labels per edge. By the first inequality in (4) with $n$ states this gives $`p\le((1-1/q)n/(n-1))^h`$ for $`q\le n`$, matching the leading term in $`\log T`$ for $`q=o(n)`$. The three-site construction covers the larger fields in (1).

**Why using every matching edge fails under regrouping.** Even one group of size two can see one endpoint of each of two different paired edges. Give it weight one exactly on equal labels and all other groups weight one. Over $`\mathbb F_2`$ the reply for these two edges is the inner product of their subset indicators. For any nonzero first indicator the hit probability is $`2^{n-1}/(2^n-1)`$ over the second. At $`n=4`$ this is $`8/15`$, strictly above the product bound $`(8/15)^2`$. All remaining edges can be pinned. This explains the need to charge shared groups in (5).

## Costs and the language obligation

* **Replies.** The interface returns the whole scalar, so $t$ observations return $`bt`$ bits even when only zero versus nonzero is used. Polynomial reply length in total requires both the threshold in (1) and polynomially bounded $b$. The observer has no direct access to printed input bits.
* **Explicit addresses.** The fixed cover in (3) requires at most $`bgn^{4B}`$ fresh random bits and table bits per draw, using the fixed convention for unit tables. This can exceed any polynomial. An arbitrary partition can separately be described in $`O(d\log d)`$ bits.
* **Short descriptions.** If the interface admits succinct weights, the same exponent is available with polynomially many address bits per query for polynomial $b$. For each cover group independently take a table of $`D\le b n^{4B}`$ bits from a distribution of bias at most $`\delta=1/(4qd)`$ against every nontrivial binary parity. [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10) use $`2r`$ random bits with bias at most $`(D-1)2^{-r}`$. Thus $`r=\lceil\log_2(D/\delta)\rceil`$ suffices. Fix the field representations nonuniformly, including the auxiliary binary extension of degree $r$ as advice. This avoids any assumption about the cost of finding them, as discussed in the [authors' addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf).

For clarity, the fiber inner product in (3) is a surjective binary linear map to $b$ bits. Every nontrivial character of its output pulls back to a nontrivial parity of the table. Averaging the $q$ signs over all characters gives the indicator of zero, so cancellation probability is at most $`1/q+\delta`$. Conditional survival over all groups is at least

```math
(1-1/q-\delta)^g
 \ge (1-1/q)^g (1-1/(2d))^g
 \ge \tfrac12 (1-1/q)^g .
```

The seeds cost $`O(g(B\log n+\log d+b+\log b))`$ bits per observation. In the cited construction one bit uses the binary inner product of a seed and the coordinates of a power of the other seed in the auxiliary field. Its index has $`O(\log D)`$ bits, so individual weights have polynomial description cost by repeated squaring. Expanding the full table would incur the explicit cost above.

**Evaluator.** An implementation with cost $`E`$ per exact sum on the chosen addresses would pay $`tE`$ for $t$ separate calls, plus address preparation and reading $`bt`$ bits. Sharing across calls would require its own bound. For general weights the all-one case already includes the parity language in the [parent result](../bt-decision/language.md), even at cap three. Any proposed use of parity on the original grid must also account for general group weights. No evaluator is supplied or presumed efficient.

Cap zero gives only NO. At cap one there is at most one witness and a single all-one observation is exact. At cap two the parent reduces the visible tables to pins and signed equalities, so existence is in polynomial time with direct access even though (1) still applies with hidden tables. At cap three and on the full cube the parent gives NP-completeness for existence and $`\oplus\mathrm P`$-completeness for parity. The explicit existential verifier is unchanged. The [parent's exact linear-observation bound](../bt-decision/weights.md) allows arbitrary weights but demands zero error. Here the obstruction concerns bounded-error observers with controlled group size. To use it for a Boolean circuit lower bound one would need a costed simulation of direct input access in this observation model. On the cap-two domain such a polynomial simulation is impossible for fixed $B$ and $q$.

## Comparison and verification

The [archived SAT observation result, family 408](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/field-size-for-product-queries-to-sat-witnesses.md) uses unary binary-variable weights, the $`q+1`$ projective colors and a hidden matching of opposite-bit constraints. It has a polynomial threshold of order variables divided by their logarithm. Its matching formula does not apply to arbitrarily regrouped grid tuples. There is no coherent-query claim here.

The closest external comparison is [Meyer, Swartworth and Woodruff, ICML 2025, Section 5](https://proceedings.mlr.press/v267/meyer25a.html). [Theorems 18 and 19 in the second preprint version](https://arxiv.org/pdf/2502.08029v2#page=10) give the small-alphabet collision and multiplication over fixed tensor factors. The lower-bound statement there uses real tensors. We use the elementary collision inequality and prove the characteristic-two statement directly. [Forbes and Shpilka, Definitions 3.7–3.8](https://arxiv.org/pdf/1111.0663v1#page=14) study fixed-mode rank-one hitting sets for rank-bounded tensors. The extra issue here is finding **one distribution of legal grid masks** retaining sufficiently many independent factors against each possible partition. The isolation estimate proves this even at cap two.

The local search for product weights, random product evaluations and isolated edges recovered the archive. Local semantic search fell back to lexical search because the vectors were stale. Public vector results for small-alphabet Kronecker measurements led to software tests for Kronecker layers. The academic checks used the November 10, 2026 S2AG CS snapshot, July 2026 Crossref-to-arXiv data and arXiv metadata through December 25, 2026. Reference and citation samples covered arXiv 2502.08029, 1111.0663 and 1501.01692, the [STOC](https://doi.org/10.1145/2213977.2213995) and [finite-fields](https://doi.org/10.1016/j.ffa.2016.01.006) records and the [small-bias paper](https://doi.org/10.1002/rsa.3240030308). The ICML record was checked directly. The offline graph had no edges for the Segre paper in this search, and the accessible versions need not match all published editions. Priority for the changing-partition bound remains open.

[Lean](Isolation.lean) proves `GridIsolation.isolation`. For any nonempty footprints of size at most three, congestion at most $B$, $`48(m-1)B\le M`$ and $`3/4\le s\le1`$, the sum of the potentials over all ordered draws is at most $`(M(1+s)/2)^m`$. The recursion tracks occupied groups and isolated indices. A repeated draw removes its index if still isolated. Division by $`M^m`$ gives the moment used above. The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Realization of the paths, factorization, the field and transcript steps, and the upper bounds are hand arguments.

[Finite controls](controls.py) compare the isolation update with the definition on all 21,147 partitions of nine sites and 570,969 length-three histories. They witness loss of three isolated paths at once and check a two-draw moment of $`223/384`$ at the sparsity limit. On nine states, minimum collision counts over all colorings are 16 and 6 out of 36 for $`q=2,4`$. The controls also check projection degeneracies, the four-label subset bound and the coupled-edge example. Independent review of the whole claim remains open.

Replay from the repository root using Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the local math checkout.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-local
python3 -B -Werror "$d/controls.py"
node graph/github_math.cjs "$d/README.md"
file="$PWD/$d/Isolation.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
)
```
