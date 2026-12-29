# A bit cube pays for all two-port choices

**Candidate for obligation `two`.** For the [mixed projection](../../../../EXPERIMENT.md#the-intermediate-experiment) at `f912ae246ad7765b88905ca8f86444903dc6d1a4`, let $P$ be the two-port hull. Let $B$ be a unit cube in just its $m$ bit positions with zeros elsewhere. There is one simple graph $G$ and a nonnegative coordinate map $L$ satisfying

```math
L(\mathrm{PM}(G))=P+B,\qquad
h_P(a)=h_{\mathrm{PM}(G)}(L^\top a)-\sum_{i=1}^m\max(0,c_i).
```

Here $`c_i`$ prices the bit $`x_i`$. Each edge can receive **one original input or zero**. The graph has $`O(m^{3/2})`$ vertices and $`O(m^2)`$ edges. This version uses exactly $2m$ binary gates outside one perfect matching support primitive. Moreover there is a bijection, before seeing the weights, between perfect matchings and original configurations decorated by $m$ independent bits. It keeps every exit label and every tie. The projected sum may forget which bit came from which source.

Folding only the ordinary exit menus by max gates gives a second version with $69m$ vertices. Both versions use one subtraction. None of these graph identities assumes a compilation theorem.

## Local accounting

Take a positive multiple of four $m$ and $N=9m/2$ rows. In [the generator](control.py) the coordinates in order are the bits, lexicographic unordered row pairs, row-major exits and bit-major products with ports in order. Indices start at zero. Permute the rows once to put each bit's first and second designated rows at $2i,2i+1$. All other rows have ordinary exits only. Call choosing label $i$ at either of its two ports a *special exit*. In particular, choosing $i$ at its third row is ordinary. The labels can repeat.

First allow parallel edges. Weights are the indicated sums of coefficients. Any edge without a specified weight has weight zero.

* Use one real vertex per row. Give every actual pair its input weight. Connect each row to its own outlet by a menu of all ordinary exits at that row, each with its own exit weight.
* For each designated row $j$ insert a chain $`j-q_j-t_j`$ with new vertices. The second link has two options of weights $0,c_i$. If $j$ acts ordinarily, by a pair or an ordinary exit, it forces that second link. Otherwise $`j-q_j`$ is used and the port $`t_j`$ must take a special exit.
* Give the two ports a common outlet. Write $e,f$ for the two special exit prices and $a,b$ for the two product prices, locally abbreviating $`c_i`$ by $c$. The left port can match this outlet with price $e+x(c+a)$ and the right with $f+x(c+b)$, each with alternatives $x=0,1$. The ports can instead match **each other** with price
  $`e+f+x(c+a+b)+wc`$ for every $`(x,w)\in\{0,1\}^2`$. This is a different edge from the actual row pair.

The common outlet forbids two singleton actions. Cover all rows, pivots and ports exactly once. The outlets will be completed below. Write $s,t$ for the special exit flags. The table specifies where the two independent choices $x,w$ reside.

| Flags | Inactive link choices, left and right | Special choice | Bit and product part of the price |
|---|---|---|---|
| $00$ | $x,w$ | none | $cx+cw$ |
| $10$ | absent, $w$ | left with $x$ | $(c+a)x+cw$ |
| $01$ | $w$, absent | right with $x$ | $(c+b)x+cw$ |
| $11$ | absent, absent | joint with $(x,w)$ | $(c+a+b)x+cw$ |

The table exhausts the local matchings and is invertible given the flags. Thus the edge labels sum to the original readings plus the vector $w$ on the bits alone. In particular **joint selection always uses the joint edge**, even if it earns a deficit. For $`F(s,t)=\max(0,c+as+bt)`$ the optimum in each row after subtracting $`\max(0,c)`$ is exactly $F(s,t)$ apart from the exit prices. Its mixed difference $`F(1,1)-F(1,0)-F(0,1)+F(0,0)`$ is never clipped. Triples $(c,a,b)$ equal to $(0,1,-1)$, $(-1,1,1)$ and $(0,0,0)$ give differences $-1,1,0$ respectively. With the first and $e=f=10$, joint exits earn $20$, tying a real pair priced at $20$ if the other options are suppressed. Clipping the difference would pay $21$.

## Unique completion in a simple graph

There are $K=N+m$ outlets including the shared ones. List them in any fixed order. For each outlet $`d_j`$ add two new vertices $`l_j,r_j`$ to form a triangle with it. Add the links $`r_j l_{j+1}`$ between consecutive triangles. If $`u_j`$ is one when the outlet was already used, and $`b_{j-1},b_j`$ indicate incoming and outgoing links, the internal triangle has a unique completion exactly when

```math
u_j+b_{j-1}+b_j\equiv 1\pmod 2.
```

Start with no incoming link. The recursion gives no final outgoing link precisely when the number of unused outlets is even. This holds because the number of mandatory vertices before completion is $N+4m$, even, and $K$ is even. All legal coverings therefore extend uniquely. The parity construction adds $2K$ vertices and $4K-1$ edges.

Replace a menu of $k$ parallel edges between $u,v$ by two paths starting at $u,v$, with $2p-1,2q-1$ vertices respectively, where $`p=\lceil\sqrt k\rceil`$ and $`q=\lceil k/p\rceil`$. All new vertices are private. Put one labeled crossing for each option on a distinct pair of odd positions, counting the initial endpoint as position one. Two crossings on a path leave an odd gap. Use of the initial vertex outside the menu likewise excludes every crossing. With no crossing both initial vertices must be used elsewhere. With one crossing both are consumed by the menu. Every intervening path has an even number of vertices and a unique filling. This still works when many menus meet at the same vertex. All endpoint pairs of different menus in this construction are distinct.

Finally, replace a crossing labeled by a sum of $h\ge2$ terms by a path of $2h-1$ edges. The odd edges carry the terms in order, the even ones zero. Its two states use all odd or all even edges with unique completions. A repeated input such as $c+c$ uses two wires from the same source. This proves the claimed bijection. Taking convex hulls gives the identity because the convex hull of all pairwise sums equals the sum of the two convex hulls.

For every real objective the maximizing decorations are exactly the Cartesian product of original maximizers and cube maximizers. A zero bit coefficient doubles the decorations in that position, independently of the chosen original bit. A value circuit returns a scalar. Given a perfect matching witness one can invert the paths and read the table in linear time in the graph size. Distinct optimal witnesses need not be enumerable in polynomial total time.

## Cost of the score map

Write $D=Nm-2m$ for the number of ordinary exit alternatives. Define $`g(k)=2(\lceil\sqrt k\rceil+\lceil k/\lceil\sqrt k\rceil\rceil-2)`$. In full mode put $U=D$ and $`J=2m g(m-1)+(N-2m)g(m)`$. In folded mode replace each row's ordinary exit list by its maximum, so $U=N$ and $J=0$. An unselected list has no effect. For a selected list any attaining label works, independently across rows. This preserves exactly the set of optimizing configurations upon expansion. It does lose the score-independent bijection. Include every tied label when expanding.

Before subdividing crossings into individual terms, the simple graph has

```math
V=4N+19m+J,\qquad E=\binom N2+U+26m+4K-1+J.
```

Indeed before separating parallel edges there are $N+4m+3K$ vertices, and per bit two first links, four inactive options, four singleton options and four joint options. The four two-option menus and one four-option menu add $12$ vertices and $12$ path edges per bit. Subdivision to one term per edge adds $32m$ to **both** counts. At each bit the two nontrivial singleton sums have three terms, and the joint sums have $2,3,5,6$ terms. Before subdivision this costs at most $16m$ binary additions in total. The generator checks the formulas for both modes.

Let $`M_G`$ denote the number of physical binary gates in a supplied exact uniform perfect matching support circuit for this graph. Count zero as a shared input and allow fan-out. With subdivision the total is

```math
M_G+2m+\begin{cases}0&\text{full},\\[0pt]D-N&\text{folded}.\end{cases}
```

The correction uses $m$ binary maxima against zero, $m-1$ additions and one subtraction. Folded mode additionally uses a balanced max tree per ordinary menu. No copies of the primitive are needed per weight, port or sign. Its input connections and the graph including labels take $`O(m^2\log m)`$ bits. Generating them takes $`O(m^2)`$ indexed operations on $`O(\log m)`$-bit indices by nested loops, plus the primitive generator. Wiring a gate list of size $M_G$ takes $`O((M_G+m^2)\log(M_G+m))`$ bits in total. There is no claim that circuits of different graph orders have equal $M_G$.

Two lower checks clarify what this accounting buys.

* Computing the prescribed cube correction separately requires at least $m$ binary max gates even with signed linear operations. It has $`2^m`$ distinct gradients on open orthants. Fixing outputs of comparisons to their winning branches makes the whole circuit linear, with at most $`2^k`$ such choices for $k$ physical max gates including reused ones. A finite union of proper subspaces cannot cover an open orthant. The bound says nothing about a redesigned numerator.
* For the prescribed folded menu outputs, all $D$ inputs are essential and must reach one of $N$ sinks. Each binary gate joins at most two previously disconnected components, so at least $D-N$ gates are needed. The full variant removes this separate interface. In either variant an explicit score vector still has quadratic length.

For integers of magnitude at most $`2^b`$, each unexpanded price has magnitude at most $`6\cdot2^b`$. Subdivision needs only the original bit bound on each edge. By the bijection at most $N$ pair or exit coefficients, $2m$ bit terms and $2m$ product terms contribute to any matching. Both outer terms and the answer therefore fit in $`b+O(\log m)`$ bits. Within a unit-coefficient matching circuit each plus or minus can double magnitudes at most, giving $`b+M_G+O(1)`$ bits even on reconvergent paths. Reading inputs, evaluating the extra gates and comparing the result with a signed threshold of length $T$ costs $`O(m^2(b+\log m+1)+T)`$ bit work apart from the primitive, using its numerical output bound. The hypotheses use explicit signed binary data and unary $m$, without randomness or rounding.

**External primitive.** For an integer algorithm, [Duan, Pettie and Su, Theorem 4.3 and its parameter choice](https://arxiv.org/pdf/1411.1919v6#page=19) give $`O(E\sqrt V\log(VW))`$ time in their model for integral weights bounded by $W$ ([journal version](https://doi.org/10.1145/3155301)). Shift all prices to positive integers if needed, subtracting the shift times $V/2$ afterward. With subdivision take $`W=2^{b+1}+1`$. This gives $`O(m^{11/4}(b+\log m+1))`$ in full mode and $`O(m^{5/2}(b+\log m+1))`$ in folded mode in that model. Charge bit costs for the arithmetic separately. This external matching result is established. For a uniform polynomial $M_G$ over **all real scores**, use [V3, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) (Kolman, Koreček and Tiwary, 13 December 2026, v1, external preprint). The graph is uniformly printed, perfect matchings exist, and the polytopes are integral with polynomial dimension and polynomial-time integer value evaluation. Use the zero input for constants of value zero. The preprint is a dependency for this circuit instantiation only. It was not independently audited. [Barez, Theorem 1.3 and Remark 7.3](https://hexagonmath.org/pdf/2611.01434v1#page=2) is a parallel comparison.

## Changes of coordinates and presentation

An XOR weight $d$ becomes $+d$ on both singles and $-2d$ on the product. At most four extra gates per product suffice by doubling and subtracting from zero. Each bit single receives two increments, so this costs at most $8m$ gates and two additional input bits before the previous bounds. The reverse map can multiply the entire objective and threshold by two. Under this linear change $B$ moves in the XOR coordinates as well as the bit singles. Use the **adjusted** bit coefficient in its support. Pullback preserves every tie. Adding any common polytope $S$ to the two terms cancels its support, and a supplied pair for matching $`\mathrm{PM}(G)+Q=R`$ would give

```math
P+(B+LQ)=LR.
```

This uses one fixed map in full mode. Applying it to the projected variables is sparse and adding $B$ uses $2m$ cube inequalities. Rational descriptions must still pay for their own coefficients, equations, projections and generation. No cheap ordinary formulation for the numerator is supplied. Folding menus is nonlinear and does not justify this last substitution. A common addition can also destroy the explicit graph presentation.

## Reproduction and scope

```sh
D=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control
python3 -B "$D/control.py"
python3 -B "$D/control.py" --emit 4 --wires --folded
(cd lean && ~/.elan/bin/lean "../$D/Ports.lean")
```

The printer emits JSON. Each item in `maxima` appends the maximum of the listed input indices. Each edge lists its endpoints and the indices to sum. Subtract the sum of the positive parts of the last listed inputs (field `subtract_max_with_zero`). Omit `--folded` for the full graph. Omit `--wires` to retain short edge sums.

* [Python](control.py) independently enumerates configurations and actual perfect matchings on two-bit subinstances. Their projected multisets agree, including $688$ matchings over $172$ configurations at four rows and $7{,}984$ over $1{,}996$ at six. The six-row folded graph has $4{,}128$ matchings. The four-row check compares the tied projected sets across $261$ scores in both modes including the negative example, a real pair one unit either way, all zero and large integers. Graph counts and simplicity were checked in all four versions at $m=4,8,32,64$. Small subinstances test the construction outside the sprint's padding convention.
* [Lean 4.19.0](Ports.lean) checks the local inverse and legality (`recover`, no axioms), exhaustion of legal port choices (`exhaust`, `propext` and `Quot.sound`), and every local coefficient (`coefficients`, no axioms). These are the reported `#print axioms` results. Assembly, path completion, cost, support and external compilation remain outside Lean.
* The [opening review](../check-boundary/review.md) at `bf4e11d21a9b9b78b14fe65f55f219932a77f82f` already gives linear graph order and quadratic arithmetic for **values** via availability tables. [Eppstein and Vazirani, Observation 16 and Lemma 17](https://arxiv.org/pdf/1802.00084v2#page=14) ([SIAM J. Comput. 2021](https://doi.org/10.1137/19M1256221)) already supply unique small three-terminal networks for parity patterns and prescribed weight differences. A triangle on the two ports and one parity terminal suffices for four scalar table entries after subtracting the empty entry. Those results motivate separating the all-score, input-copy bijection with cube compensation from the familiar scalar reduction. [Shao and Živný](https://doi.org/10.1007/s10107-026-02416-3) treat feasible degree sets and edge prices. No claim of priority or independent review of this construction follows.
* I searched the program and cumulative graph, semantic matches for matching valuations and matching realizability, and the offline academic graph (arXiv 316 through 29 December 2026, S2AG CS 10 November 2026, July Crossref links). Citation checks covered arXiv 1802.00084, 1411.1919 and 2301.11761 and their journal DOIs, plus arXiv 2612.21167. Local references for the first two were sparse or absent and the December item lacked a resolved S2AG ID. I checked the specified primary statements, not every citing paper or edition.

For BUILD and REUSE the useful control is the input-copy map with one separately priced cube correction. Any test against the two-port construction should allow this much freedom. A smaller cube or a direct projection without compensation has not been excluded.
