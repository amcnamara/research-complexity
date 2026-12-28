# Reducing few true witnesses to one

How far can one reuse a hypothetical decision on the single-pair promise? This calculation concerns **actual** odd pairs. It is separate from the [ambiguity-bit example](switches.md), which already has a unique pair. Use the [same labelled four-regular family, charge and physical model](price.md). The following argument only needs connectivity and the degree. No rank hardness or lifting premise enters it.

## First separate the closures

On a word in $V$ with no empty star, take any witness and choose one odd component of its nonzero slopes. Zero out all other components, including their right sides. Every enabled tuple still satisfies its equation. Enlarge every list to the full equality set for this restricted pair. Off the component the lists are full. On it they are affine of size eight. Local slope and right-side choices there are exactly zero and the indicated equation, by the annihilator of a hyperplane. Adjacent sites on the component must choose together, so there is a **unique** odd pair. When a star is empty use just that one empty star with all others full. Once again there is a unique odd pair, by the zero slopes at all its neighbors.

Thus closing the unique-pair promise downward would already give all of $V$ if empty stars are allowed. Even closing the unique affine promise with minimum size eight gives every nonempty-star negative. A separator on the original promise need not give a forced answer on all those smaller words. The counting restriction in this ticket applies to the input itself.

## What a list of local restrictions can do

Take integers $`1\le d\le\lfloor\ell\rfloor`$, $`0\le h\lt d`$, with $`\ell=\log_2 P`$. Here $d$ is the base-two logarithm of the true witness count on the hard examples. A test retains some of the true witnesses, by forbidding any collection of patterns as follows.

* Each forbidden pattern specifies a predicate on the labels of at most $`b\ge1`$ vertices, meaning incident slopes and right sides. It fires if that predicate holds **and** a specified set of ports at at most $a$ vertices are all enabled, where $`a\ge0`$. These two sets of sites may overlap. All patterns are fixed before the input. There is no bound on how many a test uses or on their overlap.
* A test succeeds when between one and $`2^h`$ true pairs survive, inclusive. A list succeeds if any test succeeds. Selection among tests may use the whole input.

In particular take extensive increasing maps on words and ask for one image with between one and $`2^h`$ witnesses. If each added port has a positive certificate on at most $a$ input stars, use $b=1$ by testing violation at that port. Existing ports are already accounted for by the original witness requirement. Every map preserves all positives by inclusion. For $h=0$, one could AND the results of a separator on genuine one-pair negatives over all the images. One successful image suffices for rejection. No answer is required of the other copies on gap inputs.

There are words with affine lists of size at least four, **exactly** $`2^d`$ odd pairs and a single common connected spanning support inside all those pairs, on which covering the family this way needs a list of length at least

```math
 4^{-d}\left(\frac{n\ln 2}{8(a+1)b d}\right)^{d-h},
 \qquad n=\Theta(P),\qquad 8(a+1)d\le n . \qquad (1)
```

For fixed polylogarithmic $a+1,b$ this is superpolynomial when $`d=\lfloor\ell\rfloor`$ and $`h\le (1-\epsilon)d`$ for a fixed $`\epsilon\gt0`$. Even at $d=9,h=0$ it exceeds $`P^8+P+2`$ eventually. For $d=1,h=0$ and constant $a,b$ it already requires linearly many tests.

There is a **physical** consequence under a precise additional output requirement. Suppose a circuit exposes one flag per test, sound for success whenever asserted on this family, with some flag asserted on every family member. The proof bounds the mass of each success set by the reciprocal of (1). Each distinct flag wire therefore covers at most that much mass, even with repeated uses. An ordinary size $s$ circuit has at most $s+P+2$ such wires, including every input and both constants. Thus this reporting method fails the literal cap even at $d=9$. For a joint network of $m$ ranks, the same reasoning allows $m(s+P+2)$ by pairing the wire with its reached rank. Each listed flag at each rank has a fixed wire there. Either polarity costs at most another factor two in this counting argument. For growing $d$ as above even polynomially many ranks do not suffice. Without reporting, (1) bounds the required **list length**. It assigns no price per copy of a common signal.

## Independent binary choices on a matching

Choose a spanning tree. Among the $v+1$ edges outside it, take a matching of size $`n=\Theta(P)`$ greedily. Each selection removes at most seven edges. Number the matching from one through $n$. Use slope one on every edge off this matching. Give every site its actual charge as right side. For each $`z\in\{0,1\}^n`$ take slopes $`z_i`$ on the matching and write $x(z)$ for the maximal word of that pair.

For $`M\subseteq[n]`$ take $x(M,z)$ to be the intersection of $x(w)$ over all $w$ agreeing with $z$ off $M$. A matching edge outside $M$ has a specified slope. At either end of an edge in $M$ impose both choices of equation, equivalently the common equation and zero **address** on this edge. Every list has size eight or four. The matched equation multiplier on all sites must be the same because the off-matching graph is connected. Odd total fixes it to one. The only remaining choices are the independent slope bits on $M$. This proves the exact witness assertion. Every local label of a true witness depends on at most one matching bit. Enlarging $M$ deletes ports only at the corresponding ends.

These words themselves are covered by [the component test](price.md#a-free-allowance-in-each-component), since already before pruning the sum of local excess dimensions is $`2|M|`$. They do not witness hardness of the final decision. They test the proposed reduction to true uniqueness.

## A counting estimate

For a subset $A$ of a binary cube specified by arbitrary constraints on at most $b$ coordinates apiece, let $s(u)$ count the coordinates where flipping $`u\in A`$ leaves $A$. For a uniform cube point,

```math
 \mathbb E\left[{\bf1}_A 2^{s(u)/b}\right]\le1,\qquad
 \mathbb E\left[{\bf1}_A\binom{s(u)}{j}\right]\le (b/\ln 2)^j. \qquad (2)
```

This is the counting argument of [Paturi, Pudlák and Zane, §2](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1997_focs.pdf#page=4) with prefix weights. In a uniformly random coordinate order consider the tree of prefixes of points of $A$. Give the root mass one for nonempty $A$, and divide mass equally among existing children. At $u$ each sensitive coordinate has a violated constraint for the flipped value. With probability at least $1/b$ it is last in that constraint and has only one child choice along the path. The expected number of such forced steps is at least $s(u)/b$. If there are $f$ forced steps in dimension $r$, the leaf mass is $`2^{f-r}`$. Convexity and summing the expected masses prove the first estimate. Expanding $`2^{s/b}=(1+(2^{1/b}-1))^s`$ gives the second. Values outside $A$ contribute zero throughout.

## Hiding the free positions from the test

Draw $M$ uniformly among $d$-sets and $z$ independently uniformly. Fix a test. On success, in its surviving subset of the $d$-cube there exists a [point](Cube.lean) with at most $h$ neighbors in that subset. Indeed a nonempty cube subset of minimum internal degree $j$ has at least $`2^j`$ points. For $`j\gt0`$ split on a varying coordinate and apply induction to both halves with degree at least $j-1$. Choose such a point deterministically from the surviving set. Conditional on $M$ and the outside bits, $z$ is this point with probability $`2^{-d}`$ on success.

Set $j=d-h$. For each of $j$ distinct marked bits where the chosen point fails upon flipping, fix one firing pattern on the flipped labels. Record every matching position whose endpoints supply the observed ports of these patterns. At most $aj$ positions outside $M$ are recorded. The patterns need not have disjoint observations. We next change the observed input while retaining the labels.

Choose a uniform superset $Y'$ of $M$ of size $`r=\lfloor n/(4(a+1))\rfloor`$, independently of $z$ given $M$. With probability at least $`2^{-d}`$ it avoids all the recorded outside positions. Indeed, expose exclusion of at most $ad$ particular positions successively. Each has conditional probability at most

```math
 \frac{r-d}{n-d-ad}\le\frac{1}{2(a+1)}
```

of inclusion given earlier exclusions. The probability of all exclusions is at least $`(1-1/(2(a+1)))^{ad}\ge2^{-d}`$, by grouping into $d$ groups and using the union bound within each. When $a=0$ one can instead take $r=n$ without any loss here.

Use the input $x(Y',z)$, leaving the original values of $z$ as the tested witness. It remains true because ports only disappeared, and still passes the filter since violation is increasing in the observed ports at fixed labels. The selected $j$ one-bit changes are also true witnesses on this input, and still fail by the preserved observations. In particular, those coordinates are sensitive among the $r$ now free bits.

Conversely, conditional on $Y'$ and the outside bits, the observed input is fixed, the free bits are uniform and $M$ is an independent uniform $d$-subset of $Y'$. The surviving set $A$ on those free bits has constraints of width at most $b$, since each site uses at most one such bit. If $s$ of the coordinates of an accepted point are sensitive, the probability that at least $j$ of them lie in $M$ is at most $`\binom{s}{j}\binom{d}{j}/\binom{r}{j}`$ by a union bound. Thus, using (2),

```math
 4^{-d}\Pr[\text{test succeeds}]
 \le (b/\ln 2)^j\frac{\binom{d}{j}}{\binom{r}{j}}
 \le \left(\frac{bd}{r\ln 2}\right)^j .
```

Now $`r\ge n/(8(a+1))`$. This gives (1) by a union bound over tests. The random superset is used only to prove the count. No randomness enters the circuits.

## Sharpness and the restriction on observations

For $h=0$ and bounded $a,b$ the logarithm of the necessary list length is $`d\log_2(P/d)-O(d)`$. The matching upper up to $O(d)$ in the logarithm holds even for **all** nonempty-star negatives with at most $`2^d`$ true witnesses.

Indeed, on nonempty stars the space of matched pairs before imposing total parity projects injectively to the slopes. At dimension $u$ the odd count is $`2^{u-1}`$, so $`u\le d+1`$. Choose $u$ edges giving coordinates on this space. Some coordinate unit vector has odd total, by linearity. Setting the other $u-1$ coordinates to zero leaves just that one odd pair. Enumerate all sets of at most $d$ edges. Each test statically requires zero slopes there. It is realized by adding the single-coordinate flips of each original enabled tuple in the specified directions at its star. A surviving pair must vanish there by taking differences, and conversely this condition suffices. The map is extensive and uses only ORs, with $a=b=1$. There are at most $`(2ev/d)^d`$ tests by the elementary binomial sum bound. Empty stars can be rejected directly. To reuse a decision requiring affine lists one may also take the affine hull at each star, an increasing fixed truth table that preserves every equation. **A list can still have fewer than four tuples** for general inputs. These upper counts concern the size of a menu of tests. In particular the count does not supply a cheap joint decision on their outputs.

The observation restriction has force even on the matching example alone. With $d$ fixed as the exact number of free positions, a **single** increasing extensive map suffices if observations are unrestricted. At each matching edge a port with address one there is enabled at the first end precisely when the slope is specified, since there are three other primary incidences. For edge $i$ require at least $n-d$ such signals at the other edges. This selects exactly the $d$ free edges on the family. Enable the corresponding flips there, setting all their slopes to zero and leaving one true pair. These tests use thresholds with long certificates. All gates are increasing, with $`O(P^3)`$ gates even by separate quadratic counting tables. When the free count is unknown up to $d$, one may take the $d+1$ maps for the respective counts. This example explains why (1) does not settle adaptive isolation with arbitrary increasing subcircuits.

## The observation size at a polynomial list length

On this family there is a matching scale for increasing extensive images. For $`d=\lfloor\ell\rfloor`$, any polynomial length list covering all the examples by one-pair images requires **some** added port with positive certificate size $`\Omega(P/\ell)`$ measured in input stars, using the least possible uniform bound over true instances of its addition rule. Indeed, with $b=1,h=0$ either $`8(a+1)d\gt n`$ already, or raise (1) to the power $1/d$. Any fixed polynomial raised to that power stays bounded. This applies to monotone preprocessing on the word itself even with arbitrary shared wiring between branches. In particular an increasing binary implementation of the images would need depth at least $`\ell-\log_2\ell-O(1)`$, since the input cone at depth $l$ has at most $`2^l`$ leaves when unfolded. Depth is free in the main question.

For the converse, partition the $n$ positions into $d$ groups of sizes differing by at most one. Use the preceding threshold rule separately in every group, allowing **one** free bit there. Within its group an edge gets the new flips when all other edges have a specified slope. A list of partitions suffices if every $d$-set meets every group once in at least one partition. This is the usual perfect hashing condition with balanced classes.

For a uniform random permutation into the groups, a fixed $d$-set succeeds with probability at least

```math
 \frac{d!\lfloor n/d\rfloor^d}{n^d}
 \ge e^{-d}(1-d/n)^d\ge e^{-d}/2
```

eventually, using the integral lower estimate on the log factorial. The numerator counts placements of ordered positions in distinct groups. So $`\lceil 4e^d d\ln n\rceil`$ independent choices suffice by a union bound over at most $`n^d`$ sets. Fix a good list once. Every new port has positive certificates on at most $`\lceil n/d\rceil+1`$ stars. Its signal uses only the OR at the specified end of each edge, a balanced AND over the other edges in the group and an AND and OR to add the flipped tuple. Thus the image depth is $`\log_2(n/d)+O(1)`$. On this family one may even flag successful groups of the partition by requiring at least one edge with its flip test true in **each** group. No group then has more than one free edge and the total is $d$. Even with the flags, separate trees use $`O(P^2)`$ gates per partition, so the entire list of images and flags costs $`o(P^4)`$ under the physical convention. It uses zero NOTs.

This prices only the isolation operation on the displayed examples. It leaves open the cost of a decision on general unique images and the cost of sharing that decision across a list. The [component charge](price.md) deals with the example family directly.
