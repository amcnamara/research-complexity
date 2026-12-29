# A limit on replay against fixed triples of fillings

[Adaptive replay](coupling.md) · [The exchange](exchange.md) · [Finite checks](check_fixed.py)

Consider trying to remove the logarithms in the exchange by changing the reciprocal graphs, then pairing **particular fillings** before seeing the transcripts. There is an obstruction even to very general changes of the graphs.

## What any fixed pairing must allow

Use any matrix and the reciprocal, self-default tables of [the specified printing](../bit-three-to-one/bits.md). Consider any triple $X,Y,J$ of filled tables with the distinguished source zero. Controls $X,Y$ have just one other endpoint each, at $t,r$ respectively, where $`t\ne r`$. Both $t$ and $r$ are sinks of $J$. This includes the red deletion of [the counting proof](exchange.md#two-controls-two-promised-tables). We impose no bound on how many edges change and no constraint on how the addresses were filled.

For any $`0\lt\delta\lt1`$, there is a common random assignment of sets $Q(X)$ to controls, of size $`O(n\log(1/\delta))+o(n)`$ **individual address positions** per control, with the following property. For each fixed triple, with probability at least $`1-\delta`$, either $Q(X)$ meets the differences between $X$ and $J$, or $Q(Y)$ meets the differences between $Y$ and $J$.

The sets may use the identity of the control's sink. In a proof using arbitrary sets assigned to each control, this dependence is allowed. It is even possible to index such a test by a guessed sink and check its two ports within the stated budget. Each indicated address bit has a printed copy via the aligned tap and trace recomputation. There is no free access to a whole pointer.

## Proof

Let $S$ be the forward table. Add the following $k$-bit labels by XOR, denoted by $`\oplus`$.

```math
\bigoplus_z \big(z\oplus S(z)\big)
=\bigoplus_{z\text{ endpoint}} z.
```

Self defaults contribute zero and every real edge contributes both its ends. A vertex with both ports used contributes twice and cancels. Thus the left side is $t$ for $X$ and $r$ for $Y$.

Let $E$ be the block diagonal matrix with four copies of $D$. Write $`d(v)`$ for the least number of columns of $E$ whose XOR is $v$. It is finite by full rank. On subtracting the identities for the two controls, the terms $z$ cancel and each different forward address bit contributes exactly one column. Hence at least $`d(t\oplus r)`$ forward address positions differ between $X$ and $Y$, independent of the fillings.

Use the following two sets together on each control with sink $t$.

1. Include all eight address fields of every row $z$ with $`d(t\oplus z)\le k/64`$. The number of such rows is at most

```math
\sum_{j\le k/64}\binom{4k}{j}
\le 256^{k/64}(1+1/256)^{4k}\lt 2^{k/4}.
```

This costs at most $`8k2^{k/4}=o(n)`$ address bits, since $`4n=2^k`$. If $`d(t\oplus r)\le k/64`$, row $r$ changes between $X$ and $J$ because it becomes a sink. Both of its proposals were included in the test from $X$.

2. Draw $`m=\lceil1024n\ln(1/\delta)\rceil`$ forward address positions independently with replacement, using the **same** list on all controls. Include these positions. There are $16nk$ possible forward positions. If $`d(t\oplus r)\gt k/64`$, the probability of missing every difference of $X,Y$ is at most

```math
\left(1-\frac{1}{1024n}\right)^m\le\delta.
```

Any difference found this way separates at least one of the two controls from $J$ at a position included on both sides. This proves the assertion.

## Consequence and quantifiers

For any distribution on the triples fixed in advance, averaging over the list gives a **deterministic** assignment of sets meeting a difference on at least one side with probability at least $`1-\delta`$. Thus one cannot prove that all assignments of $`o(nk)`$ probes necessarily miss both changes with a fixed positive probability on such a distribution. Even inspecting only the two red comparisons is enough to exhibit the obstruction. Taking $`\delta=1/k`$ still uses $`o(nk)`$ observations.

This does not build a reduction. Hitting a changed position need not reveal the new field value. The argument says nothing about the full accept and reject conditions of a family of named tests. In particular the [comparison of light events](exchange.md#transport-across-at-most-six-rows) can compare two **laws** after seeing the tests. It never needs one fixed pairing that beats all probe sets. There is no contradiction with its lower bound.

The [finite test](check_fixed.py) checks the XOR identity on reciprocal partial tables, including cycles and isolated vertices, on 7,511 partial tables with self defaults. It also checks the two cases of the marking rule on small filled triples with arbitrary changes inside the components. The toy case uses four parity blocks and a reduced threshold, with 144 near and 192 far pairs. The counting and sampling bounds are hand arguments.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds/check_fixed.py
```
