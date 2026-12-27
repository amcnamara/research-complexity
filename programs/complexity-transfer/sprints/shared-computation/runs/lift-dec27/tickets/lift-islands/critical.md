# Polynomial field cost through the critical probability

**Candidate.** For the [mixed pyramid](placement.md) with independent XOR placement at any density $`p\le p_c`$ there are absolute positive constants $`C,c`$ with the following property. For any $`s\ge0`$, except on an event of probability at most $`C\exp(-cs)`$, there is a disjoint partition into at most

```math
(2n)^C 2^s
```

legal rectangles. In particular the optimum is polynomial with any fixed inverse polynomial error probability, **including at the critical point**, uniformly over fields. For the event of an exponential count at a fixed linear rate the [area-order probability bound](blocks.md#percolation-inputs-and-small-probabilities) remains stronger.

We first give a deterministic separator test. We then charge all its costs to boxes around **one vertex**, even when the subsequent roots depend on earlier answers. The probabilistic ingredients are the [upper crossing estimates and growth](boxes.md) for critical oriented sites and the inequality for disjoint occurrence of increasing events.

## A separator test for each placement

Use the [initial scan and rooted cones](placement.md#a-criterion-up-to-a-polynomial-factor). Inside one cone a current root $u$ has value one. Every other vertex is an XOR site, reachable from $u$ in the retained graph. Any child outside this graph of any retained vertex has value zero. A non-XOR root is allowed. Write $L$ for the maximum time difference from $u$ in the retained graph.

When $L$ is below an absolute constant, use ordinary descent through ones to return a site with all children zero. Otherwise take a smallest vertex cut of all directed paths in the graph from time $`t_u+\lceil L/3\rceil`$ to $`t_u+\lfloor2L/3\rfloor`$. Cut vertices on either boundary are allowed. This is public data. The cut size equals the maximum number of vertex-disjoint paths across that interval by the finite directed vertex version of Menger's theorem. Indeed split each vertex into an incoming and outgoing copy with unit capacity between them. Use capacity exceeding the number of vertices on all other edges, including those from a new source and to a new sink at the two ends. Integral augmentations give disjoint paths, and at termination the reachable side in the residual graph gives a cut of equal size using only split edges.

Read both private bits at each cut vertex. If any has value one, choose one such as the new root and keep just it and its reachable descendants. No path of ones from the old root to this site is needed for the label rule. If all are zero, remove the cut and keep just the vertices reachable from $u$, including $u$. In the latter case no remaining path reaches the end of the chosen interval. In both cases all omitted children of retained vertices are zero, and the new height is at most $`2L/3`$.

Thus for any placement a bound $B$ on the sum of the cut sizes on **every** branch gives cost at most

```math
(2N+4)\,2^{2B+O(1)}. \qquad (1)
```

Each bit transcript in a cone defines a rectangle. There is only one recursive call per branch. This bound needs no cost assumption about finding cuts from the publicly specified graph.

## Charging a branch to its last root

Use centered coordinates $`(x,t)`$ and extend the random placement independently to the whole parity lattice. For now take $`p=p_c`$. Use scales $`h_i=24\cdot2^i`$ starting at a fixed $`i_0`$ large enough for the [box estimates](boxes.md#statement), with $`W_i=W(h_i)`$. Set the descent threshold to $`24h_{i_0}`$. For each larger or equal height choose $i$ with

```math
24h_i\le L<48h_i.
```

Only $`O(\log(2n))`$ scales are used and each occurs at most twice because $`(2/3)^2<1/2`$. Take the entire deterministic list $I$ of possible scales up to $`24h_i\le n`$.

Fix a physical vertex $z$ and a scale $i$. Write $`h=h_i`$ and $`W=W_i`$. The following two variables use only the public placement and $z$.

* Let $`X_i(z)`$ be one plus the floor of the largest horizontal distance from $z$, divided by $W$, attainable by going backward in time along lattice edges from $z$ to some $u$, then forward in time to $y$. Measure the distance to $y$. Both parts must stay in $`|t-t_z|\le50h`$. All sites except the turn $u$ must be open. Zero-length parts are allowed, so $`X_i(z)\ge1`$.
* For each integer $`k\ge1`$ let $`D_i(z,k)`$ be the maximum number of vertex-disjoint open paths crossing a **single** time interval $`[jh,(j+1)h]`$ vertically within $`|x-x_z|\le kW`$. Maximize over integer $j$ for which the entire interval has $`h\le|t-t_z|\le50h`$. For an absolute integer $`B_0`$ fixed below set

```math
Y_i(z)=\sup_{k\ge1}\big(D_i(z,k)-B_0 k\big)_+ .
```

For a particular branch let $z$ be the last root before ordinary descent. Each earlier root $u$ has a directed path to $z$ in its then retained graph. This follows by concatenating the paths to subsequent roots and using nesting. For every vertex $y$ of that graph, reverse the path to $z$ and follow a path from $u$ to $y$. All sites except possibly $u$ are open, and all times are within $L$ of $`t_z`$. Hence the entire graph at that step lies in the spatial interval with $`k=X_i(z)`$.

The middle interval has length at least $`7h`$. It contains an aligned interval of length $h$ at distance at least $h$ from $`t_z`$. Indeed deleting the central open interval of length $`2h`$ leaves a piece of length at least $`5h/2`$ on some side. Each of the disjoint paths certifying the cut size restricts to an open crossing there. The current root is above the beginning of the middle interval in the pyramid and is never required open. Consequently the sum of cut sizes on the branch is at most

```math
2\sum_{i\in I}\big(B_0 X_i(z)+Y_i(z)\big). \qquad (2)
```

The center $z$ can be selected after seeing the entire branch. The bounds below will hold at every $z$ together.

## Disjoint vertical crossings

Fix $`i,z,k`$ and one admissible time interval. By [the range covering argument](boxes.md#growth-across-scales), each path witnesses one of at most $`J\le C_1 k`$ crossing events of probability at most $`1-\delta`$. The event may use a slightly larger box than the interval in space, but a witness consists solely of vertices of that path. Thus $m$ disjoint paths give disjoint occurrence of some multiset of $m$ of these events. For each fixed vector of multiplicities the probability is at most $`(1-\delta)^m`$ by [van den Berg and Kesten, Theorem 3.3](https://sites.math.northwestern.edu/~auffing/papers/vBK.pdf#page=8). These are increasing events in finitely many independent site variables. Disjoint occurrence remains increasing and can be iterated, including repetitions.

Choose $`1-\delta\lt r\lt1`$. Summing over nonnegative multiplicities with total $m$ gives, for this interval, at most

```math
r^m\left(1-\frac{1-\delta}{r}\right)^{-J}.
```

Indeed after factoring out $`r^m`$, drop the sum constraint and take $J$ geometric series. The number of admissible intervals is bounded by 100. Taking $`m=B_0 k+s`$ for nonnegative integer $s$, choose $`B_0`$ large enough that the bound for one interval is at most $`2^{-k}r^s`$. Sum over $k$ and the intervals. Thus $`\Pr[Y_i(z)\ge s]\le 100 r^s`$ for positive integers $s$.

For fixed $z$ these variables are independent on each residue class of $i$ modulo six. They use only times with $`h_i\le|t-t_z|\le50h_i`$ and $`2^6>50`$. The estimate above gives a bounded exponential moment on each scale with a common positive exponent. Multiply within each class and use a union bound on which class carries at least a sixth of the total. For positive absolute constants that may change from line to line,

```math
\Pr\left[\sum_{i\in I}Y_i(z)\ge s\right]\le C\exp(C|I|-cs). \qquad (3)
```

## Horizontal reach over many scales

The $`X_i(z)`$ use nested time windows. We extract witnesses in **spatially disjoint** sets instead. For a fixed integer $`k\ge1`$ there is an event $`F_i(z,k)`$ with

```math
\{X_i(z)\ge k\}\subseteq F_i(z,k),\qquad \Pr[F_i(z,k)]\le C\exp(-ck),
```

depending only on sites in the spatial annulus

```math
k W_i/4 \le |x-x_z| \le k W_i/2 . \qquad (4)
```

For bounded $k$ take the sure event and increase $C$. For large $k$, the walk defining $`X_i`$ must reach distance $`(k-1)W_i`$ or more. Trim between the last inner hit before the first outer hit of (4) and that outer hit. These boundaries have integral coordinates. The trimmed walk stays on one side of $z$. Remove the turn if present, losing at most two steps. Split each time-monotone part at multiples of $`h_i`$. There are at most 210 resulting pieces, since each leg uses at most $`100h_i`$ time. Some open piece has net displacement at least $`(k W_i/4-2)/210`$ in absolute value. Orient it forward in time.

In its aligned time interval this forces horizontal crossings, all in the same direction, of at least $`\lfloor c_1 k\rfloor`$ consecutive strips

```math
[j W_i,j W_i+9W_i/10]
```

wholly in (4), for a sufficiently small absolute $`c_1>0`$ and sufficiently large $k$. Take the union of these requirements over the possible starting strip, direction and aligned time interval as $`F_i(z,k)`$. There are $`O(k)`$ choices. Each list uses disjoint strips, each crossing of probability at most $`1-\delta`$. This proves the exponential bound with the asserted spatial support.

Now fix **any** vector of positive integers $`(k_i)_{i\in I}`$. Group indices by the dyadic interval $`[2^a,2^{a+1})`$ containing $`k_i W_i`$. In each nonempty group choose an index with smallest $`W_i`$ as representative $j$. By [growth](boxes.md#growth-across-scales) there is a fixed $d$ such that $`i'\ge i+d`$ implies $`W_{i'}>4W_i`$. Thus within the group, in each residue class modulo $d$, successive thresholds decrease by a factor of at least two. The first is at most $`2k_j`$ by minimality of $`W_j`$. More precisely, their sum is at most twice the first by the geometric series, giving

```math
\sum_{i\text{ in group}}k_i\le4d\,k_j .
```

Take the heaviest class of $a$ modulo four by total representative thresholds. Its representatives carry at least $`1/(16d)`$ of $`\sum_i k_i`$. For them (4) gives disjoint spatial supports since successive radii differ by a factor greater than eight. For fixed $z$, independence on this deterministic selection proves

```math
\Pr[X_i(z)\ge k_i\text{ for every } i\in I]\le C^{|I|}\exp\left(-c\sum_i k_i\right).
```

Multiply by $`\exp((c/2)\sum_i k_i)`$ and sum over all vectors. The left side after summing dominates the corresponding exponential moment of $`\sum_i X_i(z)`$ by keeping just the vector of actual values for each outcome. On the right are convergent geometric series with a fixed product factor per scale. Therefore (3) holds for the sum of the $`X_i(z)`$ as well.

## Conclusion and scope

Apply the two tail bounds in (2) and take a union over $N$ choices of $z$. The result bounds the **maximum** sum of separator sizes by $`C\log(2n)+s/2`$ except with probability at most $`C\exp(-cs)`$, increasing the constant on the logarithm to absorb both $`|I|`$ and $`\log N`$. Equation (1) gives the claim at $`p_c`$.

For smaller $p$, couple the placement as a subset of a critical placement. In each rooted cone the smaller graph is obtained from the larger by fixing omitted XOR vertices to zero. A retained vertex has exactly its retained children as free children. New isolated parts outside the smaller reachable graph are fixed to zero as well. Thus the partition pulls back without an increase on each cone, and one uses the initial scan for the smaller placement. Equivalently the same charging argument works in any subset, since all its open paths are open in the larger placement. This gives a uniform polynomial bound throughout the stated range.

The separator and probability estimates are hand arguments. [Lean](Critical.lean) checks the location of a time interval away from the chosen center, the scale accounting, dyadic decay, geometric sum and spatial separation. [Finite checks](critical.py) test the two branches for all minimum cuts of the small retained graphs arising from every placement after a forced apex through sides four and five, and 1,000 fixed-seed samples at side seven. They include 9,680 pairs of a placement and an assignment of values on reachable sites at side four, cuts using more than one row, and 5,000 threshold vectors testing the grouping with widths that need not be monotone on nearby scales. Neither these checks nor the upper bound determine the optimal polynomial power at criticality.
