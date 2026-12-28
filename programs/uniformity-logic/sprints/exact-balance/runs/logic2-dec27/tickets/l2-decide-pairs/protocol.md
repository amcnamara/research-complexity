# Recovering labels missed by all singleton tests

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Finite checks in Lean](Votes.lean) · candidate for independent review

There are three relevant meanings of a pair test. The distinction affects the construction cost.

* With fixed Boolean rows, the supervisor's predicted inequalities give a gain over disjunctions on exact supports. This first proof uses existence of maps.
* With fixed CLOCK tables a **word** can select one of the maps before a branch tests a pair. A single layout then handles all maps. The relevant bound is on the sum of collisions, and explicit maps suffice. No query depends on a reply. A returned gap bit of such a mixture need not itself be a Boolean disjunction of pairs.
* If a second round is allowed, the singleton reports identify a map with the fewest colliding labels. Its residual queries use Boolean pair rows even before taking the population average. This costs more description bits.

The latter two arguments use the actual distinction between positive certificates in a word and the promise on the fraction of words. No intermediate **source** fraction is allowed in these arguments. Intermediate **pooled** replies in the second argument will be free.

## Fixed positions and exact labels

Let $`N=2^n`$, $`0\lt\gamma\lt 1/2`$, $`1-2\gamma\lt\sigma\lt 1-\gamma`$. Define

```math
 \chi=(1+\sigma)/2,\qquad \chi\lt\kappa\lt\sigma+\gamma,\qquad
 d=\lfloor N^\kappa\rfloor . \qquad (1)
```

There are $N$ labels with exact support $S$ of size at most $d$. Use $`W=8N`$ positions with $`m=2^{\lceil\sigma n\rceil}`$ cells each. An unknown common set of at most $`E\le A W^{1-\gamma}`$ positions permits arbitrary edits of any subset of their cells. Here $A$ is any fixed finite constant. The layout and decoder need no value of $A$. Guarantees below hold for all sufficiently large $N$ with common onset. The [fixed disjunction exponent](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md) is $\chi$ in this range with $`E=\Theta(W^{1-\gamma})`$. The interval extension there permits free choices at each source-dependent intermediate row, which the exact-label argument does not need to tolerate.

Take a fixed family $G$ of $h$ maps to $B$ buckets. Write

```math
 Y_g=\{i\in S:\exists j\in S,\ j\ne i,\ g(j)=g(i)\},
 \qquad A_g=S\setminus Y_g. \qquad (2)
```

For a pool $P$, write $`b_g(P)`$ for the bit of intersection with $`Y_g`$. For a fixed map this is the positive pair row

```math
 b_g(P)=\bigvee_{i\in P}\ \bigvee_{j\ne i:\,g(j)=g(i)}
 (x_i\land x_j),\qquad x_i=\mathbf1_{\{i\in S\}}. \qquad (3)
```

The second member may be outside the pool. The [two-label construction](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#two-sets-of-fixed-reports) uses precisely (2) and (3).

**Singleton cells.** Allocate half the tables. For every map and bucket, for each bit of the $n$-bit label and each bit value, take the disjunction of the members having that value. Repeat at $`T=2^{\lfloor u n\rfloor}`$ consecutive positions within one table. Require $`1-\gamma\lt u\lt1`$ and

```math
 2nhB\le (m/2)(W/T). \qquad (4)
```

List tests in the indicated lexicographic order, zero-based. Test number $j$ uses table $`\lfloor j/(W/T)\rfloor`$ and block $`j\bmod(W/T)`$. All divisions are integral where required since $T$ divides $W$. Every strict majority is correct because $`T\gt2E`$ eventually. Empty buckets give all zeros, singles give one occupied side at every bit, and any two distinct members force both sides at a differing bit. This recovers the exact $`A_g`$ for every map, simultaneously, even if different maps overload at different labels. In particular the union of these sets recovers every member except

```math
 H=\bigcap_{g\in G}Y_g. \qquad (5)
```

**Residual cells.** Use a group of $M$ tables, an integer prime $q$, and $D$ coefficient digits with $`q^D\ge N`$. Give label $i$ the polynomial $`P_i`$ whose coefficients are its base-$q$ digits, starting at degree zero. At each point $x$ take all buckets of equal evaluations. Put the pool of value $y$ at position $z$ and group-relative table $c$ in sweep $j$ by

```math
 b=\lceil q/M\rceil,\quad R=\lfloor W/(qb)\rfloor,\quad w=qR,\qquad
 z=(jq+x)b+\lfloor y/M\rfloor,\quad c=y\bmod M . \qquad (6)
```

Use $`0\le x,y\lt q`$ and $`0\le j\lt R`$. Pad unused cells with zeros and ignore them. By [the inverse coordinates](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#packing-a-sweep), each label uses $w$ **different positions**. Indeed $`\lfloor z/b\rfloor=jq+x`$. At most $E$ of that label's votes can be bad, even if corruptions hit every occupied cell at those positions. Sharing a position in different tables does not mean sharing a pool. Two different labels agree in at most $`DR`$ pools by the polynomial root bound. When $`q\ge M`$ and $`2q^2\le MW`$, we have $`qb\le W`$, so $`R\ge W/(2qb)`$ and $`w\ge MW/(4q)`$. We always arrange $`w\ge8E`$.

## Fixed Boolean rows at the predicted finite exponents

Take $`h=2^{\lceil an\rceil}`$ with fixed $`a\gt0`$ satisfying

```math
 \kappa+2a\lt\sigma+\gamma,\qquad 2\kappa-a\lt1+\sigma . \qquad (7)
```

Equivalently one may take $`2(\kappa-\chi)\lt a\lt(\sigma+\gamma-\kappa)/2`$, possible for $`0\lt\kappa-\chi\lt(\sigma+\gamma-\chi)/5`$. In particular $`a\lt\sigma`$. Use $`B=16dh`$. By [the repeat count proof](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family), one family works for all $S$ with at least one map satisfying

```math
 |Y_g|\le s=\lceil 2dn/h\rceil . \qquad (8)
```

Indeed each next member of a fixed support of size $d$ repeats a bucket with conditional probability at most $`1/(16h)`$. The exponential moment at base four of the number of repeats over all maps is at most $`(1+3/(16h))^{dh}\lt2^d`$. A union bound over at most $`2^{nd}`$ supports excludes $dn$ or more repeats on any support. Removing members can only reduce collisions, and each bucket with at least two members charges at most two colliding labels per repeat. The map witnessing (8) can depend on the support.

Choose $`1-\gamma\lt u\lt1+\sigma-\kappa-2a`$ for (4). For every map allocate a disjoint group of $`M=m/(2h)`$ residual tables, eventually integral. Choose an exponent $v$ and prime $q$ with

```math
 \kappa-a\lt v\lt\min\{\sigma+\gamma-a,(1+\sigma-a)/2\},
 \qquad 2^{\lceil vn\rceil}\lt q\le2^{1+\lceil vn\rceil} . \qquad (9)
```

The interval follows from (7). Take the first prime above the lower endpoint by Bertrand's theorem, and $`D=\lceil1/v\rceil`$. Then $`q/M\to\infty`$, $`q^2=o(MW)`$, $`w\ge MW/(4q)\ge8E`$ with a growing power margin, and $`Ds\le q/8`$ eventually. In particular the ceiling and the logarithm in (8) fit.

Test (3) for each pool in that map's group. Let $`Z_g`$ be the labels passing strict majority among their incident cells. Every label of $`Y_g`$ passes even on an overloaded map. If $`|Y_g|\le s`$, an outsider to $`Y_g`$ gets at most $`D s R+E\le w/4`$ yes votes. This includes equality at the cap. Thus

```math
 S=\bigcap_{g\in G}(A_g\cup Z_g). \qquad (10)
```

Every set contains $S$ and at least one equals $S$. No agreement of errors between different maps is needed beyond the common cardinality bound at each label. This verifies the supervisor's proposed finite gain. The probabilistic construction is an existence proof for a fixed layout. It supplies no algorithm for the table to evaluate a chosen map at the literal cost.

## One residual layout with an average over maps

Retain (2)–(6) and use **one** group of $`M=m/2`$ residual tables. In place of (8) require only a bound on total incidence

```math
 C=\sum_{g\in G}|Y_g|,\qquad 32D C\le hq . \qquad (11)
```

Preassign each residual cell the experiment (3) with a uniform choice of $g$. Write $`V(P)=\sum_{g\in G} b_g(P)`$. On a clean position require only

```math
 4V(P)\le h\ \Longrightarrow\ \text{reply zero},\qquad
 V(P)=h\ \Longrightarrow\ \text{reply one}. \qquad (12)
```

Use strict majority on the $w$ incident cells and call the set passing $Z$. Then

```math
 S=\left(\bigcup_{g\in G} A_g\right)\cup Z . \qquad (13)
```

Indeed every $`i\in H`$ forces one for **every map** on every incident pool. It passes with at least $`w-E`$ ones. For $`i\notin S`$, let $`P(t)`$ denote its pool at trial $t$, with one trial per point and sweep. Counting first by map and then by colliding label gives

```math
 \sum_t V(P(t))
 \le\sum_{g\in G}\sum_{j\in Y_g}|\{t:j\in P(t)\}|
 \le DR C . \qquad (14)
```

A clean positive reply consumes more than $`h/4`$ of this sum even if that particular reply was free. Thus there are at most $`4DRC/h\le w/8`$ clean positives. Adding all $E$ bad trials still gives at most $`w/4`$. [Votes.lean](Votes.lean) checks the finite counting, the two strict majority conclusions, and the gap arithmetic. The positions here are the distinct offsets through one label. No bound on the maximum load of a map, or even identification of a good map, was used.

This is a fixed family of **experiments**. For example one can implement (12) from a probability that is within $`1/12`$ of $`V(P)/h`$, with the usual one-third and two-thirds gap. There is no free source of external randomness. The map choice will be a specified field of the words counted by CLOCK. Treating the returned bit itself as (3) for some fixed map would be invalid. For instance take a pool containing one label, with four possible partners. In each of four maps only the corresponding partner shares that label's bucket. The full support forces a one while every subset of size at most two forces zero. No Boolean OR of positive certificates of width at most two can meet both demands on these supports.

## Boolean alternative with a second round

For maps with the same bound (11), maximizing $`|A_g|`$ using the exact first replies minimizes $`|Y_g|=|S|-|A_g|`$. Break ties by index. This selects one map with $`|Y_g|\le C/h`$ before asking a single group of residual questions, now using (3) for **only** that map. Its majority decoder returns $`Y_g`$ exactly since $`D|Y_g|R+E\le w/32+w/8`$ for an outsider. Return the union with its $`A_g`$. This uses genuine Boolean pair rows at the cost of adaptivity and a map index in each second-round description. The common guarantee must apply to all the eligible descriptions at once. Both this and (13) exploit a single exact support throughout.
