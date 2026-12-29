# Polynomial side length and the price of giving one triangle

Keep [the global unsigned cap and grid promises](counts.md). Suppose the side $S$ of a single box is polynomial in printed length $N$. The number $t$ of boxes across a half may still be exponential. A supplied face can be arbitrary, including one on a detached component of charge zero. The results below use all the printed bits.

## A signed sum equal to the bit

Write $z$ for a box charge. Its perimeter has $`4S`$ unit edges, so its label circuit and the exterior override give $z$ in polynomial time. A nonzero box votes one on the right when $`z\gt0`$, or on the left when $`z\lt0`$. Every nonzero box votes the required bit. Indeed nonzero charges agree in sign within each half, and the totals are $d$ on the right and $`1-d`$ on the left.

The number of charged boxes is at most $F$, and there is at least one. Thus a single charged box is a polynomial-time certificate, with at most $F$ choices, for the correct side and none for the wrong side. Every total language mapping into this promise is in FewP and coFewP.

There is also an exact signed constraint on the two certificate sets. Sum $z$ only over boxes voting one. Then

```math
 \sum_{\text{vote one}} z=\max(d,0)+\min(1-d,0)=[d\gt0],
 \qquad \sum_{\text{all boxes}} |z|=|d|+|1-d|\le F .
 \qquad (1)
```

Use one candidate word per box and rank from one through $`4S`$. A rank through $`|z|`$ contributes the sign of $z$ if its box votes one. Other ranks are inactive. The output is exactly the bit, with polynomial unsigned cost. Mere access to two few-witness predicates need not supply this identity in a relativizing argument.

## The precise graph comparison

For any fixed polynomial caps growing at least as positive powers, this problem with unspecified legal $R$ is many-one equivalent to the [common first bit](../../../../../../CONTROL.md) at locality $12$ with a known polynomial bound on the number of other endpoints. The equivalence works whether or not an arbitrary triangle has to be supplied. Without a supplied triangle the inverse direction uses $`R=0`$. With a supplied triangle it uses $`R=t-1`$. Here is the count audit of the [earlier graph comparison](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md).

1. Give each box a port for each $01$ or $10$ perimeter edge in counterclockwise order. Direct the common edge from its outgoing port to the opposite incoming one. The exterior source enters the single bottom port. In each box match incoming and outgoing by rank, directing these edges from incoming to outgoing. Only excess ports are endpoints, sinks for positive and sources for negative. Use the side of a sink or opposite side of a source as label. Consequently the exact number of answers is $`|d|+|1-d|`$, at most $F$ by (1). This counts every unmatched port in detached components too.
2. Use zero for the source and one code per possible port, thus at most $`1+8t^2S`$ codes. Absent proposals can point to self and unused codes can loop. Test neighbors, compute ranks by scanning one perimeter and implement the labels by direction and half. With $g$ gates and horizontal width $p$ as in [the format](counts.md#from-a-board), $`O(p^2+S(g+p))`$ gates and input bits suffice. The [reviewed trace conversion](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) preserves every other endpoint bijectively, with orientation and bit, using locality at most $12$ and width linear in this last size. All name fields are paid. This direction can ignore the supplied face.
3. Conversely let $E$ be the number of other endpoints of a valid agreeing graph on $`V=2^a`$ vertices. Use the [layout](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#place-a-labelled-graph-on-constant-boxes) with $`S=36,t=2V+2`$. A sink goes in its label half and a nonzero source in the opposite half. Each has its own bottom tile. A mutual edge from $u$ to $v$ goes up the outgoing column of $u$, across row $`u+1`$, then down the incoming column of $v$. Internal vertices join adjacent columns. At crossings the two entrances turn toward adjacent exits, possibly changing the pairing of sources to sinks. The single exterior port feeds the start through a two-box inlet. The local fills give exactly one face for a terminating or starting tile and none in the inlet, turns, crossings, joins or unused tiles. Thus $F=E$ exactly, $`R=0`$ suffices and the right sum is positive exactly for common bit one. This last fact uses that the number of sinks exceeds the number of nonzero sources by one. Finding a tile's row and column owners and testing the incident edges only needs a constant number of evaluations of the graph circuits. At fixed locality the printed size is $`O(a\log(a+2))`$.
4. To supply a face, take two copies and one reversal. Connect the reversed zero to the second forward zero, leaving the first zero distinguished. The other answers now consist of three copies of each original, one with reversed sign. With the original label on each copy the layout's right sum becomes $`3d_0-1`$ for original sum $`d_0`$. Both halves are charged and the threshold is unchanged. As in the [fixed-pair construction](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#what-changes-when-a-face-must-be-supplied), in the spare bottom right tile of column $`t+2`$ set the diagonal vertices at offsets $`(16,16),(17,17)`$ to $0,1$. This adds two opposite signs without changing any charge. Supply the lower face. Now $`F=3E+2`$ and $`R=t-1`$ ensures coverage. Width changes only by a constant number of bits before layout.

These steps use the cited tile incidence argument and trace bijection. No review of one of those steps is a review of the present conclusion. To meet a particular cap pad gate lists with unused gates. On the local graph side extend both maps with constant zeros, keeping old bits first. Both ends of any mutual edge then have zero padding, so the answer count is unchanged. All padding lengths can be computed from the source bounds.

## Radius and the first small constants

* If $`S(R+1)`$ is polynomial and a face is supplied, take the rectangle of boxes at distance at most $R$ clipped to that half. Coverage gives a charged box there and agreement gives a nonzero rectangle sum with the half sign. Read at most $`4S(2R+1)`$ perimeter labels and vote. This is the [clipped perimeter argument](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#an-observable-valid-on-every-component). At polynomial $W$ even the whole seam can be read without a witness.
* At polynomial $S$ with a supplied face, $`F\le3`$ suffices for polynomial time at **every** radius. Read just the supplied box perimeter. Vote if its charge is nonzero. Otherwise the box consumes at least two faces. Coverage forces the one remaining face to be in that half, and total charge one forces the answer to be that side. This deduction uses only the upper bound.
* The global $F$ is odd because total charge is one. The next possibility is five. Step 4 reaches exactly five from a graph with just one other endpoint. Without a supplied face step 3 already works at one full face. Below we show that the corresponding distinctions are sharp relative to an oracle.

### What three faces allow on a long side

For **any** side with $`F\le3`$, every positive face is in the answer half. Otherwise a positive face would be in a half of strictly negative charge by coverage and agreement. This needs at least two negative faces there and at least two positives in the other half. Even without a supplied face this gives at most two positive certificates for the correct bit and none for the opposite bit. With a supplied face, total languages mapping here lie in UP and coUP. If the given sign is positive, use its side deterministically. If it is negative, total charge forces exactly two positives. Their unique sorted pair certifies the answer with no ambiguity. These verifiers require no scan of a box.

There is a contrasting reduction even at $`R=0`$ when $S$ may be exponential. Start with the first-bit graph having exactly one nonzero endpoint, necessarily a sink. Make two disjoint forward copies. Keep the first zero distinguished. Give the second zero label one so that as a source it will lie on the left. Preserve both sink labels. No change to the forced-bit problem's label convention is assumed here. The layout accepts an explicit vertex label for placing the endpoints.

For $`V=2^a`$ original vertices, pad the two copies to $`8V`$ vertices by unused loops. Use the layout at fine side $36$ with $`t_f=16V+2`$. All answers occur in row zero. The second zero, vertex $V$, has its outgoing tile at column $`2V+1`$. Its north exit gives a fixed negative upper face in cell $`(36(2V+1)+17,35)`$. Indeed the two top labels are $0,1$ from left to right and its interior label is $2$. Both sinks have numbers below $`2V`$ and their incoming columns have offsets at most $`4V`$ from the start of their respective halves, by the layout's $`2v+s(t_f+2)`$ rule for half $s$. Keep every label, exterior vertex and cell in place. Print **coarser** boxes with $`t=2`$ and $`S=36(t_f/2)`$. This leaves $W$ unchanged and places all three faces in the first bottom box of their respective halves.

If the sink bit is zero, the three faces are all on the left with charge one. If the bit is one, the left charge is minus one and the right charge two. This proves agreement, coverage and the threshold, and supplies the same negative face in either case. The change to the header preserves polynomial print length. In particular the positive-witness observation alone cannot replace an arbitrary witness by a positive one at known polynomial cost. At five faces a [prior two-pair construction](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#a-sparse-change-along-the-seam) at radius zero already encodes zero versus one accepting word, with one face in the empty case and five in the active case. We use only its unsigned count here.

## Relative gaps on the small side

For this section only, allow explicit membership gates in the **label circuit**, paying for all address wires. The deciding machine or reduction has access to the same oracle. No oracle gate is being assigned constant locality. On the graph side below the layouts use variable-fan-in oracle accesses to build the label circuit directly, without any locality compilation. We give two obstructions surrounding the upper bound from (1).

### A polynomial number of witnesses on either side need not suffice

Consider two disjoint universes of $`M=4^n`$ addresses each. Between one and $n$ are marked, all in one universe. The output is its index $`c\in\{0,1\}`$. For any reduction to polynomial side with the global cap, form the signed sum $g$ from (1), using $`\mathrm{poly}(n)`$ queries per candidate. Run with polynomial clocks and give invalid prints zero weight. The sum has an integer value $a$ even on the all-empty input, where the reduction has no obligation. Neither the number nor signs of active terms at that input need any bound beyond finiteness.

For one of the two universes $`|a-c|\ge1`$. Restrict marks to that universe, with the other empty. On any $n$-set $A$ there, the [signed test](weights.md#a-single-signed-test-on-each-restriction) gives

```math
 T_A g=2^n a+(1-2^n)c.
```

Its magnitude is at least $`2^n-1`$. By the transcript bound (3) there, some $n$-mark input needs at least $`2^n-1`$ active terms for large $n$, using the same integrality argument. Only the largest layer has been charged. This contradicts the face cap. For the exact signed sum problem alone this cost is sharp by inclusion-exclusion on nonempty subsets of the marks in universe one.

As in the [oracle construction](weights.md#consequence-for-the-named-class), give these blocks addresses $`10\,1^n0cx`$, $`|x|=2n`$. Choose one default mark on every unused block, in universe zero. At each stage challenge a clocked reduction on a fresh block, imposing the promised nonempty condition on its final filling. The resulting tally language is in both relativized FewP and coFewP by guessing a mark of the indicated colour. On non-unary inputs use the deterministic complement convention. The fictitious empty calculation does not alter the oracle promise. Thus (1) rules out a relativizing many-one characterization by that intersection, even without a supplied face.

### How a forced path separates the two witness regimes

Reserve independent blocks with prefix $110$ for partial injections on $`2^a`$ vertices, each a single simple path starting at zero, with unused vertices isolated. Ask for the high bit of the last vertex on input $`1^a`$. Use $`a\ge2`$ and reject other strings. A block encodes the two incident neighbors with presence flags per vertex. Use length-delimited fields for $a$, the vertex and a bit index. Each word is available by polynomially many bit queries.

A deterministic procedure with polynomially many queries cannot decide this relative to all such blocks. Even if each query exposes an entire word, start with a path prefix containing zero. When its current last vertex is queried, extend to a fresh unqueried vertex, then answer consistently. Freeze all vertices queried outside the path as isolates. Earlier answers do not change. After polynomially many queries the last vertex is unqueried. Extend once more to either of two still unused vertices of opposite high bits and stop there. Both completions preserve all replies. Choose the one falsifying the procedure. Use fresh lengths for successive clocked procedures, fixing other new blocks met by each stage to default paths.

The path has one other endpoint. The local layout needs only a constant number of neighbor words per vertex label. Its printed list with oracle gates is polynomial in $a$ and constructible from $`1^a`$ without finding the terminus. This gives a tally language outside relativized P reducing to each of the following versions.

| Side and radius | Supplied face | Actual number |
|---|---|---:|
| $`S=36,R=0`$ | None | $1$ |
| $`S=36,R=t-1`$ | Fixed lower face of a neutral pair | $5$ |
| $`t=2,R=0`$, exponential side | Fixed negative face | $3$ |

Thus even the first possible count beyond three changes the polynomial-side conclusion with a supplied face in this model. For a succinct side a supplied face at $F=1$ itself gives the answer, and three already suffices for the relative obstruction. The [scaling map](scale.md) can make the side literally exponential in the printed bit length while retaining the same three faces.

### Strict inclusions with one oracle

Use blocks with prefix $111$ for one more tally language. On $`1^n`$ take $`2^n`$ possible addresses of which at most one is present. Ask if one is present. This is in relativized UP, so reduces to the signed comparison. It reduces even to the [previous fixed-face example](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#a-sparse-change-along-the-seam) with at most five faces. Against each clocked NP verifier for absence, use a fresh length. If there is no accepting path when all positions are empty, keep them empty. Otherwise preserve one accepting path by marking one address outside its polynomial query set. The verifier fails in either case. In particular at five faces the large-side problem can already escape the two-sided certificate upper bound at three, relative to this oracle.

Interleave the four stage constructions, including the [parity blocks with prefix zero](weights.md#consequence-for-the-named-class). Give every block an unambiguous prefix, unary length field and fixed remaining field widths depending on that length. At every stage fix all other newly reachable blocks to legal defaults, recording the whole block even if just a prefix of its addresses was reachable. Take the next challenge at a larger length than all commitments, and use defaults also on unassigned blocks.

Write $`\mathcal S`$ for the total languages mapping many-one into polynomial-side boards and $`\mathcal C`$ for those comparing two polynomially bounded counts. Thus there is a **single** oracle with the strict inclusions

```math
 \mathrm P\ \subsetneq\ \mathcal S
 \ \subsetneq\ (\mathrm{FewP}\cap\mathrm{coFewP})
 \ \subsetneq\ \mathcal C
 \ \subsetneq\ \mathrm{Few}.
```

In this display all classes and reductions use the oracle, and the boards have the polynomial face cap and unrestricted legal radius. The graph for the first strict inclusion is used directly in the layout. For the inclusion of P, two constant boards with different decisions and known faces suffice. The other inclusions follow from (1), the one-sided count test and [radix coding](counts.md#relation-to-few-and-fewp). The printed comparison reductions also relativize. A polynomial-time oracle predicate can be unrolled using gates for all possible query lengths at a step, selecting the actual length. This gives the same chain for either choice of supplying a triangle. The claim is separate from any unrelativized class separation.

### Finite controls

[small_check.py](small_check.py) enumerates abstract signed multisets on four boxes with at most five full faces. It also tests all simple paths starting at zero on four vertices in the three layouts. It checks the signed tile states and the fixed negative face using the [pinned routing fixture](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py), then recomputes charges under the coarser grouping. The calculation uses the earlier local fill checks. These are additional finite controls, without independent review credit.
