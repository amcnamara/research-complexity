# Which deletions can change a graph test?

These are the estimates used in the [review of the common pair](review.md). They check [density (1)–(9)](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/density.md) and [peeling (10)–(17)](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/peeling.md) for that purpose only.

Take one original image $Y$ independent of the product background $R$ of fixed density $u$. The witness $W$ may depend on both, with $`|W|,|Y|\le k`$. Write primes for images under the same fresh uniform invertible affine map and set $`E=W'`$. Fix all simple graphs and tie orders in advance. Use the scales

```math
C=32/u^2,\qquad \eta=u/(64C),\qquad D=\lceil128u^{-4}\ln m\rceil,
\qquad L_0=D^{24},\qquad \theta_0=u/(8D).
```

## From edges to a large intersection

Here is a separate derivation of (2) using both directions of every edge. Let $M$ count edges of $G$ and $`B=\lceil\sqrt{2M}\rceil`$. For any set $S$, put $`H=\{v\in S:\deg(v)\gt B\}`$. The degree sum gives $`|H|\le B`$. Each vertex in $H$ can pay for its incident edges inside $H$ with a budget of $B$. Charge every remaining induced edge to an endpoint of degree at most $B$. Hence with $`A_i=\{v:\deg(v)\gt i\}`$,

```math
e_G(S)\le\sum_{v\in S}\min(B,\deg(v))
=\sum_{i=0}^{B-1}|S\cap A_i|,\qquad \sum_{i=0}^{B-1}|A_i|\le 2M.
```

[Volume.lean](Volume.lean) proves this using the symmetry of directed incidence counts. Suppose $`\theta_0\le\theta\le1`$ and $`\theta^2\sqrt M`$ exceeds a sufficiently large absolute constant. Set $`s_0=\lfloor\theta M/(4B)\rfloor`$. If every level of size at least $`s_0`$ has hit fraction at most $`\theta/4`$, then the sum for $E$ is at most $`Bs_0+\theta M/2\lt\theta M`$. This gives `GraphReview.rich`. The parent's orientation also works. A tail of degree $d$ has outdegree bounded by $`\min(d,2M/d)\le\sqrt{2M}`$, and its outdegree prefix estimate spends at most $`(\sqrt2/4+1/2)\theta M`$ under its sparse prefix assumption. Neither calculation requires that prefix dominance preserve an edge quota.

Order by decreasing degree for the level argument. If $`e_G(E)\ge\theta M`$, round the size of the rich level up to the next dyadic size $r$, allowing equality. The corresponding prefix has more than $`\theta r/8`$ hits and $`s_0\le r\lt8k/\theta\lt m`$ eventually. Conditional on the original sets, let $N$ count the inverse affine lines with this many hits on the grid of that prefix times $W$. Each has $`\Omega((\theta r)^2)`$ ordered pairs of distinct hits, each pair determining at most one line. Thus $`N=O(k^2/\theta^2)`$.

Sort the side lengths as $`a\le b`$. Then $`aN=O(k^3/\theta^2)=o(m^2)`$ uniformly because $`1/\theta=O_u(\ln m)`$. For $`ab^2\le N^3`$, apply [Stevens and de Zeeuw, v4, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3) in characteristic $m$, swapping axes as needed. The incidence bound gives

```math
(\theta r/8)N\ll a^{3/4}b^{1/2}N^{3/4}+N
\ll r^{3/4}(k/\theta)^{1/2}N^{3/4}+N .
```

The lower bound on $`\theta s_0`$ absorbs the linear term. Fourth powers give $`N\ll\theta^{-6}k^2/r`$. In the complementary range $`N\ll(rk^2/\theta^2)^{1/3}\ll\theta^{-2}k^2/r`$ since $`r\lt8k/\theta`$. The sum of reciprocals of these dyadic sizes is at most $`2/s_0`$. Dividing by $`m(m-1)`$ and using $`s_0=\Theta(\theta\sqrt M)`$ gives

```math
\Pr[e_G(E)\ge\theta M]\ll\frac{\theta^{-7}}{m\sqrt M}.
```

For $`O(mD^2)`$ specified graphs with $`M\gt L_0`$, use $`\theta_0`$. The required scale is at least a constant times $`D^{10}`$ and the total error is $`O_u(D^{-3})`$.

## Background and protected centers

Marginally $`R'`$ has the original product law. If $`\Delta\le2M/D`$, changing each bit costs at most its degree, with sum of squared costs at most $`2M\Delta\le4M^2/D`$. For $`M\gt0`$, bounded differences at half the mean $`u^2M`$ gives failure probability at most $`\exp(-u^4D/8)`$. For each degree $`d\ge D`$ the probability of fewer than $`ud/2`$ background neighbors is at most $`\exp(-ud/8)`$ by the binomial lower tail. Both estimates survive the union over the graphs above and all their vertices. We use these events before imposing any test outcomes.

For a quota $`1\le b\le M`$ let $p$ be a fixed maximum-degree vertex and $`q=M-\deg(p)`$. Protect $p$ when $`M\ge T`$ and either $`q\lt b`$ or both $`b\gt T`$ and $`q\le Cb`$. In $`Q=O(m)`$ such slots discard $`e_G(E)\ge\eta M`$ and, when $`q\ge b`$, discard $`e_{G-p}(E)\ge q/C`$. The second case has $`q\gt T`$. For sufficiently large fixed $T$, the estimate just proved applies to both fixed fractions at total cost $`O_u(Q/(m\sqrt T))`$.

Outside these exceptions a pass requires $`p\in E`$, $`b\lt\eta M`$ and $`q\le Cb\lt uM/64`$. The active set $V$ of nonisolates has size $`d\ge M-q\ge M/2`$. Suppose deleting $`x\in(Y'\cap E)\setminus\{p\}`$ causes a fall even after adding $`R'`$. Then $`x\in V`$. The new word keeps $p$, so fewer than $b$ of its neighbors can belong to the background. Apart from $p$, active nonneighbors occur among endpoints of the $q$ remaining edges. Therefore

```math
z=|R'\cap V|\lt b+1+2q\lt ud/2
```

for large $T$. [Guard.lean](Guard.lean) proves the count bound and supplies the pinned `reservedOK` condition when this deficit is absent. Indeed $`4z\ge uM\gt64Cb`$ then permits the integer cap $`\max(b,q)`$.

For $`d\ge D`$ use the product tail directly. For smaller $d$, take the [two-hit bound (3)–(7)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/prefixes.md) with $p$ first, then the other active points, then isolates. Its cutoff is $`\lfloor T/2\rfloor`$ and $`128u^{-4}\gt32/u`$. The two hits use $`p\in W'`$ and a distinct $`x\in Y'`$. The latter comes from an image independent of the original background. The bound controls every possible preimage of $p$ before restricting to those in the adaptive $W$. This is the reason a product estimate on the deficit alone would be insufficient here. Adding the exceptions gives (7) with error

```math
O_u\left(\frac Qm\left(T^{-1/2}+
\sum_{d\ge\lfloor T/2\rfloor} d e^{-ud/32}\right)\right)+o(1).
```

## Local deletion and shared neighbors

For each local slot remove the edges of a maximum-degree vertex while the current number $`M_r`$ exceeds $`L_0`$ and its degree $`d_r`$ exceeds $`M_r/D`$. Use the same ties as for protection. Each step shrinks the count by a factor at most $`1-1/D`$ from below $`m^2`$, giving $`O(D^2)`$ distinct listed vertices. All graphs in the procedure are fixed in advance. At each step $`d_r\gt D`$, so the number of remaining witness edges is less than $`\theta_0M_r\lt ud_r/2`$, covered by that vertex's background neighbors when the vertex is kept. A terminal graph above $`L_0`$ has maximum degree at most $`M_*/D`$ for its edge count $`M_*`$. Here $`\theta_0\le u^2/2`$ eventually, so the background alone covers the witness count.

The difficult deletion is the first listed vertex $p$. It is an allowed choice only if unprotected at the observer's fixed $T$. Eventually $`M\gt L_0\gt T`$, so $`F=G-p`$ has $`q\ge b`$ edges, with $`b\le T`$ or $`q\gt Cb`$. Each of the following tests is increasing, avoids $p$, and suffices for $`e_F(R')\ge b`$ on the global good event.

* For $`b\le T`$ require all endpoints of $b$ fixed edges in $F$. This costs at most $`2T`$ bits and succeeds with probability at least $`u^{2T}`$.
* Otherwise if $`q\le L_0`$, test the quota in $F$ directly on at most $`2L_0`$ bits. The count lies in $`[0,q]`$ with mean $`u^2 q`$, so reaching half its mean has probability at least $`u^2/2`$ and suffices.
* In the remaining case let $`A=\{v:\deg_F(v)\gt q/D\}`$, of size at most $`2D`$. If $`F-A`$ keeps at least $`q/2`$ edges, its maximum degree is at most twice its edge count divided by $D$. The background supplies at least $`u^2q/4\gt b`$ edges there, so the local test is constant true.
* Otherwise $A$ carries at least $`q/2`$ total degree in $F$. Require that the vertices of $`A\cap R'`$ carry at least a fraction $`u/2`$ of this degree. The mean gives probability at least $`u/2`$. Their degrees exceed $D$, hence at least a fraction $`u/2`$ of each neighborhood is present. Dividing the resulting incidence count by two gives $`e_F(R')\ge u^2q/16\gt b`$ even when the selected vertices share edges. `GraphReview.heavy` and `GraphReview.residual` prove the two deterministic bounds.

For a later listed deletion require an earlier listed background hit. No test is needed outside the list. Except for the first deletion handled above, the first listed vertex in $`E\cup R'`$, if any, must survive in every word containing $`R'\cup(E\setminus\{x\})`$. All edges removed before it contribute zero on $E$, so its background neighbors suffice. If no listed vertex occurs, use the terminal graph, including for an empty list. For a small terminal graph the only possible problem needs both an induced witness edge and an active deleted point. The independent sampling estimate in the [review](review.md) rules out this joint event for all allowed lists in the chosen outcome.
