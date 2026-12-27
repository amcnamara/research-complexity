# Preserving a supplied separator can cost every parallel NOT

There is a distinction between translating the actual output of a circuit and finding any separator for the same promise. For the [closed vertex experiment](../../../../CONTROL.md#the-promise-matters), take a serial separator with at most $k$ NOTs, $B$ binary gates and $`k\ge1`$. Assume

```math
4k-3\le 15(v-5).
```

There exists **another** serial separator with $k$ NOTs and $`B+O(P+k)`$ binary gates whose full output function needs exactly $2k-1$ parallel NOTs, regardless of allowed binary size. The hypothesis on $k$ holds eventually at the ticket's sublinear cap. The conclusion preserves polynomial size if the initial separator has polynomial size. A monotone OR over all rows gives the initial separator without a size guarantee.

## An interval where both answers are free

Fix a vertex $w$ of the simple four-regular host. Take the row selecting address zero on all edges. At $w$ replace its selected tuple by the three tuples changing the first incident bit, the second bit, or both. Leave all other selected tuples in place. Call this word $u$.

No legal negative lies above $u$. At $w$ the column's test for agreement with the charge is an affine equation over the two-element field in the tuple bits. Satisfying three corners of the indicated square forces the fourth by addition. A column covering $u$ would thus contain the whole original row, impossible by odd charge.

Form $W$ by allowing every port at vertices outside $w$ and its four neighbors, keeping the five indicated blocks equal to $u$. No positive lies below $W$. The neighbors force all addresses incident to $w$ to zero on any consistent row, which the block at $w$ prohibits. Therefore the interval $`[u,W]`$ is entirely outside the promise. It contains exactly $`15(v-5)`$ free bits, since each other block retains its original selected port.

Use the positive tests $`G(x)=[x\not\le W]`$ and $`T(x)=[u\le x]`$. They are an OR of ports outside $W$ and an AND of ports in $u$, together costing at most $P$ binary gates. Positives have $G=1$, negatives have $T=0$, and the free interval is exactly the region $G=0,T=1$.

## Share the chain, including all direct paths

For $m=2k-1$ use the [scalar drop example](transfer.md#which-counts-are-sharp) on $2m-1$ free coordinates and its linear serial realization. Pad the given separator's chain at its end if necessary by unused NOTs on constants. Write $`f_i,g_i`$ for the two circuits' positive producers, each evaluated on the raw bits and at most the previous physical NOT. Replace the two chains by a shared one with inputs to NOT $i$ given by

```math
(G\land f_i)\lor(T\land g_i).
```

The only incoming direct NOT dependency is the allowed one. In each of the two original binary DAGs use the shared outputs for the corresponding NOTs. Call their final wires $F,H$ respectively, and return

```math
(G\land T)\lor(G\land F)\lor(T\land H).
```

On the region $G=1,T=0$ every physical stage agrees with the supplied separator by induction. On $G=0,T=1$ the analogous induction gives the scalar drop example. When both guards are one the result is one, and when both are zero it is zero. This exhausts the domain, including both closures. The extra mixing costs $3k+5$ binary gates beyond the guards and two original binary DAGs. A chain inside the free interval has $m$ decreases, so any parallel circuit agreeing **everywhere** needs at least $m$ NOTs. [Flattening](transfer.md#open-both-continuations) supplies the matching upper bound.

This does not give a lower bound of $m$ on the minimum parallel cost of separating the two legal sets. It rules out a smaller general translation preserving the supplied scalar function, even on a family with cheap serial separators if such a family exists.

## Replay

Run `python3 -B splice.py` in this directory. The [finite check](splice.py) uses the six-vertex octahedral graph and a single charge. All 4,096 address rows fail containment in $W$. Of the 256 local column patterns at the charged vertex, all 32 satisfying the three corners also satisfy the fourth. The script uses a complete row DNF followed by four NOTs and combines it with the serial drop example. It checks 8,196 legal words with multiplicities, and a chain across all 15 free bits with answer sequence `1010101010101000`. Counts before and after flattening are 24,821 and 24,865 binary gates, four and seven unary. The full claim for every word and all host orders is the hand proof above.
