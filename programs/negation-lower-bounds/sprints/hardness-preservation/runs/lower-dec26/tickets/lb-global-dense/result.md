# Superlinear edge growth survives arbitrary dense promises

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** Under the pinned matching lower bound, correctness on any fixed positive fraction of each balanced Hall class still forces $`\omega(h)`$ edge growth between one yes orbit and one no orbit. This rules out linear growth even when the two subsets and the whole map are designed together. The proof needs no directed gap hypothesis on the conditional laws.

## Statement and model

Put $`r=2h-1`$. Let $P$ be any subset of the full plants (boards consisting of one $h$-by-$h$ all-one rectangle) and $Q$ any subset of the full negatives (complements of permutation matrices) on the $r$-square. Each has density at least $`\alpha`$ in its own uniform law. Write $`\mu_+,\mu_-`$ for the two **full** laws.

On the native side take HALF-CLIQUE on $v$ vertices with $`N=\binom v2`$ edge bits and threshold $`\lceil v/2\rceil`$. Fix one yes orbit of $Y$ edges and one no orbit of $Z$ edges under vertex permutations. A single map $F$ from the board to the $N$ edges satisfies the following requirements.

* For each plant in $P$ its image contains a member of the yes orbit.
* For each negative in $Q$ its image is contained in a member of the no orbit.

Representatives may depend arbitrarily on the input. No correctness is required elsewhere. Count $S$ binary AND and OR gates in **one** nonuniform circuit for all the edges, with free inputs, constants, wires and fan-out. Allow arbitrary depth, sharing and redesign for every size and every pair.

Take the complete-board matching exponent $`\gamma`$ and use [the full-law estimate (3)](score.md#premise-and-common-price) at $h$ and at both smaller core sizes. Put $`\eta=\gamma/1000`$, $`\theta=(\log_2 h)^{-1/24}`$ and $`L=\lceil\log_2(1/\theta)\rceil`$. At any of these parameters $`l`$, (3) says that a positive test of price at most $`2^{\eta l}`$ has either full plant acceptance or full negative rejection at most $`(\log_2 l)^{-1/24}`$. For sufficiently large $h$ the claim is

```math
S+N+1\le 2^{\eta h/32},\qquad \theta^{1/8}\le\alpha\le1
\quad\Longrightarrow\quad
Z-Y=\Omega\!\left(\frac{\alpha^3 h}{L\sqrt{\theta}}\right).
\qquad (10)
```

This is superlinear even at the lower endpoint for $`\alpha`$. For fixed $`\alpha\gt0`$ it gives $`\Omega_\alpha(h(\log_2 h)^{1/48}/\log_2\log_2 h)`$, in particular $`\Omega_\alpha(h(\log_2 h)^{1/64})`$. The smaller allowed exponential price compared with [the full promise (20)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/result.md) leaves room for counting weighted sums on smaller boards. It still covers every fixed polynomial degree when the constant in $`h=\lceil C\log_2 N\rceil`$ is chosen afterwards.

## Why conditioning the old estimates can fail

Take all plants containing one specified cell and all negatives. The positive density is $`(h/r)^2\gt1/4`$. The wire at that cell has conditional plant acceptance one and negative rejection $`1/r`$. Thus the smaller of those probabilities is $`1/r`$ while one minus the larger is zero. This contradicts any direct conditional version of [the full-law tail estimate (11)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/tails.md) with exponentially small error. Its directed drop is $`1/r`$, larger than any prescribed $`N^{-c}`$ for fixed $`c\gt0`$ at logarithmic $h$. This wire alone fails to separate the two promises.

The replacement is to control **typical sets of coordinates** by one positive threshold at a time. [The joint sampling argument (1)–(2)](mix.md) lets a core test see one visit to a large event and two visits to an arbitrary partner subset. On each coordinate the two partner visits are charged only when both are in that subset and both have the scored value. [The weighted bound (5)–(9)](score.md#a-common-estimate-for-the-two-directions) turns this into a bound on the number of patterns. The next step chooses the partner subsets so that their two charges together cost at most a constant times the edge gain.

## Use both medians before discarding inputs

For every promised positive image $x$ and negative image $y$,

```math
|x|\ge Y,\qquad |y|\le Z,\qquad x\nsubseteq y.
\qquad (11)
```

These follow from the containments and monotonicity of HC. The only target properties needed for (10) are the three in (11), which also hold for any increasing target with the corresponding containments.

By (3) partition the coordinates once. Put in $I$ all coordinates that are one with probability at most $`\theta`$ on full plants. The remaining set $J$ consists of coordinates that are zero with probability at most $`\theta`$ on full negatives. Write $`j=|J|`$. For any word $z$ let $p(z)$ count ones in $I$ and $q(z)$ count zeros in $J$. Thus $`|z|=j+p(z)-q(z)`$. When applied to a board, $p,q$ count bits of its image.

Choose a median $a$ of $p$ on $P$ and a median $b$ of $q$ on $Q$, with both weak halves of each median having at least half of that promise's mass. Take

```math
P_0=P\cap\{p\le a\},\qquad Q_0=Q\cap\{q\le b\}.
```

Their full densities are at least $`\alpha/2`$. Use **unnormalized** first moments on these subsets,

```math
\begin{aligned}
U&=\mathbb E_{\mu_-}[{\bf1}_{Q_0}p]\le Z-j+b,\\[0pt]
V&=\mathbb E_{\mu_+}[{\bf1}_{P_0}q]\le j-Y+a.
\end{aligned}\qquad (12)
```

On $Q_0$ we have $`p\le Z-j+q`$ and on $P_0$ we have $`q\le j-Y+p`$. Both caps in (12) are nonnegative since both sets are nonempty. Each full mass is at most one.

Apply [the score estimate (6)](score.md) to ones in $I$ with partner subset $Q_0$, then to zeros in $J$ with partner subset $P_0$. The sums of the partner frequencies (5) are exactly $U$ and $V$. Use a common $`\lambda=K\alpha^{-3}L\sqrt{\theta}=o(1)`$.

* Keep the plants in $P$ with score at most $`\lambda U`$, obtaining $`P_*`$. This loses at most $`\alpha/4`$ in full mass. The upper half $`P\cap\{p\ge a\}`$ has mass at least $`\alpha/2`$, so some member remains. Since each weight is at least one, $`a\le\lambda U`$.
* Keep the negatives in $Q$ with score at most $`\lambda V`$, obtaining $`Q_*`$. The same upper-half intersection gives $`b\le\lambda V`$.

The partner subsets in (12) stay fixed throughout. Adding (12) therefore gives

```math
(1-\lambda)(U+V)\le Z-Y. \qquad (13)
```

This removes the shared baseline $j$ without requiring a bound on any discarded image. Let $`M_+`$ count distinct one-sets in $I$ on $`P_*`$ and $`M_-`$ count distinct zero-sets in $J$ on $`Q_*`$. By [the product expansion (9)](score.md#pattern-count), (13) and eventually $`\lambda\le1/2`$,

```math
\log_2(M_+M_-)\le2\lambda(U+V)+o(1)\le4\lambda(Z-Y)+o(1).
\qquad (14)
```

## The two pattern counts must have a large product

In fact $`\log_2(M_+M_-)\gt\eta h/2`$ eventually. Use [the positive table (4)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/patterns.md#a-two-sided-table) restricted to the retained words. For each positive pattern $D$ in $I$ form a term requiring all its bits. For every retained negative image containing $D$, also require a one in its zero-set in $J$, using one OR clause per distinct such zero-set. Take the OR over positive patterns. Use the usual constants for empty clauses or conjunctions.

A retained positive passes its own term. Each negative contributing a clause already contains all the positive ones in $I$, so (11) forces a positive one in its zero-set in $J$. A retained negative fails every term, either on a required bit of $D$ or on its own clause. The tables are hardwired. No input membership test is used.

If the claimed lower bound on the product failed, the composed positive test would cost at most

```math
S+4(N+1)M_+M_-\le 2^{\eta h}
```

by the price assumption in (10), with $F$ evaluated once. Yet the plant acceptance and negative rejection under the **full** laws are each at least $`3\alpha/4\gt\theta`$ eventually, contradicting (3). It is immaterial how the separator behaves on all other inputs. In particular the sum of the two certified success densities may be much less than one. Combining this lower bound with (14) proves (10).

## Hardness at the requested native price

First fix polynomial bounds for the joint price $S$, native positive test price $s$ and inverse requested margin $`1/\delta`$, with $`0\lt\delta\lt1`$. Put

```math
R=\left\lceil8(2N+1)/\delta^2\right\rceil,\qquad
S+Rs+2R^2+N+1\le N^d,\qquad
C\gt32d/\eta,\qquad h=\lceil C\log_2 N\rceil .
\qquad (15)
```

Choose fixed $d$ large enough for the displayed eventual inequality before choosing $C$. Larger $h$ works too.

Every positive test of price at most $s$ has acceptance on the uniform native yes orbit minus acceptance on the uniform native no orbit **strictly below** $`\delta`$. To see this, [amplify on native vertices](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/support.md#from-one-bad-pair-to-a-cut-of-the-relation) **before** composing. A test with drop at least $`\delta`$ would give, for every fixed pair of representatives, expected test difference at least $`\delta`$ under a common uniform relabelling. On $R$ independent relabellings, the probability of a nonpositive sum is at most $`\exp(-R\delta^2/2)`$ by Hoeffding. Union bound over at most $`2^{2N}`$ pairs. Fix successful relabellings and threshold the count of accepts above its maximum on no representatives. This uses at most $`Rs+2R^2`$ positive gates by unary prefix counting. It works on **every** representative even for a test with no symmetry.

By the two containments, composing this exact separator with $F$ accepts all of $P$ and rejects all of $Q$. At joint cost $`S+Rs+2R^2`$ this contradicts (3), since both densities are at least $`\alpha\gt\theta`$. This proves native hardness even in the presence of conditional source biases like the one-cell example.

For comparison, [the two-shore construction](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#a-balanced-pair-of-orbits-from-matching) with one changing board, joined fillers and isolates works at (15) and costs $`Z-Y=r^2-r-h^2`$ edges. If the degree may instead depend on $C$, one can test every $h$-set of rows for at least $h$ complete columns at total price $`O(h^2\binom rh)`$. This separates the entire source because the missing permutation leaves at most $`r-h=h-1`$ complete columns on those rows. Wire that bit onto a fixed threshold-size clique and use zeros elsewhere. This gives a yes clique versus an empty graph, separated by an OR tree of $N-1$ gates over all edges. It is an easy pair and falls outside (15).

## Consequence for alternating lists

Consider an alternating list of single orbits with directed drop below one on every link at price $`s\ge2N^2`$. Every link has nondecreasing edge count. Otherwise an edge threshold separates them. This applies also to intervening no-to-yes links, using the same orbit at a position for both adjacent comparisons. Total increase is at most $N$. By (10) and (15) the number of qualifying forward links with a common fixed lower density bound $`\alpha\gt0`$ is therefore at most

```math
O_\alpha\!\left(\frac{N}{\log_2 N\,(\log_2\log_2 N)^{1/64}}\right)
=o(N/\log N).
\qquad (16)
```

Each link may use its own map, placements and subsets with the stated common price bounds. The little-oh conclusion still holds throughout the shrinking density range by (10). This excludes using these partial transfers throughout a list at the [fixed-price mixed construction scale](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#mixed-lists-at-the-edge-count-scale). It does not settle whether hard pure lists of that length exist. No reduction of arbitrary hard pairs to this shared map is known here. A forward comparison alone supplies no reverse link. The [K3 and native HC negation budgets](../../../../../../../negation-bounds.md) are unchanged.

## Dependencies, priority and verification

This is a hand proof pending independent review. The [external Cslib Frontier input](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81) is used only in its complete-board form. See [the size conversion and Hall padding](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/patterns.md#price-and-hardness-throughout-this-ticket). I did not rebuild that library. [The quantitative full-law comparison](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/channels.md) is a prior candidate under that input. The permutation estimate uses [Larsen–Shalev, Theorem 1.1(a)](https://doi.org/10.1007/s00222-008-0145-7) as [specialized at (13)](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/tails.md#character-estimate-for-13). The slice computations use [the explicit overlap identities](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/slices.md). The new steps concern the three simultaneous visits, scoring intersections inside arbitrary partner subsets, and combining two medians.

On December 26, 2026 I checked the shared program and historical indexes, including a semantic search with incomplete coverage, and the [local academic index](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) for related slice, permutation and Hall comparisons. I checked citation records for [multi-slice invariance](https://arxiv.org/abs/2110.10725), the character bound and its [later restatement](https://arxiv.org/pdf/2411.04347v4#page=5). The CS snapshot is dated November 10 with July Crossref links and arXiv metadata through December 25. Neither character reference resolved to a CS citation record. See also [the full-promise literature comparison](https://github.com/amcnamara/research-complexity/blob/a075c507bbb04c33ac311aee4ecfab34b13e9121/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-rectangles/result.md#evidence-external-inputs-and-priority). Priority remains open.

Run the following in this directory with the pinned sibling mathlib checkout.

```sh
set -e
for file in mix.py score.py median.py
do
    python3 -B "$file"
done
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
cd "$root/../math"
for file in Score.lean Median.lean
do
    ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$file"
done
```

See the [sampling checks](mix.md#checks) and [score checks](score.md#checks). [The median replay](median.py) covers 22,544 small family and split cases, including repeated words, a separate equality example with two positive medians, and the conditioning control through $`h=5`$. [Median.lean](Median.lean) checks the upper-half intersection, the low-half cap and the final scalar combination. Together with [Score.lean](Score.lean) five public declarations passed Lean 4.19.0 with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. These checks leave the probability laws, estimates, circuit costs, counting and asymptotics to the written arguments.
