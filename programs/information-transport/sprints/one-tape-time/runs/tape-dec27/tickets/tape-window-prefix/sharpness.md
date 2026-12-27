# A matching cost after an arbitrary shared prefix of the specified length

The [upper bound](prefix.md) is sharp in order on an explicit sparse family. The lower bound below is an adaptation of the [UPDATE evaluation example and record argument](../tape-update-transition/transition.md) at `f0be7082f1a583bf48c6f7a52fee42722be68365`. That argument permits unequal durations and uses soundness of all accepting continuations. Here we use the agreement of histories to synchronize time. A single replacement with timed ports, covered by the common-reference test, will suffice. No claim of a new bound on the underlying decision problem is needed.

## Experiment

For positive integers $`\ell`$ put

```math
b=3\ell,\quad k=2^\ell,\quad q=2^b,\quad
N=bq,\quad h=bk,\quad H=h/2,\quad n=N-H .
```

In a fixed order of the $q$ elements of the field of size $q$, take the evaluations of every polynomial of degree less than $k$, in a fixed $b$-bit basis. Denote the set of these words by $Y$. Each choice of $k$ points gives a bijection to all assignments of their values. Indeed the difference of distinct polynomials cannot have $k$ roots, and the domain and range have equal size. Hence $`\log_2 |Y|=h`$. Fix **any** prefix of $H$ bits, corresponding to $`k/2`$ points. On a uniformly chosen word of $Y$ with that prefix, any $`k/2`$ remaining symbols are jointly uniform. Two distinct legal continuations differ in at least $`q-k+1`$ bits, since they differ on at least that many symbols.

Take any supply in the [prefix experiment](prefix.md), with a fixed bound on the number of states. Only selected accepting paths are needed. Require soundness on every compatible reference splice. If the resulting paths must also satisfy prefix agreement, it is an additional conclusion required of all such splices. Discarding incompatible histories after checking the assembled input would weaken the test. No promise on arbitrary unsupplied paths enters the proof.

All the indicated paths give the same time and work configuration just before testing the first suffix bit. Call their common remaining duration $T$, including the answer, and the number of work moves on a particular suffix $M$. One may supply an arbitrary shared starting configuration and start time at this cut. For all sufficiently large $`\ell`$ either $`T\gt N^2`$ or

```math
\Pr\left[M\ge\frac{nH}{1072b}\right]\ge 1-2^{-b}. \qquad (1)
```

Thus $`T=\Omega(Nh/\log h)`$ in either case. The upper construction on the entire catalogue takes $`O(Nh/\log h)`$ even including the prefix. This gives a matching order on a family with $`h^2=o(N)`$. No direct sum of costs at different prefix cuts is used.

## One admissible replacement

Assume $`T\le N^2`$. Use tiles of $`w=H/8`$ consecutive cells, an integer for large $`\ell`$. For each path choose one of the $w$ translates with at most $`X\le M/w`$ crossings between successive steps. Every unit move crosses a boundary in just one translate. Count positions relative to the common starting head and times relative to the common start. A tile intersecting the left end can be padded with zeros outside the work tape.

Number each tile's local parts starting at zero. Assign each step to its departure tile and to the part given by the number of earlier suffix consumptions in that tile divided by $H$, rounded down. A consumption is one input advance before the marker. All pauses count as steps. These parts are the slots. Let $F$ count changes of part within tiles between successive uses of the same tile, summed over tiles. Then $`F\le n/H`$. A slot has at most $H$ consumptions. Its $v$ visits are the maximal consecutive time intervals of that slot. The total number of visits is at most $`1+X+F`$. A boundary between visits either crosses tiles or changes the part inside a tile.

Record a slot's translate, tile, part, number of visits, and whether this is the first or last part used in that tile. For each visit record both ports, including **time**, head position, state, cursor and the currently exposed input symbol. At the beginning of the first visit record the tile contents if an earlier part exists. At the end of the last visit do so if a later part exists.

On two paths with the same record, substitute every visit of this slot from the second path into the first. The first path is the reference. The absolute times and both sides of every port agree, as do the consumed positions $J$. Use the donor bits on $J$ and the reference bits elsewhere. Agreement of tested symbols during a stall follows by following the cursor forward to its advance or to the marker. Every switch along the way preserves that symbol. This includes a visit starting at the initial suffix cut. The incoming prefix need only agree up to first arrival. The port on that visit separately requires equality of the exposed bit when a donor enters there.

The first substituted visit starts with the right contents by the snapshot or the common starting configuration. Between visits in this slot neither path touches the tile. The slot includes every use of the tile between its first and last visit. The exit snapshot restores the reference contents if needed later. No outside cell is written by the donor. In particular any successive uses of a cell that change donor match the reference at the entry or exit cut in between. This meets the original cell condition too. With an actual prefix, a last prefix visit and the first substituted visit match on the common preparation if no earlier suffix part intervenes. If the last part needs no exit snapshot, there is no later visit there. The splice is therefore among the required ones and accepts.

Only $`j=|J|\le H\lt q-k+1`$ positions can change. By distance the assembled word is the reference word. **Each realized record fixes one tuple on its consumed positions.** The record can be chosen adaptively and can depend on the whole suffix.

## Probability and prices

Use fixed-width $`32b`$-bit headers and $`32b`$ bits for each pair of visit ports. These sizes are sufficient for large $b$. For example, allow $`5b`$ bits each for time or count up to $`N^2+1`$ and for a signed head or tile index, $`3b`$ for cursor, translate or part and $b$ for the fixed state and symbol fields at one port. This covers the flags too. The header determines the remaining length, including the number $a$ of indicated snapshots. Thus the records have a common prefix-free code with lengths

```math
D=32b(1+v)+aw .
```

The union $J$ consists of at most $v$ intervals. Its complete field symbols use at least $`j-2bv`$ bits and number at most $`H/b=k/2`$. Their uniformity and the fixed tuple give probability at most $`2^{-j+2bv}`$ that this particular record occurs, under the uniform law conditional only on the original prefix. No independence after revealing the record is assumed. The probability of **any** occurring record with $`j\gt D+2bv+b`$ is at most $`2^{-b}`$ by summing $`2^{-D-b}`$ over the prefix-free code.

For each other word sum the inequalities over its slots. There are at most as many slots as visits. Every internal transfer of a tile accounts for at most two snapshots. Therefore

```math
n\le 67b(1+X+F)+2wF .
```

Since $`2wF\le n/4`$ and $`67b(1+n/H)\le n/4`$ eventually, $`X\ge n/(134b)`$. This proves (1) by $`M\ge wX`$. The exceptional set may depend on the supply, the prefix and the chosen paths. Arbitrarily long delays defeat the small time fields, which explains the alternative in (1). All claims here are hand derivations. The assembled-frame Lean proof concerns the upper bound only.

Run `python3 -B bounds.py` in this directory. [The finite check](bounds.py) tests the field widths and the final numerical inequality just below the claimed motion threshold for $`10\le\ell\le100`$, allowing the stipulated control field. It also checks the loss at interval endpoints on 62,464 small ownership masks. It does not enumerate the large catalogues.
