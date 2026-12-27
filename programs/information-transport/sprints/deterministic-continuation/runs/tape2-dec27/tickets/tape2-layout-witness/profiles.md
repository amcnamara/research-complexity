# Where the shortest certificates occur in a fixed profile

Use [the literal experiment](literals.md) and [the price of a restriction](volume.md). The following is a **pointwise** question. A certificate can select its locations knowing the entire negative. The [adaptive comparison](adaptive.md) treats a procedure that must first find those locations.

## Optimize over all restrictions

Let $`b_i=\min(h_i,Q-h_i)`$ be the minority count in chunk $i$, counting ones at a tie. Write $`A=\sum_i b_i`$ and $`E=\sum_i\log\binom Q{b_i}`$. Define $F(r)$ for integers $`0\le r\le A`$ by ordering rows in **increasing** $`b_i`$ and spending $r$ observations on their minority entries, exhausting each row before beginning the next. If $`s_i`$ are the resulting allocations, put

```math
F(r)=\sum_i\log\frac{\binom Q{b_i}}{\binom{Q-s_i}{b_i-s_i}}.
```

Then $F(r)$ is the largest $I$ achievable by any $r$ true observations on **any particular mask** in this profile. In particular $F(0)=0$, $F(A)=E$ and the increments are at least one. Additional observations beyond $A$ cannot increase $I$.

* In a row of minority weight $b$ with $`s\le b`$ observations the remaining minority weight lies in $`[b-s,b]`$. Its distance from either end of $`[0,Q-s]`$ is at least $b-s$, so symmetry and unimodality give the smallest remaining binomial at $b-s$. Querying only minority entries attains it. For $s\gt b$ any benefit is already attained at $b$. On increasing $s$ by one before exhaustion the additional price is $`\log((Q-s)/(b-s))\ge1`$.
* After this reduction, let $x$ be a row's unqueried minority count and $c=Q-b$ its original majority count. Its remaining number of arrangements is $`V(c,x)=\binom{c+x}x`$. We want to minimize their product with fixed total $A-r$ remaining.
* Consider two rows with minority capacities $`b_1\le b_2`$ and residual counts $u,v$ respectively. Transfer $`t=\min(u,b_2-v)`$ unqueried entries from the first to the second. Then $`u-t\le v`$ since $`u\le b_2`$. For $`a\le c`$ and $`x\le y`$ we have

```math
V(a,y+t)V(c,x)\le V(a,y)V(c,x+t).
```

Indeed each successive ratio is $`1+a/(y+j)`$ or $`1+c/(x+j)`$ at increment $`1\le j\le t`$. Take $`a=Q-b_2`$, $`c=Q-b_1`$, $x=u-t$, $y=v$. The exchange does not increase the product. Fill the largest residual capacity first in this way and continue with the next, stopping when the residual is exhausted. Equivalently the observations exhaust the smallest minority rows first.

## Uniform and typical conclusions

For any base $P$ let $Y_P$ count **all** YES words within Hamming distance $M$ of it. Use two budgets $`d_{-},d_{+}`$ as follows. The same bounds then hold simultaneously for every profile on the given base.

| Base | $`d_{-}`$ | $`d_{+}`$ |
|---|---|---|
| Every seed | $`D-E_0`$ | $D$ |
| Except mass $`2^{-\Omega(S)}`$ under a uniform seed | $D-T$ | $D-T$ |
| Except relative mass $`2^{-\Omega(S)}`$ under a uniform seed at any fixed seed row weights | $`D-E_0`$ | $`D-E_0`$ |

The first budget makes $`I\le d_{-}-25S\ell`$ sufficient for a compatible YES by [the completion theorem](volume.md). The second gives $`\log Y_P\le d_{+}+cS`$ for a sufficiently large absolute $c$. For the uniform seed statements, the balls around **distinct** planted words are disjoint by [separation](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/recovery.md#uniqueness-at-full-length). Each base has multiplicity at most $`2^Q`$. Divide $`2^{D+O(S)+Q}`$ by the seed class size and use Markov's inequality with factor $`2^S`$. This one exceptional event concerns the base alone.

Let $R(d)$ be the first $r$ with $`F(r)\ge \min(d,E)`$. For a profile containing negatives let $`c_{\min}`$ minimize $c(z)$ over its genuine NOs. Then

```math
R(d_{-})-O(S\ell)\ \le\ c_{\min}\ \le\ R(d_{+})+O(S). \qquad (5)
```

On each of the typical base classes this locates the minimum up to $o(D)$ for **every** nonempty negative profile. The lower bound holds for **each individual NO**. For the upper bound one has the following more precise alternatives with $C=c+2$.

1. If $`E\lt d_{+}+CS`$, then $`A\le R(d_{+})+CS`$. All NOs satisfy the upper estimate.
2. Otherwise take $`r=R(d_{+}+CS)`$. For a **uniform mask in this fixed profile**, except with probability at most $`2^{-2S}`$ the word is a genuine NO with a certificate of size at most $r$. The upper estimate in (5) follows by existence. The probability bound holds for each profile, without requiring a common mask across different profiles.

**Proof.** Every NO can be certified by listing all $A$ minority entries. On any shorter certificate $`F(c(z))\gt d_{-}-25S\ell`$. Since $F$ increases by at least one per observation, this gives the lower estimate even if $E$ is below $`d_{-}`$. The same increment bound gives case 1 and $`R(d_{+}+CS)\le R(d_{+})+\lceil CS\rceil`$ in case 2.

In case 2 choose a uniform mask, then in each row choose $`s_i`$ uniformly random locations among the actual minority entries at the optimum allocation. Marginally these are independent uniform $`s_i`$-subsets of the rows. A fixed compatible YES matches with probability

```math
\prod_i\frac{\binom{b_i}{s_i}}{\binom Q{s_i}}
=\prod_i\frac{\binom{Q-s_i}{b_i-s_i}}{\binom Q{b_i}}
=2^{-F(r)}.
```

The probability of any matching YES is at most $`Y_P 2^{-F(r)}\le2^{-2S}`$. Every YES and every NO lacking such a short certificate always has a match in this experiment. This proves case 2. The argument uses a random choice of witnesses only for a counting conclusion.

## High-entropy examples

Take exactly $k$ rows, all with minority fraction $`p=b/Q`$ bounded below by a constant. Then $`F(r)=rH_2(p)/p+O(kn+Q)`$. Indeed the full rows contribute $`\log\binom Qb=QH_2(p)+O(\log Q)`$ each and at most one row is partial. When $`E\ge d_{+}+CS`$ the typical base rows of the table give

```math
c_{\min}=\frac{p}{H_2(p)}d_{+}+O_\mu(S\ell).
```

In particular on **half-full rows**, every seed has $`c_{\min}`$ between $`(D-E_0)/2-O_\mu(S\ell)`$ and $`D/2+O_\mu(S)`$. For typical uniform seeds it is $`(D-T)/2+O_\mu(S\ell)`$, and a uniform mask in that profile almost always realizes this order and coefficient on its own. On any typical base with $`E=d_{+}+O(S\ell)`$ and some negatives, even the per-word range narrows to $`A-O(S\ell)\le c(z)\le A`$.

The [paired law](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md) can depend on the seed in both its profile and its arrangement. The per-word lower bound works after both choices. The typical **base** statements use its unaltered seed marginal. A fraction of masks in case 2 does not give a probability over its chosen negatives.

## Checks

[Order.lean](Order.lean) proves the finite ratio comparison and the transfer inequality. Both `marginal` and `transfer` use `propext` and `Quot.sound` in Lean 4.19.0. [profiles.py](profiles.py) compared the sorted allocation to full dynamic programming over all mixtures of fixed zeros and ones on 3,002 four-row profiles, 103,102 budgets in total. A finite test counted 21,844 mask and test choices of 329 types, including mixed signs, against the ratio in (2). The tree tests are described in [adaptive.md](adaptive.md). The application to circuit witnesses, product optimization and asymptotic estimates remain hand arguments.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness
python3 -B "$d/profiles.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d/profiles.md"
```
