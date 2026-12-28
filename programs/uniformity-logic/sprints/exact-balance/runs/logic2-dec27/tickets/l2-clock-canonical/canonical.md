# One coefficient for the indexed count at the original size

CLOCK · [Realization](../../../../../../OBLIGATIONS.md) · Owner candidate · [Replacement](ruler.md) · [Original-rule obstruction](obstruction.md) · [Prior and checks](audit.md)

**Changing the vertical digit test suffices.** Keep the fixed one-sided blank machine, indexed tags, alphabet with its numbering, graph geometry, one isolate and cell constant $c$. Use the [six directions](ruler.md) in the existing auxiliary slots. At positive size $`n=2cw^2`$ the new sentence $`\theta'`$ has labelled middle coefficient

```math
 C'_n=[z^{n/2}]\sum_G z^{b_{\theta'}(G)}
      =n!\,H_{w-1}.
 \qquad (1)
```

Sum over all simple undirected graphs of maximum degree three on $`[n]`$. The exponent counts successful singleton markings on **that same graph**. The right-hand count $`H_t`$ is the number of indexed histories accepting at exactly $t$ transitions. The coefficient is zero at all other positive even sizes. Return zero also on odd sizes and zero. All formulas here use ordinary equality, adjacency and the singleton predicate, with two reusable variable names. Balance is the external test.

For the [original product sentence](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md) the corresponding identity remains

```math
 C_n=A_w C'_n,\qquad A_w\ge1,\qquad n=2cw^2 .
 \qquad (2)
```

The supports agree at every size. The new auxiliary record fails the old equation already at side two. The equality of supports does not require equality of balanced graphs. On an intended witness one can change just the letter codes by moving their side leaves on the very same vertices, while preserving the path, all tail positions, the successful markings and the isolated point. Going back, the original floor construction supplies a legal record. More generally each indexed path admits all $`A_w`$ original decorations. These are statements about the encoded arrays and the resulting witnesses. Equation (2) counts classes and their labellings without choosing a labelling convention for the recoding.

## Why every contributing graph is forced

Use the [port checks](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) and the [one-isolate guard and tail lengths](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md). With $q$ letters set $`k=q+10`$ and $`c=3+8(k+1)`$. Retain the full old product, including all $`6\cdot2\cdot4^2=192`$ auxiliary combinations per other tuple. The six directions select records and compare signals by finite tables on checked walks and their prefixes. No new vertex or quantified name is needed. There is a single rule for all sizes.

1. Require at least one isolate and two distinct nonadjacent nonisolates. Hence there are at least three nonisolates. An isolated mark votes exactly when there is no other isolate. Nonisolated votes remain confined to eligible tails. A checked cell has $c$ vertices outside its tail and $`c-a_x`$ on it, where $`a_x`$ indicates a corner carrying both flags. All of its tail positions are eligible. The pinned disjointness argument applies before testing any rule at that cell. Exact arm neighborhoods and their reciprocal joins fix the nearest hub, its role and the decoded root. Cells that overlap must be identical.
2. Let $m$ count checked cells, $a$ their corners, $r$ uncovered nonisolates, $d$ missing eligible votes and $j$ isolates. The size is $`2cm-a+r+j`$. If $`j\ne1`$, at most $`cm-a`$ marks vote, a strict deficit. For $j=1$ there are $`cm-a-d+1`$ votes. Balance becomes

```math
 a+r+2d=1 .
 \qquad (3)
```

3. Thus $d=0$, and $`m\gt0`$ by the guard. Every checked cell has eligible positions, hence verifies its whole local rule with checked destinations in all four basic directions and along the required walks. Reciprocal joins make inverse steps genuine inverses. As before require the two successors $h,v$ to commute, $X$ to be invariant vertically and $Y$ horizontally.
4. A horizontal cut segment admits negative signs, one zero, then positive signs. Vertically the signs reverse. This follows from the unchanged endpoint and adjacency tests, including a segment of length one. An uncut cycle has no zero. Thus an orbit with any cut must have both types, and commuting with the transverse flag unchanged gives a corner. An orbit without cuts would lift to a periodic plane satisfying the new signals, excluded by the [descent proof](ruler.md). Therefore (3) forces one corner, one orbit and $r=0$.
5. Use the [coordinate argument](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) with origin at the corner. The least horizontal and vertical return times there give the two periods. Their rectangle covers the orbit by commutation. A relation between the two powers would give a point reached horizontally and vertically from the origin. It has both flags and must be the origin itself. This gives injectivity even for proposed skew identifications. Each flag occurs only on its origin column or row, since another occurrence would make another corner. Counting one sign zero per row and per column gives a square. The zero columns strictly increase with the row index, since a column becomes negative below its zero. Thus the diagonal and every sign are forced.
6. On this cut square the replacement lemma gives exactly one auxiliary decoration. Initially all tapes are blank with one head per tape at the first column. Each row has one tag, constant along uncut horizontal steps. Each nonterminal tag specifies one joint instruction index, whose reads are checked and whose state, symbol and head updates are forced at every position. Moves past the endpoints are forbidden. In $t$ moves a head cannot pass column $t$ in zero-based indexing. The last row must have its allowed accepting stop, with scanned-symbol guards if present. No extra move or unspecified ending fields remain. At side one both endpoint tests apply. Distinct indices of equal effect still yield distinct letters, and a stop is counted once per stored spelling. Use one accepting stop in the universal application.
7. Conversely every such accepting path fits the given square and realizes all votes in the prescribed graph. Exact neighborhoods and coverage specify every edge. Unmarked degree-three hubs without leaf neighbors are intrinsic. Viewed outward, the root has the long tail and side-leaf codes $2$ and $`9+\ell`$ for its letter index $`\ell`$. The two other hubs have codes $`3,4,5`$ and $`6,7,8`$. Thus horizontal, vertical, outgoing and incoming arms are distinguished. Neither a self-join at side one nor coincident opposite neighbors at side two permit exchanging arms. The corner and directed successors fix all coordinates, and each vertex within each cell is fixed by its role and position. The isolate is unique. Hence there is exactly one rigid isomorphism class per indexed history, with $n!$ labellings. There is no factor for a chosen mark or order of marks.

This proves (1). It reuses the [earlier independent review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) only for the unchanged compiler machinery. The changed signal rule and exact counts require their own review.

## One paid evaluation

Use $`\#\mathrm P_1`$ for functions counting accepting paths of polynomial-time nondeterministic machines on unary inputs, with the output in binary. The new coefficient is in this class. Guess the upper triangle once in a fixed order, reject excessive degree, evaluate the fixed sentence deterministically at every mark on that graph and test exact half. This uses polynomial time with one path per contributing graph.

Fix exactly the [universal clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) with the [path conventions](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md) used for [leading-bit recovery](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md). A positive tally $j$ is guessed once per value by continue and end choices. Its binary expansion is $`1y`$. Parsing is deterministic. Each legal selected row index in the inner simulation has one spelling, with no further choices after selection within that scan. Initial and deadline acceptance are included. Invalid codes, illegal moves and failed selection reject. There is one deterministic continuation from inner success to the forced accepting halt. The exact timer with slack has fixed exponent $d$, no independent choices and strictly increasing times

```math
 T(j)=2j+3+(j+2)^d .
```

For any $`g\in\#\mathrm P_1`$, use a fixed table $e$ that on $`x=\mathrm{bin}(m+1)`$ deterministically writes $`1^m`$ and simulates its machine, preserving indexed accepting paths. One fixed positive $K$ suffices to bound all branch times by $`2^{K|x|}`$, including setup and $m=0$. With $`P(v)=1^{|v|}0v`$, compute

```math
 y=P(e)P(x)1^{K|x|},\quad
 \mathrm{bin}(j)=1y,\quad w=T(j)+1,\quad n=2cw^2 .
 \qquad (4)
```

Only this tally can accept at $`w-1`$, with $`H_{w-1}=g(m)`$. The sentinel preserves all leading zeros of $y$. The length of $y$ satisfies $`|y|=2|e|+(K+2)|x|+2=O_{e,K}(\log(m+2))`$. Compute and write the unary size in polynomial time in $`m+2`$. Evaluate **one** fixed coefficient at that size and divide exactly by $n!$, also when the answer is zero. The output and factorial have $`O(n\log(n+2))`$ bits, since at most three neighbors per labelled vertex suffice to record the graph. Repeated integer multiplication, reading the report and long division have polynomial bit cost. The effective finite table and sentence construction is charged once for the fixed machine.

Thus (1) gives completeness under a single polynomial-time size map and polynomial-time arithmetic postprocessing. [SYNTH's calibration](https://github.com/amcnamara/research-complexity/blob/4a70f20aa09be422c22b8b3af738978037c16c1a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-moments/coefficient.md) keeps the old data branch and uses a second branch at $n+2$ to cancel the factor. Here there is no reference branch, second evaluation or leading-bit advice. No procedure for evaluating the new coefficient is supplied. In particular no unrestricted decision algorithm or necessary time lower bound follows. As a separate easy control, compile a different machine with a deterministic path and a single optional stop available exactly at even times. At positive image sizes its new coefficient is $n!$ on odd sides and zero otherwise.
