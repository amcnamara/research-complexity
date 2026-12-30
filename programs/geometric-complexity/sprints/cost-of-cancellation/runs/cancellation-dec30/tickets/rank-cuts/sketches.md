# Two free linear readings may overlap

[Coordinate cuts and the rank witness](proof.md) · TENSOR · author extension

**Claim.** Fix $`0\lt\delta\le1`$ and $D=n(n+1)/2$. To compute the scalar support of $`C_n`$, allow arbitrary free separate features of $Lw$ and $Rw$ for two fixed real linear maps of prices $w$, **each of rank at most $`(1-\delta)D`$**. Also allow direct raw prices throughout the paid graph. For all large $n$ the remaining signed affine and binary maximum graph requires

```math
                  G\ge c\,\delta^4 D\log D                                    \qquad (7)
```

physical binary maxima for an absolute $`c\gt0`$. The threshold can depend on $`\delta`$. The exact and bounded-error regimes are [as before](proof.md#model-and-the-physical-operation). In particular (7) holds with arbitrary free finite signed affine/max preprocessing of each reading, bounded error on all real prices, repeated use of the same feature, and arbitrary redesign for each $n$.

The maps may overlap, coincide, or be designed together with the graph. A balanced split **after an arbitrary invertible linear change of price coordinates** is a special case. Both subcomputations can use prices from every original coordinate. There is no bound here on the bit size of the tests for arbitrary real maps.

## From two kernels to common price coordinates

Let $`U=\ker R`$ and $`V=\ker L`$ in price space. Changes from $U$ are invisible to the right side and changes from $V$ are invisible to the left side. Write $P,Q$ for the orthogonal projections onto $U,V$. Both have trace at least $`\delta D`$. We need no relation between their ranges.

Use $`t=\lfloor n/4\rfloor`$ disjoint pairs of labels as selectors and $`m=\lfloor\delta^2 n/10000\rfloor`$ further pairs as payloads. Later the two bits of each pair will be identified. Each cell $(i,j)$ has four raw pair coordinates between its two groups. Let $`v_{ij}`$ be half the sum of their four unit vectors. The $tm$ vectors are orthonormal. Give a cell weight

```math
                 w_{ij}=\min(\|P v_{ij}\|^2,\|Q v_{ij}\|^2).
```

There is a placement with total weight $`W\ge\delta^2tm/32`$. Place the labels uniformly without replacement. In one cell designate opposite coordinates $e,f$ (first to first, second to second). They are uniform disjoint unordered pairs. Then

```math
 \mathbb E[P_{ee} Q_{ff}]\ge (\delta/2)^2 .
```

Indeed diagonal entries are in $[0,1]$. Discarding all singles loses at most $n$ trace. Even conditional on $e$, discarding pairs touching its endpoints loses at most $2n$ more from $Q$. Divide by at most $D$ remaining choices, for sufficiently large $n$.

For any two distinct coordinates $a,b$ of this cell and either projection $T$, the conditional distribution of $b$ given $a$ has maximum point mass at most $1/(n-2)$ for large $n$. The pairs either meet at a label or are disjoint. Since $`\sum_b T_{ab}^2=T_{aa}\le1`$, Cauchy gives $`\mathbb E|T_{ab}|\le 1/\sqrt{n-2}`$. Thus $`v_{ij}^\top P v_{ij}`$ is at least $`P_{ee}/4`$ less half the sum of the six absolute off-diagonal entries. The analogous statement holds for $`Q_{ff}`$. Use $`\min(x,y)\ge xy`$ on the two diagonal entries to get

```math
 \mathbb E\,w_{ij}\ge \delta^2/16 -6/\sqrt{n-2}\ge\delta^2/32 .
```

Sum expectations and fix one such placement. Only orthogonal projections enter this estimate.

## Accounting for the other coordinates

On words with each group identified, all unused bits zero and exactly one selector active, the full vector of singles and products has the form

```math
             p=\ell+2\sum_{ij} y_i x_j v_{ij},\qquad \ell\in Z .
```

Here $Z$ is spanned by one vector per group (sum of both singles and its internal pair) and one vector for each payload-payload pair (sum of four cross coordinates). Products of distinct selectors vanish. Thus $`d=\dim Z\le t+m+\binom m2`$. For large $n$ at fixed $`\delta`$, $`d\le W/4`$ since $`d/W\le32/(\delta^2 m)+16(m+1)/(\delta^2 t)`$.

Choose an inclusion-maximal set $I$ of cells whose projected vectors are independent modulo $PZ$ under $P$ **and** independent modulo $QZ$ under $Q$. Assign each excluded cell to a projection where independence would fail, breaking ties freely. Assign the chosen cells to $P$ as well. For either projection $T$, the assigned images span at most $`|I|+d`$ dimensions. Their total squared norm is at most this dimension. Indeed, sum the squares against an orthonormal basis of that span. Each basis vector lies in the range of $T$, so Bessel on the original $`v_{ij}`$ gives at most one per vector. Hence

```math
                    W\le2(|I|+d),\qquad |I|\ge W/4 .                         \qquad (8)
```

For each $T$ the map from $`\mathrm{im}(T)\cap Z^\perp`$ to prices on $I$ by pairing with $`2v_{ij}`$ is surjective. A dependence would put a nontrivial combination of the projected vectors in $TZ$. Fix a linear right inverse for each, $A$ into $U$ and $B$ into $V$. Surjectivity solely on the cross coordinates would leave the prices of payload-payload products uncontrolled.

## Realizing the directional test

Impose the identifications, zeros on unused labels, exactly one selector and $`y_i x_j=0`$ outside $I$. Pin empty selector rows to zero. Each violation is measured by a nonnegative square of an affine bit form or by a binary product. The sum is a linear price up to a constant. Let $`w_0`$ reward $`(\sum_j x_j)^2`$ and subtract a large multiple of this violation sum. Use representative bits for group variables.

For each tuple of orders $`\sigma`$ on retained cells, fixing one terminal per nonempty row, let $`c_\sigma`$ give the negative odd position weights of (3) in the [coordinate proof](proof.md). Test at

```math
                     w=w_0+A a+B(c_\sigma-a),\qquad a\in(-1,1)^I .
```

Fix the penalty in $`w_0`$ once, larger than $`m^2`$ plus the maximum absolute contribution of the two added terms over the closed box, finite order list and all words. All incorrect words lose strictly. On correct words those terms realize precisely $`c_\sigma`$ with zero contribution on $Z$. Therefore every allowed prefix ties, including empty, and no other word wins.

Regard $`w_0+A a+B b`$ as two independent arguments. Each free feature sees at most its own argument. Raw affine prices split additively. At a fixed $a$ vary $`b=c_\sigma-a`$. Perturb **only** $a$ in the derivative, leaving $b$ fixed. The resulting functions are exactly (4) because of the two right inverses. The [record lemma](proof.md#a-rank-that-charges-these-operations) applies, including the choice of a single common $a$ for discontinuous features. If $`r_i`$ are the positive row lengths and $t'$ their count, then

```math
       3^G\ge\prod_i(r_i-1)!,\qquad
       \sum_i(r_i-1)=|I|-t'=\Omega(\delta^4 n^2),\qquad t'\le n .
```

Taking logs as before proves (7). The same extraction (5)–(6) and its conditional [formal check](Rank.lean) apply. The projection and placement arguments here are hand proofs.

## What redesign still permits

For a fixed scalar DAG, after every choice of the two maps, one may bypass any comparison whose positive-part increment splits as separate functions of those maps plus a raw affine term. For ordinary networks in the error model, one can use this inference on the homogenized exact graph, where arbitrary separate functions are permitted. The same bound remains on the number of comparisons left. This counts each gate once for **one** test.

The maps must be fixed before prices. Free features of a third map outside the two sides need not respect this restriction. Taking either reading to be the identity would permit the entire support as a free feature in the exact model. A gate may also combine all coordinates directly. Thus (7) does not bound the multiplicity of a gate over different cuts. The [supervisor's block comparison](https://github.com/amcnamara/research-complexity/blob/a87172cab578d9420cabbd9796f929329804ba3e/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-045327-startup.md) uses nearly all pairs in a total count and gives a matching-order upper control for its cardinality image. Our cost excludes both local networks and uses a smaller set of independent cells. Neither result breaks the $`D\log D`$ scale.

## Exact checks

The need for $Z$ already appears in two dimensions. If $U$ is spanned by $(1,1)$, the projection of $(1,0)$ onto $U$ is nonzero. Requiring the second coordinate price to vanish removes every nonzero price in $U$. The projected first vector lies in the projected span of the second.

Run `python3 -B sketches.py` in this directory. [The check](sketches.py) takes three selector and three payload groups, with 24 choices of coordinate, rotated and overlapping kernels. It checks the trace inequality (8) in the form $`W\le 2|I|+\dim PZ+\dim QZ`$ and reconstructs all selected unit prices while annihilating $Z$ on both sides (414 rational interpolation tests). The small cases test the projection step only. They do not meet the asymptotic dimension threshold.
