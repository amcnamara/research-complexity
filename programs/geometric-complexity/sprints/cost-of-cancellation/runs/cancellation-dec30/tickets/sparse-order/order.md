# Which row restrictions make one aggregate expensive?

**MODEL, author audit.** On the [previous sparse mask](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/mask.md) it suffices to identify the three bit terminals of each label and forbid a displayed pair from coexisting with either endpoint flag. One-hot prefix strings, global reciprocity and uniqueness of raw completions are dispensable for the projected lower bound. Dropping either family of local restrictions admits a linear ordinary lift even with the sum. These are restrictions **on binary records before taking their hull**.

All historical ticket files cited here are pinned at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. This is a reproduction and a refinement of [sparse-count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/result.md). It carries no independent CHECK verdict. The [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) concerns the existence and reading of covers. The [cancellation closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) left this projection and its cost as candidates. No geometric realization premise is needed here.

## Compare the same slots

For integers $t,m$ put $n=t+m$, $t,m\ge2$, $r=n(n-3)$, $N=4\lceil r/4\rceil$, $s=9N/2$ and $T=N+s$. Use the [triangular dictionary](../../../../../cancellation-boundary/EXPERIMENT.md#one-graph-of-measurements) on $T$ rows in any one fixed order. In row $i$ a position $a_{ij}$ addresses every other row $j$ in increasing order. The positions and the prefix bits before, between and after them are initially independent. Singles, consecutive position products, reciprocal products and the three pair products in each position and its two adjacent prefixes are measured.

There are $N$ bit rows and $s$ matching rows. Give each label $b$ three distinct private port rows $j(b,h)$, $h=1,2,3$. Other matching rows are spares. The mask connects port rows by a perfect matching of links specified below. Before any price, take these outputs.

| Slots | Literal before restriction | After mixed restriction |
|---|---|---|
| $N$ bits | $x_b=X_{b2}$ where $X_{bh}=a_{b,j(b,h)}$ | All $X_{bh}=x_b$ |
| $s$ flags | $y_{bh}=a_{j(b,h),b}$ and the first-label position on each spare | Indicator of that exit |
| $3N/2$ links | $e_{ij}=a_{ij}a_{ji}$ | Indicator of taking that pair |
| $2N$ products | $z_{bh}=X_{bh}y_{bh}$ for $h=1,2$ | $x_b y_{bh}$ |
| One extra coordinate | $U=\sum_b X_{b3}y_{b3}$ | $\sum_b x_b y_{b3}$ |

Mixed restriction fixes bit rows to constant positions and zero prefixes. Each matching row makes exactly one choice with prefixes equal to cumulative sums. Choices between matching rows must be reciprocal. Exits to bit rows may repeat. Equivalently one has arbitrary bits, a partial matching and one freely chosen exit per unmatched row. These restrictions are facial in the full dictionary by minimizing the sum of squared binary disagreements and squared prefix recurrence errors with fixed endpoints. Equating *means* after projection is unsafe. For example the equal mixture of terminal states $01,10$ has equal means but always disagrees.

On the mixed display each link permits just the five triples $(a,e,b')$ with $e+a,e+b'\le1$, where $a,b'$ are endpoint flags. Every combination of allowed triples occurs independently of the bits and spare flags. Take the indicated pairs and exits and use an alternative exit on any remaining row. Thus just imposing these binary exclusions and the bit-terminal identifications on the unrestricted dictionary gives exactly the same projected hull. All combinations lift even to the mixed records. The old and new dimensions are $9N$ and $9N+1$ in both orders. From the zero display vary any one bit, flag or link alone. Mixed second differences of a bit and its flag give the product units, including the final unit via port three. The unrestricted images contain these points.

**Literal early deletion.** One simplex on six independent bits per label, plus intervals for links and spares, costs $64N+6N=70N$ inequalities. More tightly, the first port projects to $0\le z_{b1}\le y_{b1}\le1$, the second to a four-state simplex and the third to a flag interval plus an unobserved product in $[0,y_{b3}]$. Only the sum of the latter intervals matters. This gives

```math
(3+4+2+6)N+2=15N+2,\qquad 0\le U\le\sum_b y_{b3}.
```

All factors are independent before summation. At a binary record $x_b=0$, $X_{b3}=y_{b3}=1$ already breaks the proposed identity for that summand. Even if one restores all bit equalities alone, a star of three product tables per label and the independent intervals cost $18N$ with the sum. If one instead keeps all link exclusions but splits every label into terminal classes of size at most two, the incidence graph has maximum degree two. Its nodes are classes, flags and links, with class–flag product edges and link–flag exclusion edges. It has linear size. Paths use the tables below. In each cycle condition on one binary node, using the two resulting path tables scaled by their mixing masses, with the incident edges attached to fixed copies of that node at both ends. Nonnegative masses summing to one and consistent marginals glue these two distributions. This is again a linear ordinary lift. The argument covers the full matching-row rule with no bit tying. It does not assert minimality of any single row restriction.

## Old mixed control

Use cyclic groups of $n-3$ labels, with the zero or two extra labels appended to group one. In concatenated cyclic order connect each third port to its successor's second port. At group boundaries the second port reads the cycle edge. In each group assign first ports in increasing noncycle neighbor order, one per such neighbor. Connect the assigned ports of each noncycle pair and let the larger group read. Connect the two extra first ports together if present. Orient each reading link toward the reader. Other links are internal. All third ports are sources.

Before appending $U$, every first-port link between labels $a,b$ gives one path. With $a',b'$ their respective predecessors, it is

```math
y_{a'3},e_{a'a},y_{a2},x_a,y_{a1},e^{(1)}_{ab},
y_{b1},x_b,y_{b2},e_{b'b},y_{b'3}.
```

The successor links are indexed by their destinations, so even coincident label pairs share no nodes. Each third flag is a leaf. These $N/2$ paths exhaust the nonspare data, with four products on adjacencies per path. Their $4\cdot5^3=500$ states reflect two bits and three independent link triples.

* **Ordinary inequalities.** For an exclusion use the joint masses $(1-e-y,y,e,0)$ and for a product use $(1-x-y+z,y-z,x-z,z)$. Require the potentially nonzero masses nonnegative. Along a path start with the first marginal and condition forward with the given tables. An arbitrary conditional at a zero-mass state has no effect. This realizes every feasible vector of means. Spares are intervals, giving $(6\cdot3+4\cdot4)N/2+3N=20N$ inequalities. This is the tree principle in [Wainwright and Jordan, Proposition 4.1](https://www.cs.columbia.edu/~blei/fogm/2025F/readings/WainwrightJordan2008.pdf#page=78).
* **Separate scalar circuit.** Use two states per position with entry prices and product bonuses on transitions between two ones of product edges. There are $38=4+6\cdot3+4\cdot4$ arcs including entry and exit, and $23$ nonsource nodes. Combining incoming values costs $15$ binary maxima per path and one per spare, hence $9N$ physical maxima. There are $O(N)$ affine additions and wires, constant maximum depth per component and logarithmic additional depth for a binary sum. Integral prices bounded by $B$ need $O(\log(2+NB))$ bits for totals. The matching implementation adds one diagonal at each internal node of the split directed graph, giving $46$ vertices and $60$ edges per path, six of each per spare, in all $32N$ vertices and $39N$ edges. Acyclicity excludes any other matching components besides a source-to-sink path and unused diagonals.
* **Ties.** All maximizing paths remain available by keeping all tied predecessors. This represents displayed records. To restore mixed assignments, remove chosen pairs and flagged rows, take any partial matching of the remaining rows avoiding every displayed link, and choose any of $N-1$ alternative exits per unmatched row. This describes the complete fiber even at zero price. Enumerating those assignments is outside the scalar cost.

## Exact exposure and cost of the inverse

Call every nonreader port bound. For the new mixed hull $P$ take

```math
 A=2\sum e+\sum_{\rm rows}y-\sum_{\rm bound}(x+y-2xy).
```

The third products enter exactly as $2U$. The deficit $\delta=s-A$ counts uncovered rows plus bound disagreements. A hidden pair leaves two uncovered rows. At zero deficit both flags on every link are $1-e$. Internal links synchronize each group to a bit $X_i$, and the reader in group $j$ sees its source group bit $X_i$ on its flag. Its product is $X_iX_j$. This holds also on the wraparound link and the internal padding link imposes no extra restriction. Every input has one mixed completion, since each row now takes a displayed action.

Select one bit per group and one reader product per group pair by $\pi$. These are the coordinates of the correlation hull $C_n$. The inverse sends each bit and each bound product to its group single, both flags to the source single, the link to one minus that single, each reader product to its selected pair, and every spare flag to one. Finally $U=\sum_i \lvert G_i\rvert X_i$ for copy groups $G_i$. Thus both maps compose to the identity on generators, hence on hulls. There are $n+\binom n2$ selections, $9N$ scalar assignments each with at most one variable input, and $n$ weighted inputs to the sum. This uses $O(N)$ wires, $O(N\log(2N))$ indexed bits and no maximum. The transpose collects coefficients with $O(\log(2N))$ extra bits for bounded integer prices and keeps the constant shift. Computing the extra reading off the face requires $N$ third products or XOR conversions and an actual sum.

On a mixed winner all other exits and pairs vanish. A bit row repeats its single, while each matching row chooses between its two designated positions or has a fixed spare exit. Its prefix and every within-row product is constant, a single or a complement. Reciprocal bit-row products are singles or group pairs. Reciprocal exit products are the already described products, zero, or a first-label bit on a spare. XORs follow by $x+y-2xy$. Printing **all** those rows costs $\Theta(T^2)$ entries and $O(T^2\log(2T))$ indexed bits. A dense mixed array with all matching pairs has dimension at least $\binom s2$ already, by varying one pair from the all-exit record. The sparse cost comparison does not apply in that dimension.

## Sharp price test

Use the [ordered prefixes](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. For $t$ selector singles $Y_i$ and $m$ payload singles $Z_j$, write $u=\sum Y_i$, $v=\sum Z_j$, $p=m^2+1$. Give each selector an independent ranking $a_i$ of the payload labels, starting at one. Expand squares into singles and pairs on binary words before applying the following secondary form to $\pi$.

```math
 B=v^2-\sum_{ij}(2a_i(j)-1)Y_i Z_j-p(u-1)^2+p .
```

On a consistent record $u\ne1$ gives at most $m^2$. For a single selector, the first $v$ odd numbers sum to $v^2$ and any other $v$ positions cost strictly more. Exactly the $t(m+1)$ prefixes including empty and full score $p$.

Off the face mark groups with uncovered ports or bound disagreements. Each marked group spends at least one unit of deficit. Let $a$ and $g$ count selected marked and unmarked selectors. Between two unmarked groups the reader is correct. Keeping only the compulsory negative selector terms and bounding all payload terms gives

```math
 B\le p(g+a)-p g(g-1)+p-1
   =p(1+a-(g-1)^2)+p-1 .
```

This is at most $p(1+\delta)$ unless $a=\delta$ and $g=1$. In that case all payload groups are unmarked, and the one unmarked selector's odd charges pay for the whole payload square. This proves the same bound. Hence $(p+1)A+B\pi$ attains $(p+1)s+p$ exactly on the intended prefixes, with loss at least $\delta$ elsewhere off the face. Its largest absolute coefficient is at most $3(p+1)$ because each bit has at most three primary deductions and nonnegative secondary bonus, and a reader product has no primary coefficient.

For sharpness activate just the first two selectors. Replace their link's two exits by its pair. Only the bound source disagrees. Alternatively keep its exit and give the reader an unobserved exit. Both changes erase the selector pair with $\delta=1$ and $B=2p$. Thus multiplier $p$ ties and smaller multipliers lose. At $n=4$ these are exactly the extra displays for each of the four orders. They add one and three mixed assignments respectively. [ties.py](ties.py) checks the complete $250000$ nonspare records with spare rewards strict. It finds six genuine displayed winners per list at multiplier six and eight at five, with ten mixed winners at five. The threshold is for this prescription. For an arbitrary integral secondary price $w$, multiplier $1+\lVert w\rVert_1$ suffices by binary range, costing $O(\log(2N))$ additional bits.

The replay used `python3 -B ties.py` here and `python3 -B` on `mask.py`, `prices.py`, `raw.py` and `regions.py` in the pinned sparse-count directory. Their checks passed, including 500 path states, the four small order lists, 4,088 path patterns and 1,331 pyramid prices. These finite checks supply no general positive lift theorem.
