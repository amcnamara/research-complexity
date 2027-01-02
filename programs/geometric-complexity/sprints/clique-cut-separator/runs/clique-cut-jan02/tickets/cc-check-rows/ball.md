# Inequality count for signed coefficients

The converse needs one polyhedral lift in coefficient space. Write $`B(\rho)=\{\lambda\in\mathbb R^m:\|\lambda\|_2\le\rho\}`$, $`m,k\ge1`$. Here is an independent check using **at most $6m-3$ inequalities** for a projected set $P$ with

```math
 B(1/(\sqrt2\,k))\ \subseteq\ P\ \subseteq\ B(1/k).
```

The endpoints are included. This construction is used only in the proof, with no precision or uniformity requirement. It is a variant of the pairwise construction in [Ben-Tal and Nemirovski, Section 2, pp. 198–201](https://www2.isye.gatech.edu/~nemirovs/Mor-LorentzAppr_2001.pdf#page=6).

## Independent construction

Use the $2m$ inequalities $`u_i\ge\lambda_i,\ u_i\ge-\lambda_i`$ at the leaves. At level $j$ starting with $j=1$, group consecutive values into pairs and carry a final unpaired value unchanged. For each pair $u,v$ give its parent $w$ these $2j$ inequalities, using $a=2j$ and $b=2i+1$ for $`0\le i\lt j`$.

```math
 a u+b v\le\sqrt{a^2+b^2}\,w,\qquad
 a v+b u\le\sqrt{a^2+b^2}\,w .
```

Continue until one value remains. Give that root one upper bound $`1/(\sqrt2\,k)`$. All coefficients above are fixed. Parents are nonnegative inductively without extra rows. For the inner ball choose absolute values at the leaves and exact Euclidean norms at each pair. Cauchy–Schwarz verifies both inequalities. The root is the original norm.

To exclude large coefficients suppose $`u\ge v\ge0`$, exchanging the pair if needed. Some $`0\le i\lt j`$ satisfies $`iu\le jv\le(i+1)u`$, also when both vanish. Thus $`|av-bu|\le u`$. For $`E=u^2+v^2`$ one has

```math
 (a^2+b^2)(E-w^2)\le (a^2+b^2)E-(au+bv)^2=(av-bu)^2\le E .
```

If $`E-w^2\ge0`$ reduce the multiplier on the left to $`4j^2`$. For negative difference the resulting upper bound also holds. Sum over pairs, including the carried coordinate at zero loss. Writing $`E_j`$ for the sum of squares after level $j$ gives

```math
 E_j\ \ge\ \left(1-\frac1{4j^2}\right)E_{j-1}
 \ \ge\ \frac{2j+1}{4j}E_0 .
```

The last inequality follows by induction, with equality of the two factors at $j=1$. The step uses $`(4j^2-1)(2j-1)-4j(j-1)(2j+1)=2j+1`$. Thus the root square is at least half the sum of squares at the leaves. This also holds for a single leaf. The root cap implies $`\|\lambda\|_2^2\le E_0\le1/k^2`$ as required.

For the count let $`N_0=m`$ and $`N_j=\lceil N_{j-1}/2\rceil`$. The number of pairs at level $j$ is $`N_{j-1}-N_j`$. Since $`2N_j\le N_{j-1}+1`$,

```math
 2j(N_{j-1}-N_j)+(2j+2)(N_j-1)\le 2j(N_{j-1}-1).
```

Telescoping down to one root bounds all pair inequalities by $4(m-1)$. The leaves and cap bring the count to $2m+4(m-1)+1=6m-3$. At $m=1$ this counts exactly three.

## Audit of the pinned constants

The [parent construction](../cc-adversary-canonical/criterion.md#a-linear-inequality-count-for-the-coefficient-ball) instead pads to a power of two $`p\le2m`$. Zero leaves are constants. The per-level spacing $`\pi/(4j)`$ in the nonnegative quadrant puts the nearest normal within $`\pi/(8j)`$. Thus child norms are multiplied by at least $`1-\pi^2/(128j^2)`$ using $`\cos x\ge1-x^2/2`$. The accumulated factor exceeds $5/6$ since $`\sum_{j\ge1}1/j^2\le2`$ and $`20/128\lt1/6`$. The inner radius is below $`3/(4k)`$. That cap gives norm at most $`9/(10k)`$, which is safely inside the tested radius. Its count is bounded by

```math
2m+1+p\sum_{j\ge1}(2j+1)2^{-j}=2m+1+5p\le12m+1.
```

Both constructions keep the required observations and shift exact. Only the coefficient ball in the implication is replaced, with slack between the two specified radii.

## Coverage

[Ball.lean](Ball.lean) verifies the planar rows for honest values, the nearest-slope inequality for arbitrary feasible values, the loss across paired and carried coordinates, and the accumulated energy and cost for any finite sequence of these layers ending in one value. Its `tree` theorem combines the latter two bounds. The construction of the layers, absolute-value inequalities and final cap are applied by hand. All six printed theorems use only `propext`, `Classical.choice` and `Quot.sound` at trust zero in Lean 4.19.0.

[ball.py](ball.py) checks the planar inequality independently as a concave quadratic in the slope on each of 2,080 intervals per orientation through level 64. It also checks both counts at 4,120 sizes, including either side of powers of two through $`2^{257}`$. Large sizes use counts only.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-rows
python3 -B "$D/ball.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Ball.lean")
```
