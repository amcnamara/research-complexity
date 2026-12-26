# A prescribed cap marginal and a fixed list can have different prices

Use [the pointwise middle-third model](signed.md#finite-transfer-at-one-degree) on $`N=\binom V2`$ inputs. Use $`h=\lfloor\log_2 N\rfloor`$, $`R=(\log_2 N)^{3/2}`$. At every sufficiently large labelled order prescribe arbitrary masses $`\pi_0,\pi_1,\pi_h`$ on caps $`0,1,h`$. A cap is an allowance, so a draw may spend less. Let

```math
A_{\rm all}=\pi_1+\pi_h R.
\qquad (11)
```

**Marginal model.** Allow fresh arbitrary finite randomness conditional on the cap, chosen independently of the input. Assume $`A_{\rm all}\ge N^{-b}`$ for some fixed $b$ eventually. For every fixed $`\alpha\ge0`$, the following existence statements are equivalent.

* There is such a law with polynomial mean binary and frozen description costs and pointwise signed advantage $`\gamma_N=\Omega(A_{\rm all}(\log N)^\alpha/N)`$.
* For some fixed $`c\gt0`$, every band of $`\max(1,\lfloor c(\log N)^\alpha\rfloor)`$ consecutive weights has an exact positive circuit for native HALF-CLIQUE, with one polynomial price across starts and orders.

Likewise $`N\gamma_N/A_{\rm all}\to\infty`$ corresponds to some common width tending to infinity. The rate is normalized by the mass at the actual source order. There is no regularity assumption relating masses at different orders.

**Forward.** Take the designated set empty in [(4)–(5)](signed.md#finite-transfer-at-one-degree). At target order $v$ take $`V=v^J`$. Since $`N=\Theta(n^J)`$ for $`n=\binom v2`$, the stated width follows at a fixed exponent. For divergence take a width obeying (5), capped by $`n+1`$. This includes laws spending very different amounts or getting opposite answers in the cap classes. It would be invalid to divide the guaranteed advantage among classes and invoke separate per-class success theorems.

**Reverse.** Suppose all bands of $D$ consecutive weights are available, $`1\le D\le(\log N)^a`$ for a fixed $a$. Shorter intervals can be extended before clipping to zero below and one above by two positive weight tests. At cap zero use fair constants. At cap one use the following list. Let $d$ be the largest odd integer at most $D$.

* Take $N$ complemented input votes, each with one literal guard.
* For $`0\le j\lt N+d`$ take the clipped answer on $`[j-d+1,j]\cap[0,N]`$. At a word of weight $w$ and label $y$, this equals $`[j\lt w+dy]`$. There are exactly $`w+dy`$ ones.
* Fill to $`4N+1`$ rows with equally many zero and one constants. This is integral because $d$ is odd. Use uniform rows.

The number of ones among the first two groups is $`N+dy`$. Thus the signed advantage is exactly $`d/(4N+1)=\Omega(D/N)`$ on every word. This adapts [the literal count at 392ace1af](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/votes.md) to **one fixed list length for all widths**.

At cap $h$ use [LIMIT's fresh groups and wider comparison at 28671e5f1](https://github.com/amcnamara/research-complexity/blob/28671e5f1665534ec0cc6654c357d9a27845a4c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-advantage/groups.md#exact-price-of-ties-and-coincident-switches) as used in [the transfer at 4dfaefff9](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence). This supplies signed advantage $`\Omega(DR/N)`$ on every promised word. For the first search there are $`O(\log N)`$ possible buckets, followed by $`O(\log N)`$ fresh tests. A sufficient price per test family is $`O(N(\log N)^2)`$, including expansion of the positive gates. A cut table indexed by the bucket and fresh count needs only $`O((\log N)^2)`$ entries. Even paying separately for one band circuit, $`O(N^2)`$ weight counting and polynomial selection in each entry keeps one degree. All $`2^h-1`$ prefix descriptions have common polynomial size individually and jointly. The list at cap one also pays full band and count costs per draw. The resulting law has polynomial **maximum** cost. Averaging the three signed guarantees proves the converse. For divergence first cap the given width by $`\lfloor\log N\rfloor`$.

No ordinary-size hypothesis is needed for this equivalence. Ordinary polynomial size **if assumed** provides singleton layers by known-weight complementation. At a growing width the requirement is strictly additional to the input of the construction. We have no proof that ordinary size by itself supplies such width.

## A ceiling independent of sparse matching

For any collection of fixed atoms removed from the charge in (4) subject to the stated count bound, the following holds for inverse-polynomial advantage and all sufficiently large source orders.

```math
A\gt0,\qquad N\gamma_N\le O\left(A\left(\frac{\log N}{\log\log N}\right)^8\right).
\qquad (12)
```

Use the **external** [Cavalar, Kumar and Rossman v2, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20) at $`\delta=1/12`$. For $`s=r^4`$ vertices and clique threshold $r$ it gives monotone circuit size $`s^{\Omega(r)}`$. This special exponent choice avoids rounding the clique threshold. We use only the stated asymptotic consequence.

At target order $v$ suppose all bands of $d$ consecutive weights have one common polynomial price. Take $`r=\lfloor\min(d^{1/8},(v/4)^{1/4})\rfloor`$. For sufficiently large $r$ use a pool of $s$ vertices, joined to a fixed clique of size $`\lceil v/2\rceil-r`$ with the remaining vertices isolated. Now HC is exactly the $r$-clique bit of the pool. It fits because $`s\le v/4`$, and all assignments fit in one of the bands since $`1+\binom s2\le d`$. Plugging constants into its positive answer yields $`r\log r=O(\log v)`$. Therefore the cutoff from $v$ cannot bind eventually and $`d=O((\log v/\log\log v)^8)`$, including bounded $r$. In particular the whole cube is impossible. Apply (5) with its largest allowed $d$, taking $`n+1`$ when $`A=0`$. This proves (12). The [earlier sparse input at 392ace1af, (6)](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#putting-the-control-inside-both-targets) would reduce the exponent cost in (12) to a single logarithm. The polynomial separation below does not use that stronger dependency.

Consequently existence of an inverse-polynomial margin already forces an eventual inverse-polynomial lower bound on (11). A count of $`N^{1-\delta}`$ fixed positive-budget atoms or fewer cannot suffice even alongside **arbitrarily many** zero-cap atoms. If all the atoms together number at most $`N^{1-\delta}`$ and have polynomial **maximum** price, even an arbitrarily tiny strict advantage is impossible. Indeed [the mask lemma](mask.md) and a good embedding freeze them all. Their positive continuations can be combined at the actual weights by one monotone weighted threshold. On the finite input domain take a threshold in the gap, rationalize preserving separation, and clear denominators. [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) gives polynomial positive size regardless of bit precision. Replacing each unbounded gate by its binary tree of distinct predecessors costs at most the number of inputs plus gates per gate. This would give a positive answer on the entire smaller cube.

## Same probabilities, rare high cap, different answers

Take $t$ the least even integer at least $`\sqrt N`$. Prescribe the following list, with equal masses within each type.

| NOT allowance | Total mass | Number of fixed atoms |
|---|---|---|
| Zero | $`1-1/t-1/N`$ | $t$ |
| One | $`1/N`$ | $`4N+1`$ |
| $h$ | $`1/t`$ | $t$ |

All atom masses tend to zero and are at least inverse polynomial. In particular the mean price bound also bounds the cost of each atom by a polynomial here.

**No splitting.** Every atom must select just one deterministic circuit, redesigned as desired. Designate all $t$ high-cap atoms in (4), for instance with $`\delta=1/3`$. The remaining charge is $`1/N`$. Thus an inverse-polynomial advantage must satisfy

```math
\gamma_N=O\left(\frac1{N^2}
\left(\frac{\log N}{\log\log N}\right)^8\right).
\qquad (13)
```

More precisely, for **every** fixed $`\alpha\ge0`$, an advantage of order at least $`(\log N)^\alpha/N^2`$ is equivalent to the common-width assertion above at exponent $`\alpha`$. Use (5) for necessity and the fixed list of length $`4N+1`$ for sufficiency. Assign half the zero-cap atoms and half the high-cap atoms to each constant. The achieved advantage is $`d/(N(4N+1))`$ exactly. This also gives the equivalence for $`N^2\gamma_N\to\infty`$ and divergent width. Thus in the ordinary-size regime the one-NOT list attains at least the singleton scale, with no private coins.

**Splitting allowed.** With exactly the same prescribed cap marginal, $`A_{\rm all}=\Theta(R/\sqrt N)`$. Under the ordinary-size premise the reverse construction already gives

```math
\gamma_N=\Omega(R/N^{3/2}).
\qquad (14)
```

This exceeds (13) by a polynomial factor up to logarithms. In fact splitting **only the high-cap atoms** is sufficient here, since the other types can keep the fixed assignments. No heavy majority atom is involved. The separation of simulations is conditional on having the singleton circuits for (14). The obstruction (13) itself does not assume them.

**When sufficiently many small atoms suffice.** For each prescribed atom independently choose one circuit from its cap's conditional construction. Suppose the resulting mean margin is at least $`\gamma_*`$ at each word, with polynomial worst-case costs. If $`\sum_i p_i^2\le\gamma_*^2/(16(N+1))`$, weighted Hoeffding on signed votes and a union bound give failure at most $`2^N\exp(-\gamma_*^2/(8\sum_i p_i^2))\lt1`$ for retaining at least half that margin. Fix all assignments. Neutral deterministic classes need not enter this sum when their aggregate effect is already accounted for. This suffices for fine lists and makes no optimal threshold claim.

## Two budget controls

* The always-one cap and a law paying $h$ with probability $`1/h`$, zero otherwise, both have expected allowance one. Their charges are one and $`R/h=\Theta(\sqrt{\log N})`$. A prescribed mean by itself loses this distinction. For the second law the useful class can be rare even when the charge grows.
* Without an absolute lower bound on the margin the normalized growth test can fail. Put $`\pi_h=2^{-2N}`$ and $`\pi_0=1-\pi_h`$. Use the full positive DNF with the high allowance and fair constants otherwise. Its cost is at most $`(N+1)2^N`$ so the mean is polynomial. The signed advantage is $`\pi_h`$ and the normalized ratio is $`N/R`$, yet a width of order $`N/R`$ is excluded by the clique projection. Even using maximum rather than mean size one can choose much smaller $`\pi_h`$ and use [the weak positive clique vote](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/votes.md#positive-draws) throughout. These examples exploit that caps are upper bounds.

## Checks

```sh
python3 -B profiles.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Profiles.lean
```

[Integer and rational checks](profiles.py) cover 35,200 direct clip counts, 686,800 fixed vote margins, eight arithmetic charge controls, 493 native orders and 18,750 deletions. [Lean](Profiles.lean) verifies the endpoint comparison, padding and odd length choices with four axiom reports using at most `propext`, `Classical.choice` and `Quot.sound`. The probability, cost and asymptotic statements are hand arguments.
