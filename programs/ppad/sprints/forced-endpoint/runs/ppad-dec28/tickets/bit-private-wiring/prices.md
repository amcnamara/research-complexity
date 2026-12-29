# How far the signed bounds can see

Use the [same prices](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/rectangles.md) on the [new product](wiring.md). We keep **all** pairs with a common endpoint bit, even those outside the prefix promise. In each bound below the lower test uses only instances with one other endpoint.

## Field-valued completions

For a field $\mathbb F$ minimize rank over matrices agreeing with the prescribed bit on every promised pair. Put $`q=2^n`$. On the new product the minimum $R_{\mathbb F}$ satisfies

```math
 q\le R_{\mathbb F}\le pq+1.
```

Indeed the signed formula for red is

```math
 A(X,Y)=\sum_{\substack{0\le j\le p\\ j\ {\rm odd}}}(E_j-E_{j+1}).
```

Each difference is incoming minus outgoing at $`C_j`$. The sum over **all** $j$ telescopes to one. With a common colour all nonzero summands have indices of that parity, so the displayed sum gives the forced bit. Every variable equality matrix $E_j$ is the sum over $q$ symbols of the rectangle where both parties use the given symbol there. Each index appears at most once. For the lower bound, let position one range over both unrestricted alphabets and force every later comparison unequal with fixed symbols. This fully promised product has bit $`E_1`$, giving a $`q\times q`$ identity submatrix over every field.

For general descriptions, sum $`[S(u)=v][P(v)=u]`$ over ordered opposite-colour pairs, positively into red and negatively out. Same-colour edges cancel in the red degree sum and the source is blue. Thus the universal upper bound is $`2^{2m-1}`$ rank-one terms. Over the reals neither signed formula is required to be Boolean on mixed pairs. Over $`\mathbb F_2`$ it automatically is. No upper bound on minimum **Boolean** completion rank over the reals is inferred from this argument.

## Supported terms

Represent one on the promise by a signed sum of unit rectangle indicators at cost $U$ equal to their number, or by real rank-one terms at cost $R$ equal to the infimum of total entrywise maximum norms. Each term must have a single legal colour on the promised part of its support. A vertex term requires one common nonzero endpoint instead. The following bounds apply to either labelling on the new product.

```math
 q\ \le\ R\ \le\ U\ \le\ (p+1)q^4.
```

For each $j$ partition by both parties' exact symbols at adjacent positions $j$ and $`j+1`$, omitting sentinels. Retain the cells of that partition with a change, signed by $`E_j-E_{j+1}`$. Such a rectangle has common endpoint $`C_j`$ throughout. The sum is one by telescoping. For the lower test on the identity product, no term can meet two different diagonal entries, since its support would then include a blue crossing. Each diagonal must receive total absolute contribution at least one. The lower bound allows signed weights and imposes no conditions on sums at mixed cells.

On the general domain a public vertex $v$ can be tested by transmitting $`S(v),P(v)`$ followed by the two local mutuality bits. Keep only incoming-only and outgoing-only transcripts, signed respectively positive and negative. This gives at most $`(2^m-1)2^{2m+1}`$ unit rectangles after summing over nonzero vertices, since the source contributes minus one to total degree imbalance.

Hence the log of each displayed price is $`\Theta(m)`$ under the [chosen scaling](wiring.md#transfer-and-scale), while exact interactive communication grows as $`\Theta(m\log\log m)`$ on this family. The gain needs a statement about entire transcripts. The signed decompositions alone do not require a protocol to find a contributing term.

## Direct checks of the graph

Run `python3 -B check.py` in this directory with assertions enabled. The test serializes both halves, decodes them, checks that only names vary, and compares all endpoints with the change rule. For width 15 it also enumerates all vertices separately on every pair. At larger widths it exhausts the clock inputs, checks decreasing control dependencies, verifies canonical controls in both directions and tries all four tails per independent payload slot on each possible clock edge. Factorization uses the stated disjoint slot structure.

| $p$ | $n$ | Padding | $m$ | Pairs | Prefix | Other common | Mixed |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 15 | 4 | 4 | 0 | 0 |
| 2 | 2 | 2 | 47 | 256 | 208 | 0 | 48 |
| 3 | 1 | 0 | 139 | 64 | 32 | 0 | 32 |
| 4 | 1 | 3 | 528 | 256 | 80 | 16 | 160 |

The 131,072 raw tail cases at width 15 include all malformed vertices. These checks test the wiring. The communication estimate is asymptotic. The finite clocks and slots also admit generic Lean checks. From the repository root set `work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring"` and use the pinned toolchain.

```sh
(cd lean && for name in Slots Clock
do
  lean -t 0 -j 2 -DwarningAsError=true --root="$work" "$work/$name.lean" || exit 1
done)
```

[Slots](Slots.lean) proves the two-bit truth table, arbitrary aggregation, and both directed payload tests. [Clock](Clock.lean) proves the full padded clock equivalence and simultaneous control uniqueness assuming strict dependency descent. Axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The actual subset recursion, its canonical values, serialization, composition and asymptotic costs remain hand arguments.
