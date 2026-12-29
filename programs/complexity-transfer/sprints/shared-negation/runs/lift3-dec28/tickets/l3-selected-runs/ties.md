# Hard pairs that keep their labels through every pin choice

**PREFIX · circuit · candidate extension of [the failure bound](filters.md) at `f2449d46778af62890a731e346e8b93980333b17`.** A hypothetical $`K=2^k=o(P)`$ separator has long stretches on which even conditioning on ties, the exact two opposing words and many shared one-port repairs must leave exponential monotone cost. This gives an obstruction to explaining (2)'s failures just by easy local contradictions.

Use precisely [the fixed model](comparison.md#fixed-model-and-resources) at `1d70969bf7302a25727958663195553d42afd944` with both full closures, the original charge, $`s\le P^8`$ and the three Lift2 premises. Assume $`K\le 2P`$. Use the single piece $U$ of owner size $T$, $`H=2^{\gamma T}\ge P^{12}`$, $L$ repairs, $N$ exterior pins and $`n=\lfloor N/d\rfloor`$ positions of (7). Take the local positives to be just the coherent **rows** supported on internal edges. A monotone circuit accepting these accepts their supersets too. The raw hardness above $`H^4`$ therefore still applies.

## Statement

At **all but at most** $`4(K-1)`$ positions the following data exist, possibly different at each position.

* Two nonempty sets, one of local positive rows and one of full local negative columns, need more than $H$ monotone gates for separation on the local ports. There are fixed labels $`g\lt t`$ for these positives and negatives respectively.
* A set $S$ of $`\Omega(T)`$ ports within the piece is **absent from every word on both sides**. For each selected column, adding any single port of $S$ makes it positive. There is a designated $`q\in S`$ for which the repaired word has one fixed label $`f\ge t`$ on the whole column class.
* All these labels hold simultaneously when, within the current group of $d$ pins, **any subset** is imposed. Even the other single repairs have labels independent of the pin subset, though those labels may vary with the repair and column. Earlier pin groups are imposed throughout and later ones omitted.

At $`K=o(P)`$ one can take $`d=\lfloor N/(10K)\rfloor=\Omega(P/K)`$ eventually, leaving at least three fifths of the positions with this property. One may also take $`d=o(P/K)`$ to get a fraction tending to one. At $`T=\lfloor c_0P\rfloor`$ this gives $`2^{\Omega(P)}`$ monotone hardness. The pin freedom concerns exterior ports all compatible with the same zero assignment. The independent hard tasks still have to be installed separately.

## Counting positions by a vote

At a position call a local word stable if the actual transcript is the same at both ends of the group of pins. By monotonicity it then has that value for every intermediate subset, even for arbitrary partial deletion of the ports disabled by the pins. For any fixed word, at most $K-1$ positions are unstable.

Take the stable local positive rows on one side. On the other use the large-component columns that are stable **and** for which at least half of the $L$ individual repairs are stable. These repairs lose (7) since the negative before the pins is below its repair and the repair keeps its value. Each positive row can be missing from its side at most $K-1$ times. Each large-component column can be missing at most $`3(K-1)`$ times. Its own instability accounts for $K-1$, and fewer than half stable repairs costs more than $L/2$ instabilities among at most $`L(K-1)`$ in total.

Suppose $`a\gt4(K-1)`$ positions each have a monotone test of size at most $`H^3`$ on their two stable sides. Feed the **same** local input into all $a$ tests. A positive gets at least $`a-(K-1)`$ positive votes. A large-component column gets at most $`3(K-1)`$. Use the increasing threshold at $`a-(K-1)`$ and conjoin the small-component test of [the failure proof](filters.md#hard-columns-with-many-different-repairs). The threshold needs $`O(a^2)`$ binary gates by tabulating at-least counts on successive prefixes. The full price $`aH^3+O(a^2)+H+1\lt H^4`$ contradicts raw hardness. Thus at each position outside the stated exceptions the stable sides require more than $`H^3`$.

## Fixing common ports and labels

Fix such a hard position. Since $`16|U|\le C_1T`$ for a fixed constant $`C_1`$ and $`L=\Theta(T)`$, choose a sufficiently small fixed $`\xi\gt0`$ with $`a_0=\lfloor\xi T\rfloor\le L/2`$ and

```math
 \binom{16|U|}{a_0}\le
 (e C_1T/a_0)^{a_0}\le H.
```

This follows as $`\xi\log_2(2eC_1/\xi)\to0`$. For each stable-side column select the first $`a_0`$ stable repair ports in a fixed port order. Classify the column by this set $S$, its own label $t$, and the repaired label $f$ on the first port $q$ of $S$. All ports in $S$ are missing from the column. The order of input words gives $`f\ge t`$. There are at most $`HK^2`$ classes. Group positive rows by their label $g$.

For any pair of classes with $`g\ge t`$ the [comparison at the guessed word](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` separates for at most $s$ binary gates. Use the exterior at the beginning of this position. Freeze each NOT output to the complement of its guessed input digit in $t$. Starting from the cut output, sweep the cut producers backwards with OR for guessed zero and AND for guessed one. The first disagreement decides, while equality passes the true decision. This uses the original $s-k$ binary gates at most once and at most $k$ new gates.

For a pair with $`g\lt t`$, first discard positive rows having any port of this class's $S$ enabled. An OR of at most $`16|U|`$ inputs recognizes the discarded rows and rejects the entire negative class. If **every** remaining pair of classes could be separated for $H$ gates, add that OR back to each such test. For each positive label AND its tests against all column classes. OR over positive labels. This accepts the stable positives and rejects the stable-side columns. Its price, including combining gates, is at most

```math
 HK^3(H+16|U|+3)+K\lt H^3
```

eventually since $`K\le 2P`$ and $`H\ge P^{12}`$. Empty sides can always use constants. This contradicts hardness at the position. A remaining pair therefore gives all the asserted data. Even fixing $S$ to zero leaves the same lower bound since the missing inputs can be ignored on both sides.

[GUARD's inverted label pair](../l3-guard/bands.md#an-unconditional-consequence-of-single-block-hardness) at `63a2cf5948f84dd0ea86a9c6bf23b2703041d148` supplies the earlier fixed-exterior comparison. The additions here are simultaneous stability, the common absent set of individually sufficient repairs and the vote across positions. A small number of labels alone does not give a cheap monotone test for the remaining pair. Nor does the result force a jump in the selected words on this pin interval. These are ties on precisely the comparisons for which a strict inequality would have paid.
