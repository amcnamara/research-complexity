# Costs on the full product

Use [the explicit map](compression.md) with $p=k=40r$ or [the sparse parity map](masks.md) with $p=w=80r$. Here $p$ counts binary Index reads per logical bit. In the first case the players compute the two sides of the reads by local evaluation. In the second case positions are given by the public list. A public read costs at most $2p$ bits by sending all addresses and replies. A label test costs at most $6p$ since it uses at most three logical bits. The output has $`\lceil\log_2 F\rceil`$ bits. All bounds are deterministic, worst case and exact on the full product.

## All fields and the price of signed units

At each gate of (5), partition by its address words on Alice's side, at most $`2^{3p}`$ possibilities. For a fixed choice Bob alone computes the up to three logical values from his input. Split his side by these local values. Keep a rectangle if the error is nonzero, with the gate's label and integer coefficient $`2^i\sigma g_j`$. Empty cells can be discarded. This construction allows arbitrary input dependence among the words within each side. For every input the sum is (5), exactly one as an integer. The underlying logical failure includes an error of $-2$ even when its weight maps to zero in a particular field.

Write $R$ for the infimum of total maximum-entry mass over real labelled rank-one decompositions, and $U$ for the minimum number of signed unit rectangles with repetitions. Reducing the list over any field or expanding it in signed copies, and using (10), gives

```math
 \chi_K\le 8F\,2^{3p},\qquad
 \frac{2^m}{48N^6}\le R\le U\le 8F\,2^{3p}2^m.
\qquad (13)
```

This holds even if $K$ depends on length. The weights have magnitude at most $`2^m`$ and need at most $m+2$ bits each. The rectangle predicates are compact local computations on the given inputs. Their entire list, the binary weights and any public mask list take polynomially many bits. There is no charge proportional to the truth table of a rectangle. In particular $`\log_2 R,\log_2 U=m+O(\log L)`$ while the number of weighted rectangles is polynomial.

## Lower bounds for all protocols

Take any [GKRS directed endpoint protocol](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=19) with vertex set $W$, root $`v_*`$ and maximum local bit cost $q$. For each $v$ run the report there and the two reports at its proposed neighbors. On each of the at most $`2^{3q}`$ transcript rectangles the two mutual pointer checks are fixed. Assign weight

```math
 1[v=v_*]+\deg^-(v)-\deg^+(v).
```

Edges cancel in the total and the root contributes one. A nonroot with nonzero charge is an endpoint. The root has zero charge if it is a proper source with an outgoing edge. Otherwise its label must be legal. Isolates and self-loops satisfy the same calculation. Splitting weight two when necessary yields at most $`2|W|2^{3q}`$ signed units. Combining with (13),

```math
 \log_2|W|+q\ \ge\ \frac{m-\log_2(96N^6)}{3}.
\qquad (14)
```

A public decoder costing $b$ further bits increases the list bound by a factor at most $`2^b`$. Even arbitrary one-sided postprocessing selecting among the given labels costs at most an additional factor $F$ by splitting one side. Private pointers can be made public by sending their names at $`O(\log|W|)`$ extra bits per report. These changes retain a lower bound of $`\Omega(m)`$ on combined cost. This argument does not allow an uncharged joint decoder on two private strings.

Every fixed-label graph must have a set of labels covering the product. If $j$ labels together read $`u\le3j\le D-3`$ logical bits, every assignment there occurs by the projection properties of either map. Partition the formal cube by these bits. On each cell with indicator $I$ some covering failure $a$ has $I=Ia$. Each $I$ has Walsh coefficient mass one. Applying (6) gives

```math
 1\le 2^u\,8N^{2(u+3)}\delta\le 16N^{-N/4}\lt1.
```

Thus every such graph has $`\Omega(N)`$ vertices and costs $`\Omega(\log L)`$ since $`1\le g\le m+2`$. The same cover bound applies to the number of labelled terms over every field.

## Upper bounds and reportability

Use [the gate wiring and complete graph constructions](../ge-lift-allfields/protocols.md) at `2aa4f071a95e742e8a90e30a2b561fbb9d88e469`, including the [collector construction](../ge-lift-acyclic/lines.md) at `018a6d196205662a8ba51484f867a991abc176e5`. They are pointwise in the logical bits. Read any occurrence by the same map, including shared flag ends and every diagnostic label. Let $`w_0=12N(N+1)+N`$ and $`J_0=w_0+F+1`$.

| Protocol | Vertex bound | Local communication |
|---|---|---|
| Directed PPAD | $`6F2^{m-1}+1+3F`$ | $6p$ |
| Parity PPA | $9F+1$ | $6p$ |
| Acyclic SoML | $`2P((J_0+1)w_0+J_0(J_0+1)/2)+2F`$ | $18p$ |

For the first two graphs use six vertices per gate, one port per live position and spares for unmatched ends. In the directed graph, incoming minus outgoing live ports is the signed gate error. Wires pair prefixes and incident edge copies. For each flag in layer $i$, the $`2\cdot2^{i-1}`$ outgoing column ports at the preceding graph pair with $`2^i`$ incoming row ports at graph $i$ when the flag is active. The constant excess is one and receives the root edge. In the parity graph use graph zero alone, pair the two copies of each live right flag and supply the odd left constant from the root. Pairing inside a gate creates a parity exception only on a failure. For both graphs separate triangles opened on validity allow every label to be reported, even an error of even magnitude.

In SoML the second block supplies a one-step partial injection on $`w_0+1`$ positions into $`w_0`$ by the directed wiring with one bridge per column. Each absent successor is valid. A false interval descends to a false child or reports its failed implication. True intervals enter the ordered collector chain, which exits to a false apex or reports the failed negative unit. At most two potential origins per target permit inverse routing. For each of these $2P$ blocks, contract rows of width $`w_0+j`$ for $`j=J_0,\ldots,0`$ by the injection on the first $`w_0+1`$ positions and a shift elsewhere. The bottom row enters the next block by its assigned port or reports. Levels are bounded by $`(N+P+1)(J_0+3)+J_0+2`$. Reserved top positions supply a root with no incoming edge and absorb the extra two vertices per invalid label. For a valid label the extra pair ends in a sink. The level decrease and the check on every undefined successor cover isolates and unreachable sinks. At most three local reports are needed at a vertex. None of these steps needs independence of different calls.

## Physical scale and all lengths

For the two group choices the resulting exact orders are

| Grouping | Total input bits before padding | Directed cost | Parity and acyclic costs |
|---|---|---|---|
| One per layer, two additional | $`\Theta(m^2)`$ | $`\Theta(\sqrt L)`$ | $`\Theta(\log L)`$ |
| One shared group | $`\Theta(m)`$ | $`\Theta(L)`$ | $`\Theta(\log L)`$ |

Indeed (14) and the upper protocols give directed cost between $`m/3-O(\log L)`$ and $`m+O(\log L)`$. With one group the exponent is maximal since exchanging all inputs and choosing a legal label always costs $`O(L+\log F)`$ including vertex names. One may use a separate triangle per answer, opening just the chosen triangle into a path entered from the root.

For equal input lengths $b$ take the largest $r$ with the chosen map's Bob length $`2L/3\le b`$. Ignore unused coordinates on both sides. Before the first instance return a constant legal answer. Consecutive lengths have bounded ratio in each row of the table, so $2b$ and the unpadded $L$ are comparable. A cheaper certificate on the padded product restricts by fixing the pads, and upper bounds extend by ignoring them. Thus the asserted asymptotics hold at all large lengths, with the all-field upper bound at every length.
