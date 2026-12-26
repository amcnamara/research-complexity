# A genuine exterior beyond bounded-gap probe tests

Use [the graph switch (4)](cuts.md#a-read-once-pair-and-a-matching-upper-bound) with the following seed and long exterior. The repair (8) with no retained edges costs linear size in the supplied circuit and gives $`O(w)`$ covers per matrix. In contrast, even allowing arbitrary classifiers, the [local test for the missed bit](https://github.com/amcnamara/research-complexity/blob/120c207521b6591a0dfd3e54930f3770cd7effab/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md#a-local-test-with-an-ordinary-circuit) with sublinear gap needs exponentially many tests. The obstruction is to that specific method on these tables, with the rejection condition on all enabled rejecting rectangles. It is not a cost lower bound on the bit itself.

## Enlarging the exceptional class

Fix $`k\ge2`$. Each of two lists $X,Y$ has $`w=2k`$ positions. Designate the first position as a star and let $B$ here denote the set of the other $`2k-1`$ positions. Bits outside these lists are a main tag $b$ and individual probe tags $`p_{Z,i}`$ for $`Z=X,Y`$. Take thresholds $`L_Z=[|Z|\ge k]`$ by the binary prefix take-or-skip recurrence. Each proof selects a $k$-subset. Use one physical product $`T=L_X L_Y`$ and put

```math
D_0=bT\lor\bigvee_{Z,i}p_{Z,i}L_Z,\qquad
G=b\left([|X\cap Y|\ge k]\lor [|X\cap B|\ge k][|Y\cap B|\ge k]\right)\lor\bigvee_{Z,i}p_{Z,i}[|Z\setminus\{i\}|\ge k].
```

Let $E$ be the OR of three positive conditions.

* At least two tags are present.
* The main tag is present and some side contains the star and more than $k$ ones.
* A probe tag is present, its indicated bit is present and that side has more than $k$ ones.

Use $`H(X,Y,\ldots,z)=D_0 z\lor G D_0 E`$ with private positive copies in the second branch, and $`h=H(X,Y,\ldots,\neg G)`$. Cost is $`O(k^3)`$ binary gates by direct thresholds, including all guard work. This varies [the earlier block example](https://github.com/amcnamara/research-complexity/blob/a78c017858c9b847bbd11333b6e4fa3299bfaf2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/examples.md) by taking an exceptional class of all sets avoiding a single position.

On a sole main tag the answer is existence of distinct enabled $k$-sets with at least one containing the star. If a side contains the star and more than $k$ ones it offers two different such choices, so the answer is true provided the other threshold holds. Otherwise each star-containing side is exact. When both sides avoid the star, the guard rejects. When exactly one contains it, overlap is below $k$. With two exact star-containing choices the guard tests equality. A sole probe asks for its threshold and its indicated bit. With no tags the answer is false, and with several it is $`D_0`$. These descriptions imply monotonicity also as tags are added. The main tag cannot be folded away. Turning it on at a distinct star-containing pair with no probes changes the answer from zero to one and exhibits $`A\ne h`$.

## Profiles at the failed product

The private branch requiring $G$ has empty acceptance. In the main query two proofs $S,T'$ are accepted iff they are distinct and their union contains the star. The outside proof contains the nonempty tag $b$ and a one at the frozen NOT. In the switch the context also contains the flags and an occupancy proof. These extra labels do not alter the main query before the tie.

At either threshold the prime columns are exactly the $w$ membership tests. A fixed opposite set containing the star excludes just one choice, hence asks for membership somewhere outside that choice. An opposite set avoiding the star asks for the star. The probes supply all membership tests, which are incomparable. All $`\binom{2k}{k}`$ rows are prime because of their distinct equal-size membership patterns. The same width bound holds down the recurrence. With fixed suffix choices, a query at a live prefix asks for all or none, membership, or exclusion of one set of the prescribed size. All membership tests on variable prefix positions are available by extending through a probe. Forced and empty prefixes cost at most one. A take-product has a single-proof child, so a slice on the other side suffices. Tag products and the frozen NOT factor also have a single-proof child. Remaining ORs have one output context or inherit the prefix description.

At $T$ there is one nonempty column. Every product of two membership tests contains a diagonal pair, since one $k$-set can include the two indicated positions. Thus **one prime query fails**, and the two row counts force column children at width $w$. No alternative below the children can waive this failure. The positive branch must stay separate when measuring the supplied syntax.

## Why even selecting positions per test is expensive

Recall the local criterion. A test selects any subset of the $`2w`$ membership positions, keeping the two sides distinct. It detects an individual positive pair only if its selected pattern has weight at least $r$ and passes a classifier. The classifier must reject every subpattern of weight at least $r$ of every selected union from an enabled rejecting rectangle. Define $d$ as the maximum selected negative union weight minus $r$, clipped below at zero. Different tests can use different position lists, thresholds and classifiers.

Focus on positives whose two sets contain the star and whose union is $`\{\star\}\cup S`$ with $`S\subseteq B`$ of size $k$. Every such $S$ occurs by omitting a different member on each side. These words already matter on the sole main tag with both sides exact. The following negatives have both thresholds true and require a decision even if one ignores instances where the zero cofactor already suffices.

1. Take the same exact $k$-set on both sides. Only that diagonal is enabled.
2. Set both sides to all of $B$, enabling every pair avoiding the star. Their union of active probe positions includes every nonstar position on both sides.

Both answers are zero with the sole main tag. These positives and negatives persist in the switch even on the diagonal of the tied raw pair. Set both switches on, use any independent orientation, set $`r=c=0`$ in the notation of (4), and keep the seed tags as above. The first branch alone can contribute there. Alternatively set the untied second switch off. Disabling the missed bit loses the chosen positives, while forcing it on accepts the indicated negatives.

Let $J$ be the set of nonstar indices selected on at least one side by a fixed test. If it detects one of the specified positives, then it sees the **entire union** after forgetting the side of each observed one. Otherwise at most $k$ indices are seen. Complete them to one $k$-set and take its diagonal negative. Its selected pattern contains all the observed ones, contradicting the classifier condition. In particular $`S\subseteq J`$.

Let $j$ count selected nonstar positions with their sides. By the second negative, $`r\ge j-d`$. At most two observed ones are stars. Thus at most $`d+2`$ of the $j$ positions can be absent from the detected pattern. Every index of $`J\setminus S`$ accounts for such an absence. Hence $`|J|\le k+d+2`$ and a test of gap at most $d$ detects at most $`\binom{\min(2k-1,k+d+2)}{k}`$ different unions. A menu covering all the positives needs at least

```math
\frac{\binom{2k-1}{k}}{\binom{\min(2k-1,k+d+2)}{k}}
=2^{2k-o(k)}\qquad\text{when }d=o(k). \qquad (10)
```

Indeed the numerator is half the middle binomial coefficient and the denominator is at most $`\binom{k+d+2}{d+2}\le(e(k+d+2)/(d+2))^{d+2}`$. This barrier does not use classifier size. In particular it defeats every fixed gap with polynomially many tests when $`m=\Theta(k^3)`$ graph vertices are used at bounded degree. If the graph has linear carving width, preserving both cofactors is itself expensive by (7). Nevertheless (8) with the empty retained graph repairs the tie without classifying the missing query.

## Finite audit

[seed.py](seed.py) enumerates every list of selected positions for three small sizes, allowing any classifier and imposing just the two kinds of negative above. The smallest admissible threshold for each list at gap zero maximizes detection. Any point in the downward closure of a selected negative is forbidden. All other points at that threshold can be accepted at once under this relaxation.

| $k$ | Prime rows and columns at each child | Main words checked | Position lists | Most unions detected at gap zero |
|---:|---:|---:|---:|---:|
| 2 | 6 and 4 | 256 | 256 | 3 of 3 |
| 3 | 20 and 6 | 4,096 | 4,096 | 9 of 10 |
| 4 | 70 and 8 | 65,536 | 65,536 | 15 of 35 |

Each product has profile $`(1,1,1)`$ for prime rows, prime columns and misses. The finite audit omits the always rejected private branch. It checks the main answer on all words with the main tag alone and the prices on all enabled choices. The proof of (10) is independent of enumeration.
