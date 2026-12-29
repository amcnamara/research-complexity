# The average comparison needed for one residual chain

**PRODUCT · circuit · candidate constructive criterion.** There is a single-test formulation of the missing lemma. It requires an advantage only after charging the observed difference of mean weights. At any diverging width through logarithmic, tests of size $P^5$ directly on the remaining promise would suffice at the literal $P^8$ cap. A different version permitting small min/max scores takes fewer copies. Neither formulation assumes access to a reference, a layout or a signed input. The advantage remains unproved.

Use [the residual inequalities and joint price](return.md) at `ee958e882af4c8bdeb1493d3672acc638de13ac8`. In particular keep the fixed labelled split family, singleton charge, full closures, zero error, the reviewed pair and actual physical gates. The following statement works for two nonempty sign sets $`X,Y\subseteq\{0,1\}^n`$. For the direct application take $`n=P`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. For the data application take the whole positive and negative sets of the independent tuple predicate with $n$ permissions. Write $D_n(w)$ for the minimum min/max circuit size with endpoint inputs and constants on $`[0,n+w]`$ satisfying

```math
 C(x)\ge |x|+w\ (x\in X), \qquad C(y)\le |y|\ (y\in Y).
```

All chains below have integer values. An empty side has a constant separator and is omitted.

## One ordinary monotone test at a time

Let $W$ be a positive integer. For laws $\mu,\nu$ on $X,Y$ respectively write

```math
 \Delta=\mathbb E_\nu |y|-\mathbb E_\mu |x|,\qquad
 \delta_s=\max_T\big(\mathbb E_\mu T-\mathbb E_\nu T\big),
```

where $T$ ranges over **one** monotone Boolean decision of at most $s$ binary gates on the raw bits. Constants are included. The proposed test is

```math
 \Delta+(n+W)\delta_s\ge W \qquad\text{for every pair of laws}. \qquad (9)
```

In particular when the negative mean is higher by at least $W$ no discrimination is needed.

**Necessary.** If $`D_n(W)\le s`$, test each of its $`n+W`$ cuts, using just AND and OR and no extra gate. Their sum is the chain value. Taking the difference of expectations gives (9). The price is per test, even if they have no joint Boolean implementation of that size.

**Sufficient at smaller width.** Let $`1\le w\lt W`$. If (9) holds, set

```math
 M=n+W,\qquad N=\left\lceil\frac{32(n+1)M^2}{(W-w)^2}\right\rceil.
```

Then

```math
 D_n(w)\le Ns+N(N+1)+2N. \qquad (10)
```

Take a coordinate for every $`(x,y)\in X\times Y`$. For any law on these coordinates the payoff $`M(T(x)-T(y))+|y|-|x|`$ depends in expectation only on its two marginals. Finite minimax gives one mixture of tests whose mean $p$ satisfies

```math
 (Mp(x)-|x|)-(Mp(y)-|y|)\ge W
```

for every such pair. Otherwise a separating hyperplane between their finite convex hull of payoff vectors and the upper orthant at $W$ has a nonnegative normal, normalizable to a violating law. Take $N$ independent draws once for the whole cube. With positive probability every empirical value $`p'`$ differs from $p$ by at most $`(W-w)/(4M)`$. The two-sided Hoeffding bound summed over the cube is at most $`2^{n+1}\exp(-4(n+1))\lt1`$. Fix successful draws nonuniformly. The empirical score gap is at least $`(W+w)/2`$.

Set $`b=\max_{y\in Y}(Mp'(y)-|y|)`$. With $i$ the number of passing tests define the fixed nondecreasing list

```math
 c_i=\min(n+w,\max(0,\lfloor Mi/N-b\rfloor)),\qquad 0\le i\le N .
```

It meets the two inequalities when looked up at the actual count, including both endpoint cases. To implement it, use the $N$ positive circuits with endpoint-valued raw inputs. Their outputs remain endpoints under min/max. Compute all count thresholds by a triangular table, then take the maximum of $`c_0`$ and the minima of $`c_i`$ with the indicator of count at least $i$ for $`1\le i\le N`$. This gives (10). The rational scale, real payoffs and law choices are for circuit design only. No real arithmetic is supplied in the physical circuit.

## Exact adverse law

An equivalent way to fail (9) is to have some $`0\le t\lt1`$ and two laws as above such that, on adding mass $t$ at the all-zero input to the first and at the all-one input to the second and normalizing, the resulting $`\mu',\nu'`$ satisfy

```math
 \mathbb E_{\mu'}T\le\mathbb E_{\nu'}T \ \text{for every allowed }T,\qquad
 \mathbb E_{\nu'}|y|-\mathbb E_{\mu'}|x|
  \lt W\frac{1-t}{1+t}. \qquad (11)
```

These auxiliary atoms need not have the indicated labels. The laws in (9) still have to be on the two actual promises. Indeed a nonconstant monotone test has values zero and one at the endpoints, so dominance is equivalent to $`\delta_s\le t`$. The new weight difference is $`(\Delta+nt)/(1+t)`$. In the forward direction choose $`t=\delta_s`$, which must be less than one since $`\Delta\ge-n`$. Substitution proves both directions. The endpoint adjustment follows the ordered-distribution idea in [Lift2](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/evidence.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`, with signs chosen for this one-direction comparison.

For instance, at $`n=P,\ s=P^5`$ and all large orders, (11) implies the following simultaneous condition. Partition the ports **in any way** into groups of at most $`\lfloor4\ell\rfloor`$ positions. On each group every increasing event is an allowed test by listing its minimal terms, using at most $`(4\ell+1)2^{4\ell}`$ gates. There is a coupling of the two restrictions supported on ordered pairs, separately for each group. To see this, send mass from each first mask to supersets in the second distribution. The upward closure of any set of first masks has second mass at least the first mass of the set, which is the finite capacitated matching condition. The sum of the expected numbers of changed bits under these couplings is the total weight difference in (11). In particular the sum of total variation distances of the projected laws is less than $W$. There need be no common coupling for the groups. Thus any law obstructing this route at halfway has a budget of $`O(\sqrt{\ell})`$ local changes for every such partition after the specified tilt.

## A less expensive amplification for bounded scores

One can also allow a much larger test circuit if it is an integer min/max score. Fix $`1\le w\lt g\le W`$. Give each law pair its own circuit $C$ on $`[0,n+W]`$ of size $s$ such that

```math
 0\le B(z)=C(z)-|z|\le W,\qquad
 \mathbb E_\mu B-\mathbb E_\nu B\ge g. \qquad (12)
```

Here the bounds need only hold on the promise. Enforce them everywhere if desired by clamping with the two shifted counts. The same minimax proof gives a mixture whose expected bonus on every positive exceeds that on every negative by at least $g$.

For each sample draw an additional uniform integer $`u\in[1-w,W-1]`$. Replace all constants by their images under $`j\mapsto\min(n+w,\max(0,j-u))`$. Replace each input by the corresponding image of its two endpoints, using at most two gates to clamp the new endpoint input. This precaution matters because a shifted endpoint can be interior. The maps commute with min and max. At the required positive cut $`|x|+w`$, the probability of passing conditional on $C$ is $`B(x)/(W+w-1)`$. At the negative cut $`|y|+1`$ it is $`(B(y)+w-1)/(W+w-1)`$. These are simply the numbers of allowed shifts below the respective cutoffs divided by the common count.

Thus with

```math
 \rho=\frac{g-w+1}{W+w-1},\qquad
 N'=\left\lceil32(n+1)/\rho^2\right\rceil,
 \qquad D_n(w)\le N'(s+2n)+N'(N'+1), \qquad (13)
```

the last inequality follows by the same sampling argument with tolerance $`\rho/4`$. Fix a count threshold strictly above every empirical negative count and at most every empirical positive count. Take that order statistic of the sampled **chain values** by the triangular table with min/max gates. Cutting it is exactly thresholding the count at that cut, so one order statistic works for all inputs. This implementation uses one shifted copy per sample, without a multiplier for the number of shifts or the number of physical weights.

## Literal return and remaining issue

Take $`W=O(\ell)`$ diverging, and $`w=\lfloor W/2\rfloor`$ in (10). For $`n=P`$, $`s=P^5`$, (10) costs $`O(P^8/W^2+P^6/W^4)=o(P^8)`$. In (13) take $`w=\lfloor g/2\rfloor`$ with diverging $g$ and $`W=O(\ell)`$. Even $`s=P^6`$ costs $`O(P^7\ell^2+P^2\ell^4)=o(P^8)`$. Use [the single shared selector](return.md#the-joint-physical-price), adding $`P(P+1)+4(K-1)+m_0+W_0+2`$ with $`W_0=O(P^{7/2})`$ for both reviewed outputs. The resulting NOT count is $`\ell-\log_2 w+O(1)`$. Thus $`W=\Theta(\sqrt{\ell})`$ in (9) or $`g=\Theta(\sqrt{\ell})`$ in (12) reaches halfway. Order $`\ell`$ reaches the rival upper. Slower divergence still gives an unbounded saving if the respective hypothesis holds, including just on a subsequence.

For the full supplying data at $`n=\Theta(P\ell^2)`$ clamp the result to $`[|x|,|x|+w]`$ by the count table and two guards, $`O(n^2)`$ additional gates. This is then the exact $`R(n,w)`$ task for [the sparse substitution](return.md#a-sufficient-target-and-its-necessary-data-restriction). At the literal receiving cap (10) suffices for $`s\le n^{5-\eta}`$ with fixed $`\eta\gt0`$, and (13) still suffices for $`s\le n^6`$. The bare fifth power at the larger order in (10) only yields any fixed degree above eight by this estimate. Use receiving orders $`P=\Theta(n/\log_2^2 n)`$ with sufficiently small multiplier for a supplying subsequence.

Compare the [relative two-law test](../../reports/2026-12-29-014629-two-laws.md) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b`. That test uses a difference of two ordered bits and a relative error margin. Here a single monotone bit and the **actual mean weight difference** describe a necessary test for the fixed weight-chain scheme, with the converse given above at reduced width and a separately charged degree. The hard open case in (9) is the ordinary monotone advantage for all laws, in particular those that can satisfy the local condition of (11). A proof of (11) for one pair would obstruct the specified test budget. It would take the larger test budget in the necessity direction to rule out the corresponding chain, and a separate argument for general NOT circuits.
