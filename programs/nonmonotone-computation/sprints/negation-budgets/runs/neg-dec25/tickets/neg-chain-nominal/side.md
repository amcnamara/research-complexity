# Quadratic side is sometimes necessary

Consider [one positive projection](projection.md#model) from side $s$ to the nominal promise on side $`n\ge6`$. Allow constants, repeated variables, arbitrary wiring, any target span $T$ within the legal range and an unnamed block whose location can change with the input. The source interval starts at $a$ and has span $D$. Use either PM or EVEN. The result also holds when the target decision is any function agreeing with the source answer on all projected inputs.

For the following ranges define $k$ as indicated. All source intervals must fit.

| Source | Range | Number $k$ of independent binary choices |
|---|---|---|
| Nullity | $`s\ge3`$, $`0\le a\le(s-1)(s-2)`$ | $`\min(a,(s-1)^2-a)`$ |
| Weight | $`s\ge3`$, $`2s-1\le a\le s(s-1)`$ | $`\min(a,s^2-1-a)`$ |

Then

```math
k\ \le\ 9n+3\max(0,T-D).
```

In particular for $a$ and the distance from $a$ to the maximum both of order $`s^2`$, taking $`T=D`$ requires $`n=\Omega(s^2)`$ even on a single source level. The [quadratic upper bound](projection.md#quantifiers-and-scale) is therefore optimal in order for the worst start, including with the PM weight adapter. This lower bound concerns the size of the target **side**, not the number of gates of a decision circuit. It does not charge for gates reading the projected input.

## Enough variables must occur

For a nullity source every edge $e$ can change either answer at nullity exactly $a$. Isolate the row of $e$. On the remaining complete $`(s-1)`$ by $s$ rectangle take a tree containing a matching onto all columns except the column of $e$. Such a matching is a forest and extends to a tree. Add $a$ chords, possible up to $`(s-1)(s-2)`$. Adding $e$ is a bridge step. It converts a graph with an isolate to a connected graph with a perfect matching. An omitted variable would identify those two inputs.

For weight and $`D\ge1`$, start with a spanning tree including a perfect matching and having the row of $e$ attached just by $e$. Extend the other rows as needed to reach weight $`a+1`$, keeping that row at degree one. This fits up to $`s(s-1)+1`$. Removing $e$ changes both answers, so every variable must occur.

For weight and $`D=0`$, at most one variable can be omitted. Given two positions $`e,f`$, transpose if necessary so that they have distinct rows. Make the row of $e$ a leaf with edge $e$, and forbid $f$. The remaining complete $`(s-1)`$ by $s$ rectangle minus $f$ is connected, and contains a matching onto all columns except the column of $e$. If needed interchange two partners to avoid $f$, since $`s-1\ge2`$. Extend the matching to a tree there. With $e$ included this gives weight $`2s-1`$. Add arbitrary further permitted edges up to $a$, possible since there are $`s(s-1)`$ permitted positions. Replacing $e$ by $f$ now isolates the row of $e$ without changing weight. The two positions cannot both be omitted.

## A cube on the bottom layer

For nullity fix a spanning tree and choose exactly $a$ of its $`M=(s-1)^2`$ possible chords. For weight let $`M=s^2-1`$, fix one position absent, choosing the omitted one if there is one, and choose $a$ of the remaining positions. In either case all $M$ positions occur in the projection.

Choose $`k=\min(a,M-a)`$ disjoint pairs of these positions and set exactly one member of each pair, independently. Fix $`a-k`$ other positions present and the rest absent. There is room since $`a+k\le M`$. On one designated member of each pair these $`2^k`$ inputs realize the whole binary cube. Choose a single output occurrence for each of those $k$ members.

Each bottom input extends to another promised input by adding $D$ distinct edges. For nullity they are unused chords. For weight the extra position fixed absent may be added too, since when $`D>0`$ all positions occur. Thus the target gains at least $D$ edges. By the [weight maximum on the nominal promise](reverse.md#one-projection-preserving-the-decision), each bottom image has weight at most

```math
m^2+2(n-m)+T-D,\qquad m=\lfloor n/2\rfloor .
```

Let $`j\le m`$ denote the number of missing positions of any qualifying block in this image. The number of present positions outside it is at most $`2(n-m)+T-D+j`$. Consequently the image differs from the graph of this complete block alone in at most

```math
2(n-m)+T-D+2j\ \le\ 2n+\max(0,T-D)
```

positions. This bound uses the *upper* end of the target band even though only the bottom images are being counted.

## Counting the possible block locations

There are at most $`2^{2n}`$ choices of the two block shores. Restrict each complete block indicator to the $k$ designated occurrences. Every binary string of length $k$ is within Hamming distance $`R=2n+\max(0,T-D)`$ of one of these centers.

For a fixed center, sum $`4^{-\mathrm{dist}}`$ over the entire cube. Each coordinate contributes a factor of one for agreement and one quarter for disagreement, giving the total $`(1+1/4)^k`$. Every point at distance at most $R$ contributes at least $`4^{-R}`$, so covering requires

```math
2^k\ \le\ 2^{2n}4^R(5/4)^k,
\qquad (8/5)^k\ \le\ 2^{2n+2R}.
```

Since $`(8/5)^3>4`$, cubing gives $`2k\le 6n+6R`$ and the claimed bound follows. This argument permits all placements, with no inference of a single common block across different inputs.
