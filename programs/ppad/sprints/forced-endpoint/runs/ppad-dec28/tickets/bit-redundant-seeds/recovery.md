# A limit on worst-case recovery of both maps

[Sampled prediction](sample.md) · [Choices of label](prediction.md) · [Small cuts](check_recovery.py)

The single-edge example in [the sampling argument](sample.md#a-limit-on-predicting-from-uniform-replies-alone) permits a clever choice of just one label. Can the **whole pair of maps** always be determined exactly, on every filling of a specified control, at cost within a constant times the worst cost of one chosen reply? This control gives a negative answer, even with arbitrary adaptive direct bit probes. The distinction between learning the maps and predicting a particular name matters.

## A family of cuts

Fix an integer $h\ge 2$. Use the edges of the complete graph on $h$ points as indices. A cut contains the edges whose ends have different colours in a two-colouring. For a set $U$ of edges let $C(U)$ be the fewest cuts whose union contains $U$. The function is nonnegative, vanishes exactly at the empty set, is monotone under inclusion, and is subadditive under union. The last assertion follows by concatenating covers. For the full edge set $E$,

```math
C(E)=\lceil\log_2 h\rceil.
```

Indeed the string of colours from a cover distinguishes every pair of points. Conversely take the successive bits of distinct binary labels. Each nonempty cut by itself has cost one.

Use [Drucker, arXiv v3, Theorem 1, p. 3](https://arxiv.org/pdf/0808.2662v3#page=3), also [CCC 2009](https://doi.org/10.1109/CCC.2009.33). This is the external premise of the control. The theorem realizes any such integral cost function up to scaling and relative error in deterministic worst-case decision-tree depth for simultaneous evaluation of subsets of Boolean functions. With relative error $1/4$ it gives integers $m,T\gt0$ and total Boolean functions $f_e$ on one common $m$-bit word $x$. If $D(U)$ is the minimum depth needed to return all the values indexed by $U$, then simultaneously

```math
\frac34 T C(U)\le D(U)\le\frac54 T C(U).
```

The same functions are used at every label.

## A legal local pair

Choose the source width $k$ large enough that $2m\lt w$ and $h^2\le k$. Put $x$ in $m$ specified address positions of a single field on one fixed control table of the [actual printing](exchange.md#printed-model-and-witness). Every string is realizable. Use target labels with a leading bit, $h$ colour positions $z_i$ and $`|E|`$ further positions. Use constant zero as the predecessor. The successor has leading one, zeros in the colour positions, and in the position for $`e=\{i,j\}`$ the bit

```math
f_e(x)(z_i\oplus z_j).
```

These are maps of locality at most two for every filling. Besides the source zero, there is just the endpoint consisting of a leading one and all other bits zero. Indeed only the source can have an outgoing mutual edge, and its successor points back.

Given any label, choose the decision tree for the cut defined by its colour positions. Both replies together cost at most $5T/4$ input bits with empty setup. At the other extreme the pair of maps specifies **every** $f_e(x)$ by considering a label whose cut separates the ends of $e$.

Even when given the table prescription and free access to everything outside this field, exact deterministic recovery of both maps has worst cost at least $D(E)$ printed bits. Suppose a tree could do it with fewer. Simulate it on an arbitrary $x$, giving the true values of the corresponding $m$ positions whenever probed. Answer new queries to other address positions in this field by zero and respect all duplicate copies. Use any fixed exterior filling. Since $D(E)\le m$ by reading $x$, fewer than $2m\lt w$ bits are constrained in the field, **including** all of $x$. Every such history extends to a legal print. Hence the simulation computes all of the $f_e$ with fewer than $D(E)$ input probes, a contradiction.

The ratio of recovery cost to the pair evaluation upper bound is therefore at least $`(3/5)\lceil\log_2 h\rceil`$. Conversely the cuts of a cover let one recover every output table with $`\lceil\log_2 h\rceil`$ evaluations in this example. This compares information costs, allowing unlimited computation, nonuniform trees and arbitrary sharing of observations in recovery.

## Limits

The target has a fixed endpoint, immediately known, and gives no two-colour reduction. This example rules out a universal deterministic worst-case simulation of all replies at constant times the cost of one reply. The [prediction argument](prediction.md) only requires a name, allows errors under a specified law and can spend a small constant fraction of $k$ bits directly. All $m$ bits could be cheap on that scale. The outside theorem does not here give $`m=O(T\log h)`$, any average-case bound or an efficient uniform realization. The logarithm in $h$ cannot be replaced by a logarithm in $k$ in the lower bound from this argument.

[check_recovery.py](check_recovery.py) computes the cut cover function for 1,098 small edge sets, checks its three order and cost properties on 1,052,740 pairs, and enumerates 74 small pairs of maps for arbitrary values on the edges. It tests the embedding alone. The theorem of Drucker is used by citation.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds/check_recovery.py
```
