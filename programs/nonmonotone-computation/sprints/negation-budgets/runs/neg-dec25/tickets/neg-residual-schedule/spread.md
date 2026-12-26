# Many rejected rectangles force a small conditional zero

This strengthens [the one-sided AND argument](covers.md) for use inside a paid positive decoder. Keep [the panel parameters](panels.md), including $`\gamma=10^{-5}`$. We use **only** the original [spread lemma](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#uniform-permutation-estimate) at its reviewed parameters. The new question is whether one can arrange an input law to which it applies after restricting to a panel.

Let $f$ be a total increasing bit on the board computed **exactly** with $`n^{\gamma k}`$ gates or fewer and $`2^q-1\le T/4`$ for $q$ NOTs. Fix a partial permutation $P$ of at most $`k/100`$ pairs. Condition the uniform negative $`H(U,V)`$ of shape $`k,k-1`$ on $P$ having its rows in $U$ and its columns in $V$. Suppose a family of these negatives of conditional density at least $`n^{-\gamma k}`$ is rejected by $f$.

**Claim.** There is a partial permutation $J$ extending $P$, of size at most $`k/8`$, contained in $`U\times V`$ for at least one member of that family, such that

```math
\Pr[f(\pi)=1\mid J\subseteq\pi]\le n^{-2k}.                         \qquad (8)
```

Here $`\pi`$ is a uniform full permutation. The very small right side will allow many records in one zero label. Existence of a single failing positive completion would not suffice.

## Balance the anchors

Put $`\eta=1/512`$. Start with $P$ as anchors. At each step consider the density relative to uniform completions containing the anchors on their respective shores. The residual sets have sizes $`h,h-1`$ in shores of size $`m_0=n-k+h`$. If prescribing any $a$ additional rows and $a$ additional columns to belong to those sets increases the density by a factor greater than $`n^{\eta a}`$, add them with an arbitrary bijection, for $`1\le a\le h-1`$. As in [the single-pair case](covers.md#choosing-the-anchors) at most $`\gamma k/\eta`$ extra pairs can be added in total. Thus the final record $J$ has size at most $`k/8`$, retains positive density, and $`7k/8\le h\le k`$.

For the uniform law on the retained family, the probability of containing specified sets of $a$ rows and $b$ columns among the free vertices is at most

```math
n^{\eta\max(a,b)}
\frac{(h)_a(h-1)_b}{(m_0)_a(m_0)_b}
\quad\text{if }\max(a,b)\le h-1.                                 \qquad (9)
```

For equal sizes this is the stopping condition. Otherwise enlarge the smaller prescription to the larger cardinality by averaging over added vertices. Every qualifying pair of shores contains the same number of such enlargements, so the ratio to uniform cannot exceed the maximum ratio for a balanced enlargement. The remaining case $`a=h`$ follows for a looser estimate by dropping one row and paying a factor at most $n$ to restore its uniform price. Since $`\eta h\ge1`$ eventually, in every case the probability is at most $`(2k n^{2\eta}/n)^{a+b}`$, with impossible prescriptions having probability zero.

Fix any history of at most $T$ further panel assignments, all outside the anchors. Remove from the family sets meeting those at most $sT$ additional rows or columns on either side. The relative loss is at most

```math
4sT k n^{2\eta}/n=O(n^{-3/640})=o(1).
```

In fact $`4/5+33/256+1/16+2/512-1=-3/640`$. On the remaining two shores of size $`m\ge n/2`$ the surviving family has density at least $`n^{-\gamma k}/2`$ under uniform choices of sizes $`h,h-1`$. Its uniform law $`\mu`$ satisfies

```math
\mu[A\subseteq U,\ B\subseteq V]\le \tau^{|A|+|B|},
\qquad \tau=4k n^{2\eta}/n .                                      \qquad (10)
```

Here $U,V$ henceforth denote the residual sets without the anchors. These assertions hold for every fixed history. The new family needs no consistency with earlier random choices except avoidance of assigned vertices.

## A panel retaining joint spread

Write $`p_0=s/m`$ and choose a uniform $s$-set $S$ of free rows. For any prescribed $a$ rows $A$ and $a$ columns $B$ define

```math
Z_{A,B}(S)=\mu[A\subseteq U,\ B\subseteq V,\ U\subseteq S],
\qquad Z=Z_{\varnothing,\varnothing}.
```

We claim that a panel exists satisfying

```math
Z\ge p_0^h/2,\qquad
Z_{A,B}\le p_0^h n^{-8a/5}\quad(1\le a\le h-1)
                                                                         \qquad (11)
```

for all such prescriptions at once. For each fixed positive integer $r$, expanding the $r$th moment by $r$ independent draws from $`\mu`$ gives

```math
\mathbb E_S Z_{A,B}^r
\le \left(
 p_0^{h-a}\tau^{2a}\exp(rh\tau/p_0)
\right)^r .                                                        \qquad (12)
```

Indeed the probability that the uniform panel contains the union of the drawn row sets is at most $`p_0`$ to the size of the union. Given any previous union, remove $A$ from it to get a set $D$ of size at most $`rh`$. Charge the new draw a factor at most $`p_0^{h-a}p_0^{-|U\cap D|}`$ on the prescribed event. This is an upper bound even for the first draw. By expanding a product and applying (10),

```math
\mathbb E_\mu\left[{\bf1}_{A\subseteq U,B\subseteq V}p_0^{-|U\cap D|}\right]
\le \sum_{C\subseteq D}(p_0^{-1}-1)^{|C|}\tau^{2a+|C|}
\le \tau^{2a}\exp(rh\tau/p_0).
```

Iterating gives (12). Here $`h\tau/p_0=o(1)`$ and $`\tau^2/p_0\le n^{-33/20}`$ eventually, since its exponent is at most $`-2+1/8+4/512+1/5\lt-33/20`$ apart from a constant factor.

For empty prescriptions $`\mathbb E Z=(s)_h/(m)_h=(1-o(1))p_0^h`$ by $`h^2=o(s)`$. The second moment in (12) is at most $`(1+o(1))p_0^{2h}`$. Hence the first inequality of (11) holds with probability tending to one. For $a$ positive use $`r=100`$. The chance of violating the second inequality at a fixed prescription is at most $`(1+o(1))n^{-5a}`$. Even summing over at most $`n^{2a}`$ prescriptions per $a$ costs $`o(1)`$. This proves (11).

## The odd cut almost always fails on injections

For the current history choose one such $S$ and form the positive odd comparison of [the panel argument](panels.md#successive-assignments) at the current rank. Its input is just the incidence on $S$ into all $m$ remaining columns. On every surviving negative with $`U\subseteq S`$ the comparison vanishes. In fact the test board, with the already assigned pairs and the other free rows full on free columns, is contained in the corresponding original negative. The relevant deficient rows are exactly the anchors and $U$.

Use closed labels on full permutations of side $m$ with width $`w=\lfloor k/2\rfloor`$. This lies within the reviewed range even though the **negative** size $h$ can exceed $w$. In the tree construction take $`l=\lceil w/32\rceil`$ and $`D=2(l-1)`$. The proposal count uses the width $w$ in the bound on minimal extensions. The path sum uses only $`h\le k`$ for the number of replies and the probability of containing specified vertices. Thus the multiplier after counting compositions is still at most $`18k^4\sqrt m/s\le n^{-1/25}`$. We have $`3D\le w`$ and $`3D\lt h-1`$, enough for steering. With at most $`G\le n^{2\gamma k}`$ nodes this gives failure at most $`n^{-k/5000}`$ under the uniform panel negative law, exactly as in [the restricted path count](panels.md#drawing-deficient-rows-from-a-smaller-set).

Conditional on $`U\subseteq S`$, the law $`\mu`$ has density relative to the uniform panel law at most

```math
2n^{\gamma k}\frac{(s)_h/(m)_h}{Z}\le4n^{\gamma k}.
```

Thus at least half its mass has all trees successful. On each successful negative pick one output membership leaf, a partial matching inside $`U\times V`$ of size at most $D$. Such a leaf exists by steering at a zero. Fix a common size $t$ by retaining at least $`1/(2(D+1))`$ of the conditional mass. If $`t=0`$ the output label already contains the empty record. Otherwise under the retained law, the probability that the chosen record contains any given $a$-matching is at most

```math
2(D+1)\frac{Z_{A,B}}{Z}
\le 4(D+1)n^{-8a/5}\le m^{-3a/2}\qquad(1\le a\le t),
```

where $A,B$ are its two endpoint sets. We used $`D=O(k)=O(n^{1/16})`$. This is a spread law on **members of one output label**, despite the choices of leaves. Apply the reviewed [permutation hit lemma](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md#1-a-random-permutation-hits-a-spread-family) with side $m$, width $w$, no preassigned pairs and $`1\le t\le w`$. A uniform permutation contains a member with probability above $`1-m^{-10w}`$. Closure inserts the empty record.

Consequently the odd cut passes a uniform panel injection with probability at most $`Gm^{-7w}`$ by (4) of [the panel argument](panels.md#keeping-the-full-size-for-closure). In particular this probability is at most $`n^{-3k}`$ for large $n$. No summation over all possible panels is used.

## Finish the conditioning argument

Complete $J$ by a uniform permutation. At each stage choose $S$ from (11) by a fixed rule using only the revealed history, then expose the permutation there. The unseen bijection is uniform. The earlier estimates apply at each history and at all $T$ stages. If the final permutation is accepted, all intermediate boards are accepted by monotonicity. Fewer than $T$ strict rank decreases are possible, so at least one comparison must pass. The union bound gives probability at most $`T n^{-3k}\le n^{-2k}`$, proving (8).
