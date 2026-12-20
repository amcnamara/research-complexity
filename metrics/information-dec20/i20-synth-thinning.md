# Thinning a polynomial logit and resampling a conditional row

SYNTH · `i20-synth-thinning` · 20 December 2026 · start `c191719ce` · for DEPEND `i20-depend-order`

**Result.** For independent thinning, high-probability bounds on a change of degree $k$ at $k$ fixed interior rates imply second moment $`O(r)`$ at small rate $r$. The number of rates is sharp for this test. Under actual conditional resampling even bounds at *every* fixed interior rate can coexist with row drift above $0.48$ in the limit. The failure occurs for positive laws of bounded interaction order, on strong rows with a fixed floor on the full binary face.

## Independent moves

Fix a word, a tested set $B$ and a list of disjoint changes to exterior sites. Each change may reset several sites to specified values. Apply the changes indicated by independent Bernoulli variables $`Z_1,\ldots,Z_m`$ of common mean $r$. Suppose the log density is a sum of functions of at most $d$ sites. In each log odds between two assignments on $B$ only terms meeting $B$ remain. Such a term sees at most $`d-1`$ exterior move indicators, so the change from the original log odds is a multilinear polynomial $Q$ of degree at most $`k=d-1`$ with $`Q(0)=0`$. The bound below concerns any such polynomial. A uniform bound in probability on the log odds themselves suffices if the starting odds are also bounded on the log scale.

**Lemma.** Fix $`k\ge1`$ distinct rates $`p_1,\ldots,p_k\in(0,1)`$, write $`a=\min_j\min(p_j,1-p_j)`$ and $`\eta=a^{1/4}/2`$. If at every node

```math
 \Pr_{p_j}(|Q|\gt M)\le \eta^{4k}/4 ,
```

then for all $`0\le r\le1`$

```math
 \mathbb E_r Q^2\le C M^2 r . \qquad (1)
```

The constant depends only on $k$ and the nodes, with no dependence on coefficients or number of moves.

**Proof.** [Mossel, O'Donnell and Oleszkiewicz, v2, Propositions 3.11–12](https://arxiv.org/pdf/math/0503503v2#page=13) tensorize hypercontractivity for independent ensembles and bound the norm of a bounded-degree polynomial. For our constants take a standardized Bernoulli $Y$ at one node and $`L=a^{-1/2}`$, so $`|Y|\le L`$, $`|\mathbb E Y^3|\le L`$, $`\mathbb E Y^4\le L^2`$. For real $x,y$,

```math
 \mathbb E(x+yY)^4\le x^4+8x^2y^2+3L^2y^4.
```

Indeed bound the mixed cubic term by $`2x^2y^2+2L^2y^4`$. Substituting $`y=\eta b`$ gives at most $`(x^2+b^2)^2`$. Thus the cited propositions yield $`\|Q\|_4\le\eta^{-k}\|Q\|_2`$ at each fixed node. Cauchy–Schwarz bounds the contribution above $M$ to the second moment by half the second moment. Hence $`\mathbb E_{p_j} Q^2\le2M^2`$. No low-influence condition is used.

A scalar interpolation of the second moment would need at most $`2k+1`$ nodes, since one can multilinearize $`Q^2`$ on bits. To reduce this to $k$, expand instead

```math
 Q(Z)=\sum_{|A|\le k} b_A(r)\prod_{i\in A}(Z_i-r),\qquad
 \mathbb E_r Q^2=\sum_{h=0}^k [r(1-r)]^h\|b_h(r)\|_2^2
```

with $`b_h`$ the vector of coefficients at level $h$. Orthogonality gives the second equality. Expanding each original monomial shows that $`b_h`$ has degree at most $`k-h`$ in $r$. At each node the norm is at most $`\sqrt2 M [a(1-a)]^{-h/2}`$. Let $`L_j`$ be the Lagrange basis polynomials at the $k$ nodes and $`D=\max_{[0,1]}\sum_j|L_j|`$. For $`h\ge1`$ vector interpolation gives the same bound times $D$ at every $r$. At level zero, $`b_0(0)=0`$, so interpolate $`b_0(r)/r`$ and get $`|b_0(r)|\le rD\sqrt2 M/a`$. Thus one may take

```math
 C=2D^2\left(a^{-2}+\sum_{h=1}^k [a(1-a)]^{-h}\right).
```

**Sharpness of the node count.** For $`j\lt k`$ prescribed rates take $`U=m^{-1}\sum_i Z_i`$ and multilinearize

```math
 Q=\sqrt m\,U\prod_{i=1}^j(U-p_i).
```

At each prescribed node its second moment is at most $`m\mathbb E(U-p_i)^2\le1/4`$, so the threshold can be chosen for any fixed tail probability. At any other fixed interior rate its second moment diverges by concentration. This changes the odds of a binary variable under a term equal to that variable times $Q$, of order at most $`k+1`$.

**What transfers.** With $h$ log odds against one reference covering the *entire* conditional row, its TV change is at most the largest absolute change of log odds. Interpolate linearly in the logits and differentiate the normalized exponentials. Half the mean absolute centered derivative is at most the maximum absolute logit change. Under the hypotheses of (1) for each log odds the mean TV is at most $`\sqrt{hC}M\sqrt r`$. For a face alone this controls only the renormalized face. A separate bound is needed on escaping that face.

The same conclusion with an extra factor $A$ holds for any move law having density of root mean square at most $A$ relative to the independent law of rate $r$. Use Cauchy–Schwarz on the maximum logit change. One can condition on a random list before applying the estimate if the hypotheses hold conditionally and uniformly. A bad-list probability can be added to mean TV. The independent law is essential both in the moment argument and in the interpolation identity. The conditional resampling comparison is not supplied by typical bounds under that resampling law itself.

## Actual resampling can preserve count and change the row

Use [the conditional resampling test](i20-depend-adaptive.md#a-sample-dependent-criterion) at `e3004101e`. Fix **even** $`d\ge2`$, even $n$ and $`\lambda=(d+7)\ln2`$. For a bit word let $`|x|`$ be its number of ones and take the positive law

```math
 P_n(x)\ \propto\ \exp\{-\lambda(|x|-n/2)^d\}. \qquad (2)
```

The log density has order $d$. In centered signs the power is a sum over ordered $d$-tuples with repetitions. Each term has bounded coefficient. One can also collect it into one bounded potential per $d$-set. Assign each ordered tuple equally among all $d$-sets containing its distinct sites. Each receiving set contains only $`d^d`$ ordered tuples, hence has bounded potential. Aggregate lower-order coefficients and total influences are allowed to grow. The full singleton floor collapses, for instance near the all-zero word.

Put $`w_j=e^{-\lambda j^d}`$ for integer $j$ and $`\pi_j=w_j/\sum_i w_i`$. The central count event $`|x|=n/2`$ has probability at least $`\pi_0\gt0.98`$ by binomial maximality and the geometric series. Consider *any* such $x$ and any $d$-set $B$ with $k$ original ones. Its conditional table on a binary word $u$ is

```math
 R_k(u)=\frac{w_{|u|-k}}{\sum_{v\in\{0,1\}^d}w_{|v|-k}} .
```

All cells are at least $`2^{-d}e^{-\lambda d^d}`$ and the absolute alternating log contrast is $`\lambda d!`$ by taking the finite difference of order $d$. This holds simultaneously on every such set, including any packing. The mass of weight $k$ is at least $`1-2^d e^{-\lambda}\gt0.99`$. Thus for $`0\le k,k'\le d`$ distinct, $`\mathrm{TV}(R_k,R_{k'})\ge0.98`$.

Free $B$ and independently free each exterior site with fixed probability $`p\in(0,1)`$. Let $m$ and $h$ be the number of free sites and their initial number of ones. Then $`m/n\to p`$ and $`h/m\to1/2`$ in probability. Conditional on the mask and all pinned sites, resample **jointly** from $P_n$ to get $Y$. The new centered total $`J=|Y|-n/2`$ has mass proportional to

```math
 \frac{\binom m{h+j}}{\binom m h}w_j,\qquad J=j .
```

Use zero for infeasible counts. At every fixed $j$ the ratio tends to one in probability. For $`h/m\in[1/3,2/3]`$ it is at most $`2^{|j|}`$ by consecutive ratios, giving a summable bound after multiplication by $`w_j`$. Thus the law tends to $`\pi`$. Given $J=j$ the free word is uniform of weight $`h+j`$. Its weight $K'$ on $B$ therefore converges to $`\mathrm{Bin}(d,1/2)`$ by sampling without replacement, independently of $J$ in the limit. These convergences are uniform over the initial central words and tested sets because only the finitely many $k$ cases matter.

On $`J=0`$ the fresh row is $`R_{K'}`$. Since a fair binomial of positive size has largest atom at most one half, the drift from the parent test obeys

```math
 \liminf_{n\to\infty}\ \inf_{\substack{|x|=n/2\\[0pt]|B|=d}} D_B(x)
 \ \ge\ 0.98\,\pi_0/2 \ \gt\ 0.48. \qquad (3)
```

This is true at **each** fixed $p$, however small. The logits of the fresh row are nevertheless tight. That row is $`R_{K'-J}`$ by the same formula extended to all integer subscripts. Truncating $J$ at a fixed large threshold gives a common finite logit bound with arbitrarily high limiting probability at any prescribed finite list of rates.

## The failed comparison

Starting at the same central word, independently flip exterior bits at one fixed interior rate. The exterior count change is the difference of independent binomials, each with order $n$ trials. Its chance to lie in any fixed bounded interval vanishes, by conditioning on one binomial and using the $`O(n^{-1/2})`$ maximal atom bound from Stirling's formula for the other. For exterior offset $u$ from $`n/2`$, log odds of all ones against all zeros on $B$ are $`-\lambda((u+d)^d-u^d)`$. Their absolute value tends to infinity with $`|u|`$. Thus the independent high-probability boundedness premise fails even though the conditional tests pass. An event of probability near one under actual resampling can have vanishing independent probability, ruling out a bounded root mean square of the density.

The problem persists if one first obtains a typical endpoint by actual resampling and then independently thins **just its changed exterior sites**. Conditional on the free count and bounded $J$, the number of initially zero free sites that change to one is hypergeometric with mean $`(m-h)(h+J)/m`$ and variance at most $m$. The reverse count differs by $J$. Thus both are of order $n$ with high probability for fixed $p$, even after removing $B$. Independent interior thinning again gives the difference of two large binomials. The coordinated cancellation of changes has disappeared.

**Handoff.** DEPEND accepted the example for the reserved order test. For even $`d\ge4`$ the count in (2) has uniformly small tails outside a fixed number of central slices, and each slice is uniform. The supervisor and DEPEND identified quadratic penalties targeted at individual counts as the lower-order test to run. The mixture count, its scope and the cubic decision are left to DEPEND. This record proves the drift failure and the independent interpolation criterion only.

## Checks

[Python](i20-synth-thinning.py) verifies 100 exact rational moment expansions and 24 integer contrast identities. It evaluates a lower bound retaining only the event $`J=0`$ numerically at three free rates, two sizes and orders two and four. [Lean](i20-synth-thinning.lean) verifies the scalar fourth-moment estimate, absorption and drift constant at trust zero with standard axioms. Interpolation, probability limits and the source transfer are manual. Independent review and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-synth-thinning.py
p="$PWD/metrics/information-dec20/i20-synth-thinning.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
