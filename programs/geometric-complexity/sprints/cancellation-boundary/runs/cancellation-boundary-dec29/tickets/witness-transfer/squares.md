# Selecting witnesses in both directions costs exponentially many affine pieces

RED · [Redesign](../../../../../../OBLIGATIONS.md) · Author proof · [Finite tests](squares.py)

The [previous example](../redesign-control/result.md) changed the minimum cost of common translation witnesses. That argument did not count pieces of a map **on the source lift**. A single piece of such a map may serve different vertices on different parts of the summand. Here even that flexibility costs exponentially many joint affine formulas in **either** direction, with an abrupt threshold at total output error $1/2$. There is also a linear size circuit for exact conversion.

## What is priced

Let two bounded lifts of $P+A$ have observations $`\pi_U,\pi_V`$. For a direction of transfer from $U$ to $V$, fix maps **before** seeing the objective or the translated vertex. On input $y$ with $`\pi_U y=p+a`$ for a vertex $p$ of $P$ and $`a\in A`$, supply $`z\in V`$ with

```math
\|\pi_V z-\pi_U y\|_1\le\epsilon.
```

Count $L$ distinct simultaneous affine formulas for the **whole vector** $z$ in $y$. We even grant free selection among them, arbitrary real coefficients and any extra input determined by $a$ alone, chosen once for all $p$ at that $a$. No continuity or simplicity of the guards is needed. The reverse direction interchanges the roles. The bound already holds on forced integral source points. Allowing the maps to take $p$ as another argument also works in this example.

* A lifted convex graph chart may use any auxiliary vertices, variables and constraints. If its last output is single valued over each input, convex combinations give affinity on its projected domain. To see extension to an affine map, split any affine dependence into equal convex combinations and use uniqueness. Extra variables used only for guards are free for this lower bound.
* For an arbitrary intermediate space, $I$ affine input sections followed by $J$ affine readouts yield at most $IJ$ formulas. This iterates over any chain. The result bounds the product, hence at least one exponential list for boundedly many stages. It bounds the number of joint pieces after inlining even with reused subexpressions. With $g$ binary max gates and arbitrary affine wiring it implies only $`2^g\ge L_{\min}`$. The distinction is attained below.
* Mere existence of some auxiliary point for each input does not price a section. Any two lifts have an inexpensive common relation obtained by imposing equality of their outputs on the product. It surjects onto each lift. A free auxiliary choice depending on the row and column together could simply supply the answer.

## A change to the matching control

Use the [independent exits and path realization](../redesign-control/result.md#a-face-with-independent-exits) at `50b02167bf015a294ce7e9576c52c88058311f53`, all $m=4n$ third products visible, $`n\ge1`$, unit segment length. Each layer has six reported bits $(b,u,v,w,s,t)$. The contribution in reduced coordinates is

```math
(b,u,v,w,bu+s,bv,bw+t).
```

The first four bits and their products define $P$. The last two bits generate the endpoints of the box $A$ in the first and third product directions. Take all sequences and their convex hulls. The physical arc carries $(b,u,v,w,s,e)$, with state update $`q\gets q\oplus e`$ starting at zero. Use the following dictionaries, each its own inverse on the last bit.

```math
U:\ e=t\oplus(bv),\qquad V:\ e=t\oplus(bs).
```

The cheap switch in the earlier example used just $t$. The extra term here makes the reverse test work at a fixed column. All arithmetic on letters is printed in advance. Observations are linear in arc flow. Merge the final states after recording the last arcs.

Both use the identical two-state network with $D=64(2m-1)$ arcs. Subdivision, left and right copies, internal diagonals and the forced return edge give the [same simple bipartite perfect matching realization](../redesign-control/result.md#matching-common-addition-and-coordinate-controls) with $2(2m+D)$ vertices and $3D+2m-1$ edges. In either direction that conversion is affine, including the unused diagonals. The graph and either observation use $`O(m\log(m+1))`$ sparse bits, with bounded integer entries.

Each label sequence has one path in each graph. Every sequence gives an exposed vertex of $P+A$ by the unary and segment prices in the [face proof](../redesign-control/result.md#a-face-with-independent-exits). Thus every such vertex has a unique preimage, also among fractional flows. At any signed score, including zero, the maximizing labels are the Cartesian product of both summands' maximizing labels with multiplicity one per sequence. These are the same for both presentations. The error allowance concerns conversion alone. The observations and the exact conversion preserve all ties.

## One fixed column in each direction

In every layer set $u=w=t=0$. For $U$ to $V$ fix $(v,s)=(0,1)$. For $V$ to $U$ fix $(v,s)=(1,0)$. Thus $a$ is fixed over the whole test in either direction. In group $i$ of four layers use the bit word

```math
(b_{4i-3},b_{4i-2},b_{4i-1},b_{4i})=(x_i,y_i,y_i,x_i).
```

In both tests all source switches vanish. Each input arc indicator, each matching coordinate and each coordinate of $p$ is affine in the $2n$ independent bits. Every desired destination switch equals $b$. The state halfway through group $i$ is $`x_i\oplus y_i`$ and returns to zero at its end. Read state zero mass minus state one mass halfway through each group. The resulting linear observations must recover the products $`X_iY_i`$ for signs $`X_i=(-1)^{x_i},Y_i=(-1)^{y_i}`$.

For an approximate output use the following signed direction on each layer with its designated values.

```math
(2b-1,-1,2v-1,-1,2s-1,0,-1).
```

The target maximizes it. At another letter the combined contribution from the first and third exit flags and their products, excluding the segment bits, is $`-u'+(2s-1)b'u'-w'-b'w'\le0`$. Any wrong $b,v,s$ or $t$ loses at least one. By adding the directions, total output error at most $`\epsilon`$ costs at most $`\epsilon`$ in score. Decompose the feasible destination flow into paths. Mass with **any** such mistake is at most $`\epsilon`$. Its contribution changes any signed state reading by at most $`2\epsilon`$. This argument uses no tie breaking.

## Counting the formulas

**Exact case.** On the words served by a single formula, every $`X_iY_i`$ equals an affine polynomial in the $2n$ signs. In any monomial replace such a pair by that polynomial and any square by one. Degree falls at each step. The remaining functions are spanned by the $`3^n`$ choices of neither sign or just one sign from each pair. Products of individual sign indicators give every point indicator, so the formula serves at most $`3^n`$ words. Consequently

```math
L\ge(4/3)^n.
```

The $`3^n`$ capacity for the product subproblem is tight by omitting $(1,1)$ in every pair and interpolating on the other three corners.

**Robust case.** For $`0\le\epsilon\lt1/2`$,

```math
L\ge\exp\!\left(n(1-2\epsilon)^4/32\right).
```

Take independent uniform signs. The concatenated vector $`W=(X,Y,(X_iY_i)_i)`$ has mean zero and identity covariance by cancellation of distinct sign monomials. The graph $H$ of any one affine formula for the $n$ readings over $(X,Y)$ has codimension $n$. Summing squared distances along an orthonormal basis of normals gives $`\mathbb E\,d(W,H)^2\ge n`$.

Let $S$ be its nonempty set of successful words and $h$ the Hamming distance to $S$ in **pairs**. Changing one pair changes two of its three signs, so the squared Euclidean distance to the nearest such word is $8h$. At that word the readings differ by at most $`2\epsilon`$ apiece. The triangle inequality in mean square gives

```math
\sqrt n\le\sqrt{8\mathbb E h}+2\epsilon\sqrt n.
```

The distance $h$ changes by at most one per pair. Reveal pairs in turn. Each increment of the conditional mean has conditional mean zero and range length at most one, by coupling the remaining pairs identically. Its conditional log moment generating function is at most $`\lambda^2/8`$ because its second derivative is a tilted variance at most $1/4$, with value and slope zero at the origin. Iteration and Markov at $`\lambda=-4\mathbb E h/n`$ give

```math
\Pr(S)=\Pr(h=0)\le\exp(-2(\mathbb E h)^2/n)\le\exp(-n(1-2\epsilon)^4/32).
```

Sum over the formulas. Success on just a fraction $`\eta`$ of words costs at least $`\eta`$ times either corresponding bound. This also covers randomized lists with the stated success probability per word and a uniform size cap, by averaging over the independent coins.

## Matching upper bounds with reuse

**Exact common refinement.** Synchronize the two automata on their reported letters. Its states are pairs $(q,r)$ and the same letter advances each according to its own switch. Use unit path flow and sum over the other state for each projection. There are at most $256m$ arcs. Each path corresponds to precisely one path on each side. A convex mixture can be lifted by taking the very same mixture of synchronized paths. Thus the relation even retains any supplied distribution of tied labels. This is stronger than equality of the outputs of an arbitrary pair of lifts.

**Selecting from a flow.** There is a single deterministic map for each direction. Start with joint mass one at $(0,0)$. At a layer and for each source state $q$, its two incoming joint masses have sum equal to the total of the 64 supplied outgoing letter masses at $q$. Use the following transportation rule.

1. Visit the letters in fixed order. Send the minimum of the remaining first mass and the current letter mass from $(q,0)$ on the current letter.
2. Send the rest of that letter from $(q,1)$. Subtract the allocated amounts and advance the two states using their switches.

The running first mass is the positive part of its initial value minus letters seen. Both rows exhaust exactly and stay nonnegative. This proves the invariant by induction, on fractional inputs as well. Merge at the sink. Project to the other flow. The procedure gives a continuous piecewise affine section of the synchronized network over each source, with exact label marginals per layer. On a path it gives the unique corresponding path. An input flow alone may forget correlations of its path decompositions. Neither a unique coupling of given fractional decompositions nor mutually inverse maps on the two flow polytopes is required or claimed.

At most $128m$ binary minima and $O(m)$ affine operations, gates and wires suffice in either direction, since the alphabets are fixed. Each minimum is a negated maximum. Binary maxima with affine wiring therefore have sharp order $`\Theta(m)`$ for exact conversion and every fixed $`\epsilon\lt1/2`$. The network and circuits use $`O(m\log(m+1))`$ bits to print with bounded integer entries. For input masses on a common denominator of bit length $B$ the rule uses $O(mB)$ bit operations on masses. Independent $B$-bit denominators can be combined with at most $O(mB)$ bits by taking a product, using polynomial bit work. No objective preprocessing is needed. For signed integer prices of at most $B$ bits the arc sums require $B+O(1)$ bits and a path total needs $`O(\log(m+1))`$ more.

Expanding the joint branches costs $`2^{O(m)}`$ charts. Each has the original flow constraints and $O(m)$ comparison inequalities with free wiring equations. Inlining yields integer coefficients of $O(m)$ bits by repeated bounded fan-in sums. Even with dense matrices it costs only polynomially many bits per chart. The bound on $L$ thus concerns actual expansion required for **one common affine choice of the full output**, despite linear shared evaluation cost.

**At the threshold.** Forget the source state and take the total flow of each letter in each layer. In the first layer split every letter equally between the two destination switches. Only the reported $t$ may change, giving total output error at most $1/2$. Thereafter send half of every letter from each destination state using its correct switch. Each switch permutes states and preserves uniform mass. This is one feasible affine map of linear wiring size using halves. It need not preserve the maximizing label of an input. The exact section above still does.

## Checks and comparison

Run `python3 -B squares.py` and `python3 -B couple.py` in this directory. [The first](squares.py) checks 256 local gaps and 2,728 directional words through five groups, the Gram matrices and the tight one- and two-group capacities by integer elimination. [The second](couple.py) checks 8,192 directed path transfers, 400 fractional mixtures, the threshold conversion and 2,187 signed block scores including 1,866 ties.

[Kaibel, Pashkovich and Theis, section 2, p. 6](https://arxiv.org/pdf/0911.3712v3#page=6) use sections on vertices and explain a facet obstruction to their being affine. Here the two underlying graphs have **identical** inequalities. We count formulas for the prescribed change of observation. [Ben-Tal, El Housni and Goyal](https://arxiv.org/abs/1801.06751) distinguish evaluation from the number of pieces for adjustable policies. [Fiorini and Pashkovich, Proposition 1](https://arxiv.org/pdf/1306.3119v1#page=6) give the layered automaton construction. The sign count, bounded differences proof and coupling above are self-contained. No priority or independent review claim.
