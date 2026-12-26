# The same width for the graph, the prefix strip and K3

**Confirmed.** At each sufficiently large ambient length $n$, for every width that fits in the central third, the four requirements in [lift.md, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/e5c53f63be1f7f5987bc9d8f6e6f4d0944030488/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md) are equivalent with one fixed polynomial overhead. The graph order, threshold, seed parameters, number of ignored inputs and width all stay fixed in each conversion. The conclusion concerns nonuniform size only. It requires no ordinary circuit upper bound.

The parent is `sim-band-exterior` at `e5c53f63be1f7f5987bc9d8f6e6f4d0944030488` on main. I verified the 20 default manifest hashes with `git show`. This verdict covers the four requirements and their actual dependencies. It excludes the selector in (8), lower bounds, ranking applications and later extensions.

**Prior exposure.** I had checked related restrictions, bands, padding, positive thresholds and size transfers through `sim-check-counts`. In particular I knew earlier record placements and sorting arguments. I may have encountered related statements or hints in program reading or searches. I had not deliberately checked this exact four-way equivalence. The recorded test and exposure preceded disclosure and deferred reading. I tested the extreme branch weights, a full central window, singleton widths, start zero and upper truncation. I also tried isolating a single seed, where an unjustified positive decision circuit or a change in graph order would defeat the transfer.

## Fixed data and quantifiers

I checked [Kardeş v1, pp. 4 and 6–7, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=6) and the [pinned model](https://github.com/amcnamara/research-complexity/blob/e5c53f63be1f7f5987bc9d8f6e6f4d0944030488/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/cylinder.md#fixed-inputs-and-cuts). Use binary logarithms and set $`\varepsilon=1`$. The dimensions are

```math
\begin{aligned}
L&=\log_2 n,\qquad m=\min\{p\text{ prime}:p\ge L^2(\log_2 L)^3\},\\[0pt]
v&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom v2,\quad B=\lceil v/2\rceil,\quad
j=\lfloor\log_2(Q/m)\rfloor,\\[0pt]
b&=m(2^j-1),\qquad D=n-Q-2b .
\end{aligned}
```

HC is the indicator of a clique of order $B$ in a graph on the $v$ labelled vertices, with one bit per unordered pair. K3 is majority of HC and two independent copies of $`T_{j-1}`$. Here $`T_0`$ is the specified seed and $`T_{i+1}`$ takes a majority of two disjoint copies of $`T_i`$ and a fresh seed. Thus each branch uses $b$ bits. The $D$ ignored bits still contribute to every total weight. Applying [Bertrand's postulate](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/NumberTheory/Bertrand.lean#L207-L212) at the ceiling of the real cutoff gives $`m\le 2\lceil L^2(\log_2 L)^3\rceil`$. Since $`Q=\Theta(n)`$, we have $`j\ge1`$ eventually.

Write $`\ell=\lceil n/3\rceil`$, $`H=\lfloor2n/3\rfloor`$, $`1\le g\le H-\ell+1`$ and $`d=g-1`$. A band on $r$ bits at start $`0\le a\le r`$ consists of weights $`a,\ldots,\min(r,a+d)`$. The four requirements are

1. One positive circuit $`R(G,z)`$ at some $`Q\le P\le P+d\le D`$, exact for HC on $`z=z_t=1^t0^{D-t}`$ for $`0\le t\le D`$ when $`P\le |G|+t\le P+d`$.
2. A positive HC answer for each start on $Q$ bits.
3. A positive K3 answer for each start on $n$ bits.
4. A positive K3 answer for one full band with $`\ell\le a\le a+d\le H`$.

Each answer is a single circuit for all words of its promised band. Circuits may vary by start. Off the promise, correctness is unrestricted. Positive gates are binary AND and OR with unrestricted depth. Each gate counts once, with constants, wires, fan-out and sharing free.

## Central restriction and the native guards

Requirement 3 supplies 4 by taking the start $`\ell`$. Given 4 at start $A$, fix one branch low and the other high. All zeros and all ones suffice, since the seed takes both values as checked below. The resulting K3 label is exactly HC. Only the disagreement is needed. No separation from other pinned inputs is required.

Let $c$ be the sum of the two branch weights. I allowed the entire range $`0\le c\le 2b`$ in the arithmetic. Since $`m2^j\le Q`$ and $`16Q\le n`$, we have

```math
c+Q\le 2b+Q\le 3Q\le\ell,\qquad
H\le n-3Q\le D .
```

Thus $`P=A-c`$ satisfies $`Q\le P`$ and $`P+d\le D`$. For **each** graph of weight $k$ the entire interval $`[P-k,P+d-k]`$ lies in $`[0,D]`$. Restriction to the ignored prefix chain gives 1 without new gates. This covers either extremal start of a central band, even at maximal width.

From 1, fixing $`z=z_{P-a}`$ gives 2. Indeed $`0\le P-a\le D`$ and at graph weight $`a\le k\le\min(Q,a+d)`$ the total is $`P+(k-a)`$. The offset depends only on the start. There is no decreasing wire depending on a graph weight.

Conversely let $`R_i`$ be the circuits from 2, each of size at most $T$. At any legal $P$, combine them by (6),

```math
\bigvee_{i=0}^Q\left([|G|\ge i]\wedge[|z|\ge P-i]\wedge R_i(G)\right).
```

At $`k=|G|`$ and $`t=|z|`$ in the strip, $`i=k`$ passes both guards. Every passing index satisfies $`i\le k\le P+d-t\le i+d`$. This justifies all live answers including $`i=0`$ and the truncated native bands, even if $`g\gt Q+1`$. It works for arbitrary ignored words of weight $t$. Computing all thresholds of $r$ binary inputs by the prefix recurrence costs at most $`r(r+1)`$ gates, using two gates per feasible positive threshold in each prefix. Hence 2 gives 1 at cost at most

```math
(Q+1)T+Q(Q+1)+D(D+1)+3(Q+1)-1 .
```

The remaining direction is 1 to 3. It must pay for both branches without evaluating their answers first.

## Paying for the actual seed

For the fixed seed write $`c_0,k_0`$ for the paper's two integer parameters, with $`1\lt c_0\lt k_0\lt m`$ eventually. On coordinates indexed by $`\mathbb F_m`$ a certificate specifies a polynomial of degree below $`c_0`$. At points $`1,\ldots,k_0`$ it must have at least $`\lceil k_0/2\rceil`$ distinct images, all present in the input. The same fixed parameters are used in every occurrence. This property is increasing, fails on zeros, and holds on ones by the identity polynomial.

Here is an explicit allowance for the **verification relation**. Use $m$ flags per coefficient, with exactly one set. Check validity by an OR for existence and pairwise exclusions. At every fixed evaluation point multiplication by that nonzero field element permutes value flags. An addition takes at most $`2m^2`$ gates, one AND for each input pair and ORs into the respective sum flags. The successive multiply-add evaluations use at most $`m^2`$ additions in total. For each possible field value form one flag for being attained at some point. Count these flags by thresholds, and require every attained value present. This counts distinct images even with repetitions. Invalid coefficients are rejected.

For large $m$, fewer than $`20m^4`$ binary or unary gates per seed suffice. The additions use at most $`2m^4`$, coefficient checks cost at most $`4m^3`$, and image unions, thresholding, presence tests and final conjunction fit $`10m^2`$. The relation may use negations. Its gates specify records of constant size. None of the verification gates is run on the data by the positive circuit.

For a piece of $s$ seeds, assign separate certificates. Their verified bits never exceed their true bits and one joint choice attains all true bits at once, including zero for every false seed. The remaining majority computation is increasing, so the output admits an accepting certificate exactly when the piece is true. This also handles an isolated single seed. This is where the proof needs the specific seed.

## Record placement without repeated variable edges

For data $x$ of a piece, allow records to select a subword $`y\le x`$ and existential bits. Use one independent part per data or existential bit with two choices each. Constants have fixed records. A gate part has a record for each consistent assignment of its input wires and resulting output, at most four choices. If a wire is repeated, discard internally conflicting assignments. An extra singleton requests a high output. Connect records in distinct parts exactly when their partial wire assignments agree.

Add a singleton anchor as one more part. Its edges are constant one except for the edge to the value-one record of each data input $i$. That edge is labelled $`x_i`$. Even an unused data bit occurs exactly once. No existential bit is a graph variable.

The selected records of a transversal glue to a single valuation since any two records specifying a wire agree. In gate order the valuation is the actual evaluation on the selected subword and certificate. The anchor forces $`y\le x`$, so an accepting transversal implies a true piece by monotonicity. Conversely a true piece permits $`y=x`$ with accepting certificates, giving mutually consistent records. A Boolean output requested directly from a data bit or a constant is covered by the singleton request as well.

Let the core have $p$ parts on $U$ vertices, including the anchor. We can take $`W=256m^4`$ with $`U\le Ws`$. For example, per seed allow two records apiece for $m$ data and at most $`m^2`$ certificate bits, four per verifier gate, four per gate of one four-gate majority, and four singleton records for constants, anchor and output. There are at most $s$ internal majorities in the piece.

When $`U\le v/4`$, give the core $`B-p`$ new singleton parts, all joined to each other and every core vertex. Isolate the remaining $`v-U-(B-p)`$ vertices. Both counts are nonnegative because $`2\le p\le U\le v/4`$ and $`B=\lceil v/2\rceil`$. A clique of size $B$ uses no isolate and takes exactly one vertex from every part. Consequently the placed graph $`G_x`$ satisfies

```math
\mathrm{HC}_v(G_x)=\text{piece}(x),\qquad |G_x|=C+|x|,\qquad C+|x|\le Q .
```

Here $C$ counts its fixed one edges. Graph construction is wiring constants and distinct data bits into exactly $Q$ inputs. It charges no positive gates. The identity placement for the native graph has $`C=0`$.

## An explicit count for (7)

A recursive subtree of height $h$ contains $`s=2^{h+1}-1`$ seeds. Take the largest $h$ with $`4Ws\le v`$. A single seed fits eventually since $W$ is polylogarithmic. A full branch is eventually too large for this test, since $`2^j\gt Q/(2m)`$ and $`Q=\Theta(n)`$. Thus $`0\le h\lt j-1`$ and $`v\lt4W(2s+1)`$.

There are $`u=2^{j-1-h}`$ bottom subtrees per branch. The $`u-1`$ vertices above this cut contribute one fresh seed each, used as a separate piece. As a check, $`us+u-1=2^j-1`$. Counting the graph once gives $`b_*=4u-1`$ pieces. In particular

```math
\begin{aligned}
muv &\lt 8Wmu(s+1)=8Wm2^j\le8WQ,\\[0pt]
b_*mv &\lt 32WQ,\\[0pt]
b_* &= O\!\left(1+\frac{nW}{mv}\right)
     = O\!\left(\sqrt n\,\mathrm{polylog}(n)\right).
\end{aligned}
```

Exactly $`2u-1`$ majority gates of fan-in three remain, including the root. Each uses four binary positive gates via $`(x\wedge y)\vee((x\vee y)\wedge z)`$. The pieces cover disjoint nonempty blocks of the active inputs, so $`b_*\le n`$ also holds.

## Lifting a single prefix circuit

Use the circuit from 1, of size $S$. Fix any K3 start $a$ and any piece of data weight $k$. Write $t$ for the weight of **all other raw inputs**, including all ignored bits. Feed the graph placement and a prefix of length

```math
h'=\min\{D,\max\{0,t+P-a-C\}\}.
```

For $`1\le i\le D`$ the prefix bit is $`[t\ge a+C+i-P]`$. All subtractions occur in fixed indices. Use constants for thresholds outside the input range. At any promised weight, $`a\le k+t\le a+d`$, the untruncated length satisfies

```math
0\le P-(C+k)\le t+P-a-C\le P+d-(C+k)\le D .
```

Hence the total presented to this copy of $R$ is $`P+(k+t-a)`$. It lies in the strip, even at start zero, at the last weight and after upper truncation. Every copy sees a genuine prefix regardless of the ignored input pattern. All copies read raw bits and fixed wires, so no piece depends on another piece's computed value. The remaining majorities give 3.

**Independent check of the offset.** Starting from 2 instead, for this placed graph and each $`0\le i\le Q`$, enable $`R_i(G_x)`$ when

```math
[C+k\ge i]\ \wedge\ [t\ge a+C-i].
```

Take the OR of the enabled answers. The index $`i=C+k`$ is enabled because $`k+t\ge a`$. Every enabled index satisfies $`C+k\le a+d+C-t\le i+d`$. Thus all live answers are valid, regardless of errors outside their own bands. In the composed prefix construction these guards agree on the band with those of (6) since $`h'\ge P-i`$ there exactly when $`t\ge a+C-i`$. This independently checks the sign of the constant-edge correction, including $`P=i`$. All thresholds use positive inputs.

**Gate account.** For a piece, sort all raw input bits outside it using a [Batcher bitonic network, Figure 6 and Appendix B](https://doi.org/10.1145/1468075.1468121). Pad by zeros to $`M=2^r`$ positions. Sort halves in opposite orders. In the resulting circular order the ones are consecutive. If there are at most $`M/2`$ ones, opposite pairs have at most one each. The minima are zero and the maxima retain a circular interval of ones. Otherwise apply the same observation to the zeros, making all maxima one. Recursively merging the halves therefore works. Each round of opposite comparisons costs $M$ binary gates, one OR and one AND per pair. A merge costs $`Mr`$ and a full sort $`Mr(r+1)/2`$. Empty lists need only constants.

The descending bits give all needed thresholds for this piece across all starts, since starts only change wire indices. For example, pad each list to $`M=2^{\lceil\log_2 n\rceil}`$ and use $`r=\log_2 M`$. The total cost of a bank of answers for **every** K3 start from 1 is at most

```math
b_* Mr(r+1)/2+(n+1)\big(b_* S+4(2u-1)\big).
```

For one start replace $`n+1`$ by one. The first term is $`O(b_* n\log^2(n+2))`$. Even without sharing the sorts between starts the cost is polynomial. If the largest supplied size in any of the four requirements is $T$, the route through 1 costs at most $`O(nT+n^2)`$ for $R$. By $`b_*\le n`$, a common overall bound $`O(n^3(T+n))`$ covers every conversion, including all target starts together. There is no exponent depending on $g$ or on the recursive height.

## Verification

The [independent checks](widths.py) use bit vectors to test many words at once. The threshold networks use only binary comparisons implemented as AND and OR. Equality masks and complements in assertions belong to the test harness. The tests compare sets of enabled indices, so they need no assumption on the answers away from the native bands.

| Test | Coverage | Passed |
| --- | --- | ---: |
| Sorted thresholds | All words and equality layers for lengths zero through 16 | 2,097,153 word and layer pairs |
| Native restriction | All legal test positions and widths for the small strip cases | 6,888 pins |
| Native guards | All graph and padding patterns for $`1\le Q\le5`$ and $`Q\le D\le\min(12,16-Q)`$ | 6,370,272 in-strip cases |
| Central restriction | Every central start, fitting width and branch weight in six scaled layouts | 258 placements |
| Shift versus direct guards | All words in every band, every legal position, piece size and fixed offset in those layouts | 63,466,216 in-band cases |
| Large dimensions | Extremal positions and weights at four actual parameter sizes | 260 pins and 6,000 shifts |

The scaled triples $`(n,Q,b)`$ are $`(9,1,1),(12,2,1),(13,2,1),(14,2,1),(15,3,1),(16,3,1)`$. They test the arithmetic abstractly. For each piece size from one to $Q$ the varying bits occupy the first positions without loss for the weight tests. The code checks the comparator cost in all 10,907 sorting networks, counting each call separately even where wires could be shared. It also computes the prescribed dimensions at the following lengths by integer arithmetic, using $`W=256m^4`$.

| $`\log_2 n`$ | Least prime $m$ | Parity of $v$ | $j$ | Cut height $h$ |
| ---: | ---: | --- | ---: | ---: |
| 512 | 191102981 | Even | 480 | 133 |
| 1024 | 1048576019 | Even | 990 | 379 |
| 2048 | 5582618641 | Odd | 2011 | 881 |
| 4096 | 28991029261 | Even | 4057 | 1896 |

I separately replayed the [pinned arithmetic tests](https://github.com/amcnamara/research-complexity/blob/e5c53f63be1f7f5987bc9d8f6e6f4d0944030488/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.py). They reported 88,560 indexed cases, 3,012,135 shifts and 16,206 pins. No test evaluates a graph predicate.

**Formal coverage.** [Records.lean](Records.lean) proves that the anchored graph on partial records admits a clique of the required size exactly when one common valuation satisfies every part. Its vertex predicate permits isolated vertices, and auxiliary joined singleton slots carry empty records. The file also proves the central restriction inequality, native padding arithmetic and the explicit piece count bound from the cut hypotheses. The [pinned Lean file](https://github.com/amcnamara/research-complexity/blob/e5c53f63be1f7f5987bc9d8f6e6f4d0944030488/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/Lift.lean) checks the shift, guarded index argument and witness implication under their stated premises. All seven declarations passed Lean 4.19.0 with trust zero and warnings fatal. The union of their axiom lists is `propext`, `Classical.choice` and `Quot.sound`. The instantiation by the seed verifier, wire count, tree decomposition, sorting proof and overall circuit costs remain hand arguments.

From the checkout root use the [runner](check-lean.sh) with a project built against Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The following commands use the local sibling project.

```sh
tickets=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
rev=e5c53f63be1f7f5987bc9d8f6e6f4d0944030488
git show "$rev:$tickets/sim-band-exterior/lift.py" | python3 -B -
python3 -B "$tickets/sim-check-widths/widths.py"
sh "$tickets/sim-check-widths/check-lean.sh" ../math
```

## Dependencies and scope

I inspected the linked [endpoint argument](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/layers.md#one-circuit-for-both-endpoint-tests), [record placement](https://github.com/amcnamara/research-complexity/blob/431647dec11bdb30d7b8823c15a903dfa3833dff/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers/review.md#an-independent-restriction) and [sorting account](https://github.com/amcnamara/research-complexity/blob/cadc70ac4be213ecc789aabcdf39ca8b27cbf729/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-splice/review.md#recovering-every-seed-at-the-final-address) at their cited revisions. The guard here includes start zero. The placement uses verified choices of existential bits, so the monotone circuit need never compute the seed by itself. The sorting argument uses only the forward network.

[Kardeş v1, Lemma 4.1](https://arxiv.org/pdf/2612.00464v1#page=8) places a related recursive construction using matching certificates into a compatibility graph. The [local certificate definition](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueNegations.lean#L91-L118) and [clique packing theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/CliquePacking.lean#L312-L331) in Cslib Frontier are related. The [projection specification](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L67-L72) permits repeated variables. Such a specification alone does not give the affine weight identity used in the shift. The one edge per actual data bit and the placement inside the fixed labelled graph order are essential checks for this proof.

I searched the program index, history and public semantic index for positive bands, clique projections and weight preservation, and the academic graph for monotone projections, negation bounds, multislices and sorting networks. Coverage included S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and the July 2026 Crossref to arXiv snapshot. Local history and some vectors were stale. Both arXiv and DOI lookups for Kardeş lacked an S2AG corpus entry. Batcher returned a partial citation list and no outgoing references there. I checked the 30 November 2026 arXiv v1 of Kardeş and the bitonic construction directly. Access to related ECCC reports was incomplete. Priority remains open.

**Decision for `partition`.** Accept the equivalence at the supplied width and dimensions. I found no failed premise. The missing step for an existence result is a small circuit for at least one of the four promises. No such circuit is assumed to exist outside the corresponding implication.
