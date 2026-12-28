# Unequal map budgets without a logarithmic loss

Supervisor · 28 December 2026 · [Decision](../../../../../OBLIGATIONS.md) · hand deduction

**Retain and strengthen** the [mixed budget comparison](https://github.com/amcnamara/research-complexity/blob/8979944d3283efc964b8f8cdfbbe36121b1d7e2f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-maps/budget.md). A random half sample can be charged for only the maps that still meet their caps. This removes any dependence on the number of maps from the constant, even with zero caps.

Take a finite family of maps on $N$ labels, with $`B_i`$ bins and caps $`s_i`$. Assume $`16\le d\le N`$, $`4B_i\le N`$, $`B_i\lt N-d`$ and $`0\le s_i\le d/8`$. Every $d$-subset must have at least one map losing at most $`s_i`$ distinct images. Loss is the set size minus its image size. A bound on the number of labels sharing their bin with a peer suffices since it dominates loss. Set

```math
 c_i=s_i+1,\qquad P=\sum_i B_i,\qquad Q=\sum_i c_i^2 .
```

Then

```math
 d^5\le 16384\,P Q^2 .
```

The finite conditions hold eventually under the proposed uniform small-cap and small-bin hypotheses with growing $d$. Indeed coverage implies $`d\le\max_i(B_i+s_i)`$, forcing $`d=o(N)`$ there.

## Price the surviving maps

Draw a uniform set of $`w=\lfloor d/2\rfloor`$ labels. Let $`p_i`$ be the probability that map $i$ still meets its cap. For **every** sample the sum of $`c_i`$ over surviving maps exceeds $`d/4`$. Otherwise add $`c_i`$ fresh disjoint pairs for each survivor, each pair in one bin of that map. Each choice is possible since more than $`B_i`$ labels remain. Each pair increases loss by at least one. The new set has size at most $d$ and all maps fail. Pad to size $d$ if needed since loss never decreases. Thus

```math
 W=\sum_i p_i c_i\gt d/4.
```

For each map individually we have $`d^2 p_i\le256 B_i c_i`$. Here is a direct first-moment proof. Suppress the map index. Balancing bin sizes can only increase the probability of meeting the cap. Given the draws outside two bins of sizes $a,b$ and $j$ draws inside, for $`j\ge2`$ the probability of occupying just one is $`(\binom aj+\binom bj)/\binom{a+b}j`$. Moving one from the larger to the smaller when they differ by at least two weakly decreases this quantity. For smaller $j$ the occupied count is fixed. Iterate as in PRIOR's proof.

Expose the balanced sample in random order and let $`L_t`$ be the loss after $t$ draws. If $`B\lt w-s`$ the desired probability is zero. Otherwise at every step $`\lceil d/4\rceil\le t\lt w`$ with $`L_t\le s`$ at least $`t/2`$ bins are occupied. At least $`(t/2)\lfloor N/B\rfloor-t\ge tN/(8B)`$ unused labels lie in them. The conditional probability of a repeat is at least $`d/(32B)`$. At such a repeat $`\min(L_t,s+1)`$ increases by one. The chance of still being under the cap at each step is at least the final success probability. There are at least $`d/8`$ such time indices. Summing expected increments gives $`s+1\ge d^2 p/(256B)`$.

## Aggregate before taking a bound

Write $`U=\sum p_i`$ and $`R=\sum p_i/c_i`$. Twice applying Cauchy–Schwarz gives

```math
 W^2\le U\sum_i p_i c_i^2\le UQ,\qquad
 U^2\le RW,\qquad d^2 R\le256P.
```

Thus $`W^3\le RQ^2`$, proving the claim. The same sample was used for every map. No independence between maps or uniform choice of a successful map was used.

If the two charged costs require $`P(2E+1)\log N=O(N^{1+\sigma})`$ and $`Q=O(N^{1+\sigma})`$ with $`E=\Theta(N^{1-\gamma})`$, the resulting ceiling is

```math
 d=O\left(\frac{N^{(2+3\sigma+\gamma)/5}}{(\log N)^{1/5}}\right).
```

With fixed positive power slack the strict exponent condition follows. The logarithm in the last display comes from explicitly pricing the signature bits. A cheaper signature or pooled residual query needs its own accounting. This supplies no uniform family of maps or unrestricted decision lower bound.

## Verification

[AverageMaps.lean](AverageMaps.lean) checks the aggregate inequality from the two probability bounds over rationals. [Finite replay](average_maps.py) checked 148 occupancy tails and 768 half samples. In all 298 cases within the pair budget the completed support defeated every map. The sampling and forcing proofs are by hand. This is a supervisor extension pending separate review.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$d/average_maps.py"
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j2 --trust=0 -DwarningAsError=true "$d/AverageMaps.lean"
```
