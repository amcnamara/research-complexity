# How many bounded-depth answers can be read together?

**UNIFORM · [uniform obligation](../../../../../../OBLIGATIONS.md) · candidate.** Fix locality two. At every sufficiently large vertex width, work at the one full printed length $N$ specified below. Fix depth $`d\ge 1`$ and size exponent $`a\gt 0`$. Each of $r$ Boolean tests is an arbitrary unbounded-fan-in AND, OR, NOT circuit of depth at most $d$ and size at most $`N^a`$. Count AND and OR levels. Complements and constants are available freely. Count physical gates with unrestricted fan-out. The same lower bound holds if wires are counted too.

There is a positive $`c_{d,a}`$ such that for

```math
r\le c_{d,a}\frac{N}{(\log_2 N)^{d-1}}
```

**one red and one blue promised description, differing in just one wiring bit, agree on every test**. The menu is chosen before the pair. All tests see all printed bits. The decoder can use any function of the $r$ replies. The order of growth is tight on the subcube used here. On the full domain the known ceiling from simply sending all literals is $N$. No claim of matching upper bounds on the full domain is intended.

## The one-length family

Use the [MASS wiring projection](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/result.md#a-wiring-projection-at-the-same-locality) at `77d71c52ed51a82868366351b5d57d7dd562aa7a`. [LIFT's circuit-value restriction](https://github.com/amcnamara/research-complexity/blob/bf83ddb678e4ce55817a87b726d15f15668105c5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/projection.md#pullback-and-a-matching-family) gives another packing. My initial estimate allowed only one free bit per constant-size group of coordinates. The published wiring projections instead expose an entire address. This removes a logarithmic loss.

Take $m$ vertex bits and the largest power $`U=2^q`$ with $`9U+3\le m`$. Put $h=U$ and $T=U+1+2h$. Print the $m$ successor and $m$ predecessor records in order, each with two distinct zero-based binary names in argument order, fixed dummy names where needed, and a four-bit table. Thus

```math
w=\lceil\log_2 m\rceil,\qquad N=2m(2w+4),\qquad B=hq=\Theta(N).
```

Adding a fixed width header does not change the argument. Each of the $h$ addresses is an independent $q$-bit word. The resulting map $`X:\{0,1\}^B\to\{0,1\}^N`$ fixes all other bits, and each variable occupies one position. In particular, no auxiliary bit carrying the answer is supplied.

For clarity, here is why the projection suffices for the [exact convention](../../../../../../CONTROL.md). Use $T$ cells $`(p_i,z_i,t_i)`$ indexed from zero, with the final $z$ first in the vertex and $`z_0,\ldots,z_{U-1}`$ at names $`U,\ldots,2U-1`$. Give every spare coordinate constant-zero outputs in both maps. For each cell let $`(p,z,t)`$ be the preceding cell, with left boundary $`(1,0,0)`$. Write $c(i)$ for the parity of the $q$ low bits of $i$. The four kinds of successor cells are

| Cell | Output |
|---|---|
| $`0\le i\lt U`$ | $`(p,p\land c(i),0)`$ |
| $i=U$ | $`(p,0,0)`$ |
| $`i=U+1+2j`$ | $`(p,z,p\land z_{a_j})`$ |
| $`i=U+2+2j`$ | $`(p,z\oplus t,0)`$ |

In the last two rows $`0\le j\lt h`$. Only the names $`U+a_j`$ vary, with the low $q$ bits copied unchanged. The predecessor retains each cell if its next progress bit is one and zeros it otherwise, always clearing the last cell. Every output therefore has at most two inputs.

For a mutual edge with tail $v$, the identity $`P(S(v))=v`$ forces the last cell and spare bits zero. For every earlier cell the retention bit is precisely its own input progress bit. Inactive cells vanish, and an active cell forces the preceding progress bit to be one. Hence any tail is a proper active prefix whose data are fixed in order, since the addressed cells are earlier. Conversely, the successor adds one cell to such a prefix and leaves all later cells zero. The predecessor removes the added cell. These edges give exactly one path from zero, with $`P(0)=0`$ and a nonzero first successor. The remaining vertices are isolated. The only other endpoint has colour

```math
\bigoplus_{j=0}^{h-1}c(a_j)=\mathrm{PARITY}_B(x).
```

This uses both promise sides, with every mixed answer free.

## Static menus with arbitrary postprocessing

For test $j$ substitute $X$ in its printed input, obtaining $`f_j`$ on $B$ bits at no increase in size or depth. For uniform $x$ and a uniformly chosen position $i$, write $`x^{(i)}`$ for the one-bit flip and let

```math
I(f_j)=\sum_{i=1}^{B}\Pr_x[f_j(x)\ne f_j(x^{(i)})],\qquad\space
W=\sum_{j=1}^{r}I(f_j).
```

At most $`2^B W`$ of the $`B2^B`$ oriented edges change a profile coordinate, by counting them with multiplicity. Every other edge is the required collision. In fact if the decoder makes an error on fraction $e$ of the cube, every uncut edge has an erroneous endpoint, so

```math
1\le W/B+2e .
```

The two endpoints of a uniform oriented edge are each uniform. No complexity or regularity of the decoder enters this inequality. In particular, it applies to a lookup table with $`2^r`$ independent entries fixed at this length. Extra data varying with the example would have to be charged as additional outputs. The predicates need not be independent and may share all their gates.

Use [Boppana, Information Processing Letters 63 (1997), average sensitivity bound](https://doi.org/10.1016/S0020-0190(97)00131-2). An unbounded-fan-in circuit of depth $d$ of size $s$ has average sensitivity at most $`C_d(\log_2(2+s))^{d-1}`$. Input gates or extra complemented copies can be included by taking $`s=O(N+N^a)`$. Pushing negations down using both polarities at most doubles the AND and OR count. For depth one the bound is one directly, since a nonconstant gate on $k$ distinct literals with no opposite pair has influence sum $`k2^{1-k}\le 1`$.

Consequently $`W\le C_{d,a}r(\log_2 N)^{d-1}`$. Take $`c_{d,a}`$ small enough to have $`W\le B/2`$. At least half the edges then work and even the best decoder errs on at least a quarter of the cube. More generally the individual influence budgets can be added for tests of different sizes and depths. This proof uses the published sensitivity bound as an established input. The edge count itself is elementary.

## Where the order stops

For depth one exactly $B$ outputs are necessary and sufficient on the image. Read the $B$ literals and XOR them in the decoder. For $`d\ge 2`$ let $`b=\lfloor\delta\log_2 N\rfloor`$ with sufficiently small fixed $`\delta=\delta(d,a)\gt 0`$. Split the $B$ printed positions into groups of $`b^{d-1}`$, using zero padding in the last. One test per group returns its parity. The decoder XORs the replies.

To check the size, parity and its complement on $b$ bits have both DNF and CNF of depth two, with at most $`2^b`$ terms or clauses each. At depth $`u+1`$ take $b$ blocks of width $`b^{u-1}`$. To build a DNF at the top, substitute depth-$`u`$ forms with AND roots for the signed block literals and flatten those ANDs into the terms. For the dual construction substitute OR roots and flatten into clauses. Thus the new depth is only $`u+1`$. Even duplicating everything and charging wires, the size at depth $d$ is bounded by $`(8b2^b)^{d-1}`$ for $`b\ge 2`$ by this recurrence. Taking $`\delta\lt a/(2d)`$ suffices eventually. This proves the image threshold

```math
r_{\min}=\Theta_{d,a}\left(\frac{N}{(\log_2 N)^{d-1}}\right).
```

The XOR decoder even has a linear-size binary-gate circuit in $r$. One unbounded parity gate on the entire print defeats **every** one-bit-flip witness at $r=1$, regardless of the graph, because its value changes on every such edge. On this particular cube it also separates the colours exactly after the decoder removes the fixed bits' parity. Thus even allowing pairs at larger distance does not rescue this image. A single ordinary test with logarithmically growing depth can also combine the visible bits by a binary XOR tree. Neither observation yields a full-promise separator.

## Quantifiers and verification

For **each** fixed $`d,a`$ the bound holds for every sufficiently large $m$ and **every** menu at that length. The pair may depend on the entire menu. A polynomial-size *family* is allowed unrelated wiring and constants at different lengths. In particular any length advice hardwired into tests or decoder is covered as long as the tests still meet their size and depth limits. An input-dependent choice with uncharged access to the print is a different resource. The [adaptive argument](matching.md) covers choices based on earlier paid answers.

Across **all** fixed depths and exponents, the exact eventual collision condition on this cube is $`r(N)=o(N/(\log N)^k)`$ for every fixed integer $`k\ge 0`$, along the printed lengths. Sufficiency follows for each depth separately. If it fails for some $k$, the budget is at least a positive constant times $`N/(\log N)^k`$ infinitely often. Increase depth to $`k+2`$ and the block construction fits there for all sufficiently large such lengths. Thus a growing list of circuits indexed by all codes through $s$ bits is covered when $`2^{s+1}-1`$ fits the menu bound **and** every code realizes one allowed test. This counts outputs, independent of circuit description length. A short program with an arbitrary polynomial clock need not have a bounded-depth implementation. The [earlier uniform criterion](https://github.com/amcnamara/research-complexity/blob/639125b80b039893ca59c33ab1ceb731bb489116/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-machine/pairs.md) still requires collisions against all clocked programs for every fixed code and exponent budget at one locality.

[Edges.lean](Edges.lean) checks the finite union bound, collision, and decoder inequality for an arbitrary edge reversal with the stated change of label. Run `bash programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-menu/replay.sh` from the root with the adjacent math checkout. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for those declarations. Machine models, the graph instantiation, analytic sensitivity estimate and size recurrence are outside this check. The imported construction has its own [formal coverage](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/Wiring.lean). See [comparison and checks](comparison.md) for the closest compression results, the additional formal coverage and the regression on the printed bits. No independent review or priority claim is attached.
