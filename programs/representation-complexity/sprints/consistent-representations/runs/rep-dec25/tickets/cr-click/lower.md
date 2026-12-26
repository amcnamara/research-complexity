# A lower bound even after a long blind prefix

MIX · cr-click · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

## Experiment

Use [cr-poisson](../cr-poisson/converse.md#experiment-and-units) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`. There are $n$ masses $`0\le p_i\le1/\sqrt n`$ summing to one. At each site the unknown damping $`\gamma\in[1,2]`$ and efficiency $`\eta\in[1/2,3/4]`$ are fixed. The intensity at integer duration $t$ is

```math
 q_t=\eta(1-Z(t))/2,\qquad Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad Z(0)=1,\quad Z'(0)=0 .
```

Choose any bipartition. In a pool of intensity $`a=\sum q_{i,t}`$ observe **only the click** $`C_a=\mathrm{Ber}(1-e^{-a})`$ from a fresh Poisson count, independently in each pool. Pay $t$ once for the two bits. Allow arbitrary feedback, stopping, free independent randomness, storage, computation and joint decoding. One partition into $d$ cells, sizes differing by at most one, is independent of the experimental randomness given the input. Every input and partition must have probability at least two thirds of simultaneous error at most $`\varepsilon`$ on **all** cell unions. Use fixed $`0\lt\varepsilon\le1/4096`$ and sufficiently large $n$, with integers

```math
 d=10j,\quad 1\le j\le n/40960,\qquad 1\le t\le T,\qquad 3\le T\le n .
```

Let $`x,y`$ be upper bounds on worst expected duration before and **additional** duration after disclosure. Requesting disclosure can itself be a blind stopping decision. The maxima need not occur together. Total duration is charged for both stages. Denote the early and blind optima by $E$ and $B$ respectively. These are infima of worst expected total duration with disclosure before the first or immediately after the last measurement. Write

```math
 B_0=d n^3/T^2,\qquad H=d n^2/T,\qquad L=d^2 n^2/T^2.
```

I obtain the following necessary condition with an absolute constant $`c\gt0`$,

```math
 \frac{x}{B_0}+\frac{y}{\max\{H,L\}}\ge c . \qquad (4)
```

The second denominator is the key difference from [the full-count tradeoff](../cr-poisson/early.md#long-cap). To see it, we need only two physical sites per hidden orientation. No estimate of how much was learned about a layout is required after disclosure.

## Two physical sites per swap

Put $`b=\lfloor n/d\rfloor`$, $`g=d/2`$. Pair the cells. In each pair $j$ put $b$ physical pairs of sites, one site in each cell. A fair independent swap $`W_{jr}`$ chooses which one, for $`1\le r\le b`$. Use $`n-db`$ zeros at fixed locations for balanced padding. There is one independent fair sign $`\sigma_j`$ per pair of cells, indicating which cell takes type $+$ at all its active sites, the other taking type $-$. Use damping one, efficiency one half on zeros, and

| Type | Mass | Efficiency |
|---|---|---|
| $+$ | $`6/(5db)`$ | $`1/2`$ |
| $-$ | $`4/(5db)`$ | $`3/4`$ |

The total is one and the cap holds since $`db\asymp n`$. This is a legal prior by drawing all inputs and partitions before the independent tape. The physical orientations $`\xi_{jr}=\sigma_j\oplus W_{jr}`$, using bit encodings, are independent fair bits. The partition is determined by the swaps and can be taken to reveal them all. Only the orientations determine the physical input. The two types preserve $`\eta p`$. This is the [physical swap argument](../cr-poisson/converse.md#fourteen-positions-per-hidden-orientation) with the hidden within-block subsets removed.

Write $`v=t/n`$. Each active intensity is comparable to $v$ and the difference between the types is $`O(v^2)`$. Indeed the integrated oscillator equation gives $`q_t=\eta p\,2(t-1+e^{-t})+O(v^2)`$ and the slow exponential stays bounded away from zero for $`t\le n`$. See also [the direct calculation](pair.md#response-contrast). In a pool with $k$ active sites let $`k_j`$ count those in pair $j$. Changing one physical orientation changes the mean by $`O(v^2)`$, changing one logical sign by $`O(k_jv^2)`$. Both endpoint means are comparable to $`kv`$. Empty active pools cost zero information.

## The saturation inequality

For $`0\lt a\le b'`$ set $`r=e^{-a}`$, $`s=e^{-b'}`$, $`u=b'-a`$. Adding the two directed binary divergences gives

```math
 \begin{aligned}
 D(C_a\Vert C_{b'})+D(C_{b'}\Vert C_a)
 &=(r-s)\left(u+\log\frac{1-s}{1-r}\right)\\[0pt]
 &\le (r-s)\left(u+\frac{r-s}{1-r}\right)
 \le \frac{u^2}{e^a-1} . \qquad (5)
 \end{aligned}
```

Use $`0\le r-s\le ru`$ and the log tangent. Thus either directed KL in nats is bounded by this expression at the smaller mean. Unlike the full-count estimate with denominator $a$, this has the additional bound $`4u^2/a^2`$ because $`e^a\ge(1+a/2)^2`$.

For **one common history and chosen mask**, let $`D_j`$ be the KL of this pool's click under a flip of sign $j$, with all other variables fixed. Write $`c_0kv`$ for a lower bound on the compared means. Then

```math
 \sum_{j=1}^g D_j
 \le C\,\frac{v^4\sum_j k_j^2}{\exp(c_0 k v)-1}
 \le C'\min\{v^2,\ v^3 n/d\}. \qquad (6)
```

Use $`\sum k_j^2\le k^2`$ with the quadratic denominator and $`\sum k_j^2\le2bk`$ with the linear one. This simultaneous bound holds even when a policy concentrates the entire informative side on one known pair. Add the two independent pool bounds. The minimum controls both very small masks and saturated masks.

## Information at the two stages

Fix the tape first. Truncate at a finite shot horizon with padding after termination, revealing the partition to the test even if disclosure has not been reached. Denote the blind and subsequent records by $`X,Y`$, including decisions to stop or disclose. Let $`\sigma_{-j}`$ omit sign $j$ and use a similar convention for rows of swaps and orientations. The quantity to bound is

```math
 \mathcal I=\frac1g\sum_{j=1}^g I(\sigma_j\mathbin{;}X,Y\mid W,\sigma_{-j}) .
```

**Before.** Blindness gives

```math
 I(\sigma_j\mathbin{;}X\mid W,\sigma_{-j})
 \le I(\sigma_j,W_j\mathbin{;}X\mid W_{-j},\sigma_{-j})
 = I(\xi_j\mathbin{;}X\mid \xi_{-j}).
```

The inequality adds the swaps to the unknown variables by the chain rule. For the equality the remaining orientations are independent fair bits given the other signs and swaps, and all blind likelihoods factor through the physical input, including the disclosure decision. By independence of the physical bits and the entropy chain rule the right side is at most the sum over that row's individual bits of their information given all other bits. Each term is at most the expected KL from the true record law to the law with that bit flipped, by convexity in the reference. The sequential KL chain rule evaluates the comparisons under the same true histories. One active pool touches at most $k$ physical pairs. By (5) each costs at most $`C v^3/k`$. The two pool bounds therefore sum over physical bits to at most $`C v^3`$ per shot. Averaging tapes and dividing by $g$, the contribution is at most $`C x/B_0`$.

**After.** Conditional on $`X,W,\sigma_{-j}`$, the binary prior on $`\sigma_j`$ may be arbitrarily tilted. At every additional history its conditional information in the next response is still bounded by the posterior average of the two directed KLs to a sign flip. Indeed the reference law for information is the posterior mixture and convexity gives this inequality for any mixing weights. This is a bound under the actual history distribution. At fixed true input and history the decision is common to all sign comparisons, so sum (6) before averaging histories. Since

```math
 \frac1g\min\{v^2,v^3 n/d\}
 \le 2t\min\{T/(dn^2),T^2/(d^2n^2)\},
```

the conditional information chain rule and integration over tapes give

```math
 \mathcal I_{\rm av}\le C\left(\frac{x}{B_0}+\frac{y}{\max\{H,L\}}\right) . \qquad (7)
```

Here the subscript denotes averaging the fixed-tape quantity. No conditioning on a typical pilot event or fixed list length enters the price. All rare continuations are included at their true probabilities.

## Why joint accuracy forces information

Signs differing on fraction $f$ of cell pairs give true answer lists at supremum distance $`f/5`$, by selecting every cell of positive difference. Decode the nearest true list for the disclosed partition, whether or not the reported answers form a probability vector. On success the sign error fraction is at most $`10\varepsilon`$. Thus the limiting expected error is at most $`1/3+10\varepsilon`$.

Each fair sign remains fair initially given all other signs, swaps and tape. At a final posterior probability $p$ for that sign the optimal error is $`1/2-|p-1/2|`$. Pinsker relative to its initial law and Jensen give average error at least $`1/2-\sqrt{\mathcal I_{\rm av}/2}`$, even with that extra information. This is at least $`7/16`$ when $`\mathcal I_{\rm av}\le1/128`$. Finite expected duration makes the probability of unfinished runs tend to zero. Apply the contradiction at large finite horizons to prove (4).

For **full counts** the same reasoning retains the blind bound and the $L$ lower bound after disclosure. Use Poisson divergence at most squared mean difference divided by the reference mean instead of (5). It gives

```math
 x/B_0+y/L\ge c'. \qquad (8)
```

It does not supply the $H$ term on this family. [The restricted-input construction](pair.md) shows this distinction is necessary.

### If sparse choices are ruled out

As a separate stress test suppose each permitted side contains at least $`n/4`$ sites. On the same inputs each has $`k\gtrsim n`$ active sites since fewer than $d$ sites are padding. The summed blind cost per pool before division by $g$ is now at most $`C k v^4/(\exp(c_1 t)-1)\le C' t/n^3`$. The summed sign cost after disclosure is at most $`C k b v^4/(\exp(c_1 t)-1)\le C' t/(dn^2)`$. Both estimates use boundedness of $`t^3/(\exp(c_1t)-1)`$ for $`t\ge1`$. Thus $`x/(d n^3)+y/(d^2n^2)\gtrsim1`$ regardless of cap. At fixed $d$ and $`T=n`$ this raises even the early lower bound from the unrestricted order $n$ to at least order $`n^2`$. No matching upper bound for this extra restriction is used.
