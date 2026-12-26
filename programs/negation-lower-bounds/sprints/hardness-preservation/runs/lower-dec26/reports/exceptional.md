# One exceptional deletion per positive comparison

**Supervisor · [global](../../../../../OBLIGATIONS.md) · proposed method boundary.** For the same two degree-two templates, the [reviewed site obstruction](https://github.com/amcnamara/research-complexity/blob/31128e46ec3f94f2ce94834dee1a6314ac43be96/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-loss/review.md) changes from superpolynomial to between linear and linear times logarithmic when **one** exceptional deletion per input per site is allowed. This concerns the [ordered cover (10)](https://github.com/amcnamara/research-complexity/blob/31128e46ec3f94f2ce94834dee1a6314ac43be96/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/loss.md#what-must-be-certified-at-a-comparison). The upper bound supplies such a cover. There is no conclusion that a cover alone implements the final separator.

## Statement

Use $n=7m$ vertices, $`N=\binom n2`$, $`d=\lfloor\log_2 N\rfloor`$ and $g=d+1$. Take $`M\in\{m-1,m\}`$ with $M-g=2a$ even. On $m$ blocks of four vertices start with two independent edges per block. A bridge can join each pair into a path. The lower graph has $a$ bridges and a cycle on the other $3m$ vertices. The upper has $a+g$ bridges and the cycle with one edge missing. These two orbits have weights $w=5m+a$ and $w+d$. No lower copy fits in an upper forest.

A site proposes an edge set $`P_j(z,h)`$ increasing in the input and earlier replies. Each input has one trace, independent of its partner. For every ordered pair of relabelled lower and upper graphs $x,y$ some site must have ordered histories $`h_x\le h_y`$ and
```math
x\subseteq u=P_j(x,h_x),\qquad v=P_j(y,h_y)\subseteq y,\qquad |v|\le |u|+c .
```
Write $`\lambda_j(z,e)`$ for the number of proposed edges lost on deleting $`e\in z`$ with the history of $z$ frozen. Each site may have its own exceptional positions. Count $q$ sites, allowing arbitrary sharing and positive binary AND and OR gates.

For $c=0$ compare the two conditions.

| Allowed loss at a site | Necessary or sufficient site count |
|---|---|
| At most one on every deletion | The review gives a lower bound of $`2^{\Omega((\log n)^2)}`$. |
| At most one except on one deletion for each input | Every cover needs $`q\ge (1-o(1))3m`$. There is one with $`q=O(n\log n)`$, loss at most $g$ everywhere and polynomial total binary gates. |

The exceptional case lower bound only restricts the lower inputs at their own histories. The maps are positive on the whole cube and ignore histories. On either orbit **every site** has mean loss at most $1+d/w$ for a uniform present edge. More generally each fixed positive integer moment is at most $`1+g^p/w`$ for moment order $p$. In contrast, for any polynomial cover at almost every lower input, the mean of the **maximum across sites** is at least $(3m/w)(g-O(1))$. Thus controlling each site's average cannot replace controlling the average after choosing a site.

## The lower estimate with a variable broken edge

Fix integers $`1\le b`$, $`0\le c`$ and $`b+c\lt g`$. Choose disjoint uniform $a$-sets $S,H$ among the $M$ bridge positions. The lower uses $S$, the upper all active positions except $H$. Independently choose a uniform cycle edge $f$ to delete in the upper graph. Allow an independent common uniform relabelling of every vertex. In particular $x$ is uniform on its orbit and, given $x$, $f$ is uniform on its unique long cycle.

For fixed relabelling and fixed $f$ consider the event that a given site succeeds **and** has $`\lambda_j(x,f)\le b`$. Its probability is at most
```math
\delta_b=2\binom{d+b}{r}\left(\frac{g}{a+g}\right)^r,\qquad
r=\left\lceil\frac{g-b-c}{2}\right\rceil . \qquad (1)
```
Indeed $`x-f\subseteq y`$ gives $`|u\setminus v|\le b`$ by freezing and order. Hence $`|v\setminus u|\le b+c`$. The two lists $`u\setminus x,y\setminus v`$ have total size at most $d+b$, and together hit at least $g-b-c$ members of $`y\setminus x`$. Truncate each separately to empty above size $d+b$. Some list hits at least $r$ differences. With either endpoint fixed, the differences are a uniform $g$-subset of $a+g$ positions. Union bound over its own marked $r$-sets and the two ends, exactly as in [the incidence proof](https://github.com/amcnamara/research-complexity/blob/31128e46ec3f94f2ce94834dee1a6314ac43be96/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-loss/review.md#counting-without-conditioning-on-success). This uses no bound on losses away from the event and never conditions the count on success.

If every site at every lower input has at most $t$ cycle edges of loss greater than $b$, averaging first over $f$ given $x$ bounds the probability of any such site by $qt/(3m)$. Thus
```math
1\le q\left(\frac{t}{3m}+\delta_b\right). \qquad (2)
```
For $b=1,c=0$, $`\delta_b`$ is at most $`2^{-\Omega((\log n)^2)}`$ since $`r=\Theta(\log n)`$ and $`(d+1)g/(a+g)=O((\log n)^2/n)`$. Taking $t=0,1$ proves the two lower estimates.

Even without $t$, the chance that **all** sites have loss at most $b$ on the sampled edge is at most $`q\delta_b`$. If $`q\le n^A`$ and $c=0$, choose a fixed integer $`s\gt A+2`$ and put $b=g-2s$ for large $n$. Now $r=s$, and $`3m q\delta_b=o(1)`$ by (1). The expected number of cycle edges with no larger loss is at most that quantity. Except on a vanishing fraction of lower inputs, every cycle edge therefore incurs loss greater than $g-2s$ at some site. This proves the asserted average of the maximum. The maximizing site may depend on the edge.

## A cover by stars

Use $`K=\lceil 40\ln n\rceil`$ subsets of the vertex names such that for any name and any set of at most two other names, one subset includes the name and misses the others. Independent fair inclusion at each subset works with positive probability for large $n$. Each requirement fails with probability at most $`(7/8)^K`$ and there are at most $`n^3`$ requirements. Fix a successful family nonuniformly.

For each vertex and each subset make one guard, the OR of incident edges whose other endpoint belongs to that subset. Some edge of $x$ is missing in $y$. At its first endpoint use a subset containing its second endpoint and avoiding all neighbours in $y$ of the first. There are at most two. This guard $J$ is high on $x$ and low on $y$.

Apply the [positive prefix erasure (16)](https://github.com/amcnamara/research-complexity/blob/31128e46ec3f94f2ce94834dee1a6314ac43be96/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/loss.md#the-threshold-and-unrestricted-separation) separately to every guard, in one fixed order of the edges,
```math
P_J(z)_i=z_i\land\left(J(z)\lor\left[\sum_{k\lt i}z_k\ge d\right]\right).
```
For the selected guard, $u=x$ and $v$ is $y$ with its first $d$ present edges erased. Thus $`|v|=|u|`$. Constant replies suffice for the cover, so all earlier histories agree. The prefix thresholds use $O(Nd)$ gates once by the binary counting recurrence. Each guard and its outputs cost $O(n+N)$ gates. Total price is $O(Nd+nK(N+n))$ with one charge per physical gate, unrestricted depth and free wires, constants and fan-out.

On input $z$ the proposed weight is $`|z|`$ if the guard holds, and $`\max(0,|z|-d)`$ otherwise. Positivity makes the difference of these weights the number of lost edges. A deletion changes the guard only if the removed edge is its sole present edge. All other losses are at most one. Even that exceptional loss is at most $`\min(g,|z|)`$. Consequently the mean is at most two on **every** nonempty input and the stronger moment bounds above hold on the two orbits. This argument also supplies the upper bound on any two such incomparable-by-containment families with this weight gap and maximum upper degree two.

## Checks and limits

[Exceptional.lean](Exceptional.lean) checks the unique exceptional deletion from the weight rule, the cap and the union count on one lower graph. The three declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`. Run from the repository root with the pinned sibling build.
```sh
export LEAN_PATH="$(python3 -c 'from pathlib import Path; print(":".join(str(p.resolve()) for p in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if p.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/Exceptional.lean
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/exceptional.py
```
[The finite check](exceptional.py) uses all two-digit selectors in binary vertex names on five vertices in place of the probabilistic family. It checks 1,730 missing-edge requirements and 23,205 ordered pairs. On seven abstract positions it checks 401,408 single deletions with 32,585 losses above one. It also checks the marked-set count for 31,941 parameter and cycle-edge choices. The general graph, averaging, asymptotic and cost arguments are by hand.

The lower argument reuses GLOBAL and CHECK on one fixed broken edge. The upper argument uses their parent’s erasure rule with many elementary OR guards in place of a separator for both orbits. The estimates comparing maxima and averages and the one-exception cover are proposed here. Independent review and priority are open. The residual logarithmic factor in site count has no bearing on the negation budget.
