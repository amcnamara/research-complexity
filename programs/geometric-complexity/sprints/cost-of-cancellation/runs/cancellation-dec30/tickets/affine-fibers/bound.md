# A superlinear cost for third products under arbitrary affine projection

**Author candidate for the third obligation.** Suppose one face of the mixed matching hull projects affinely onto $C_n$, the convex hull of every vector $p(x)$ of binary singles and distinct pair products. For polynomially many labels, the number $r$ of labels with three products satisfies

```math
r=\Omega\!\left(n\sqrt{\frac{\log n}{\log\log n}}\right).
\qquad (1)
```

This allows real coefficients, arbitrary multiplicities, nonvertex images of generators and arbitrary mixing of coordinates. It even suffices that $\log(2m)=o(n/\log n)$ for the label count $m$. The [reviewed lower bound](https://github.com/amcnamara/research-complexity/blob/5b4c4a34c3cb5082261f5b9682efb0351b181f14/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-transfer/review.md) was $n-O(\log^2 n)$ for polynomial $m$. Its $n(n-3)$ construction still leaves a gap. See [sources and checks](comparison.md) and the [matching example attaining the counting scale](ceiling.md).

**Idea.** A common second score eliminates competing outputs in many fixed-bit slices. It lets us read one target vertex from a leading monomial of a matching polynomial per slice. All these polynomials use the same interior graph. Removing that interior by a Schur complement bounds the dimension spanned by their products. Distinct *sums* of target vertices force independent products, and there are enough sums to beat a linear terminal count.

## Model and price

Use $m\ge4$ divisible by four and $s=9m/2$ rows. On generators the display consists of

* $m$ free bits $a_i$,
* all row-pair indicators of a partial matching, with one exit to any label per unmatched row, all exit indicators displayed and repeat use of an exit label allowed,
* $a_i$ times the own-exit flag at each of the first two designated rows of label $i$, and also at its third row for $i\in T$. All $3m$ designated rows are distinct.

Take the convex hull $P$. Write $r=\lvert T\rvert$. Its ambient length is $3m+\binom{s}{2}+sm+r$. Let $F$ be any nonempty face and $\pi$ one affine map with $\pi F=C_n$. Choose a normal exposing $F$ and an ambient affine extension of $\pi$. It suffices to count labels for which **all three** product coordinates occur in the union of their supports. Indeed delete unused products. The face image and the readout factor through deletion because all generator scores are unchanged. At a label left with at most two products, relabel its ports and restore any missing first two with zero coefficients. This yields the stated model with the smaller $T$.

The price counts physical product positions. A single coefficient multiplying $U$, a sum over many third positions, can involve all of them. The result does not bound the number of independent coefficients in a restricted price language. It charges neither a scalar evaluating circuit nor a pair of arbitrary cancelling lifts.

## One score for many slices

Choose, for each word $x$, one generator of $F$ over $p(x)$. This exists by extremality. Let $\sigma(x)$ be its bits on $T$, and $P_x$ the image of the part of $F$ with those bits fixed. We need the positive rectangle hypothesis of [the isolation lemma](isolation.md) for $K=m^{O(1)}$.

Here is the matching argument explicitly. In a fixed-bit slice the products on $T$ are linear. At a remaining label, write $u,v$ for its two own-exit flags. For any scalar score the gain from its bit is $g=c+du+ev$. The optimum on those flags is $f(u,v)=\max(0,g)$. In a graph on the rows, keep raw pairs and represent ordinary exits by labeled edges to a dummy private to the row. For these two flags use edges to one shared dummy private to the label **instead**. Add a separate edge between the two port rows decoded as taking both exits. It is distinct from the raw pair. Thus exactly one of the following four possibilities occurs at each label.

| Flags | Representation | Adjustment beyond raw values and a common $f(0,0)$ |
|---|---|---|
| $00$ | None of the special edges | Zero |
| $10,01$ | Corresponding singleton | $f(u,v)-f(0,0)$ |
| $11$ | Joint edge with both raw exit values | $f(1,1)-f(0,0)$ |

Complete the dummy set to a clique of zero-weight edges, adding an extra dummy first if needed for even total order. Every matching covering the rows extends perfectly because an even number of dummies remain. Conversely the row edges of a perfect matching decode. Each original generator has a fixed such matching independent of the score, by choosing any completion. Its deficit from optimum is the matching deficit plus the sum of nonnegative local losses $f(u,v)-a_i g$ over the two-port labels. This is the [reviewed comparison](https://github.com/amcnamara/research-complexity/blob/5b4c4a34c3cb5082261f5b9682efb0351b181f14/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-transfer/review.md#a-fixed-matching-for-each-column) with a dummy clique in place of a twin layer.

A valid slack on $P_x$ pulls back to the corresponding fixed-bit face. Add a sufficiently large positive multiple of the original exposing deficit to make it nonnegative on the whole fixed-bit slice, which has finitely many generators. Separate its nonnegative minimum as a row constant. Two types of tests cover positive deficits on generators.

* By [Edmonds, Theorem P](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf), a nonoptimal perfect matching uses an edge absent on the optimal face or crosses a tight odd cut more than once. The perfect matching description is by nonnegativity, degrees and odd cuts. Parallel edges can be combined and split back in any proportions. As in [Yannakakis after Corollary 4](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/papers/Yannakakis1991.pdf#page=19), one edge or two crossing edges certify the respective cases. For each pair take all rows where some universally tight odd cut crosses both, and all columns containing both. Such a column is always nonoptimal. The absent-edge case uses one label.
* Each local loss is tested by one of eight triples $(u,v,a_i)$ at its label. One further rectangle suffices for positive row constants.

For $E=O(m^2)$ labeled edges this gives $K=1+E+\binom E2+8m$ rectangles. For a point column use a fixed convex decomposition into images of generators on the relevant face. Include the column wherever at least one positive-weight term was included. Nonnegative slacks make this exact. This step accommodates fractional competitors.

Apply [isolation](isolation.md) to get $A,b,X$. There is **one** linear score $W$ on $P$ whose maximizers are precisely $F\cap\pi^{-1}(F(A,b))$. Within $F$ maximize the negative expected squared norm from that lemma, and add a sufficiently large multiple of the first normal to exclude other generators. Drop constants. In the slice $\sigma(x)$ for each $x\in X$, the global maximum is attained and **all** slice maximizers map to $p(x)$. Other slices are immaterial. The family $X$ shatters $\lfloor n/4\rfloor$ coordinates for large $n$.

## A graph with a fixed interior

A state $\tau$ records the four bits at each label in $T$, namely its bit and its three own-exit flags. For each $x\in X$ take the state $\tau(x)$ of the chosen generator. That generator is still optimal for $W$.

Build one graph before varying the state. Keep the preceding two-port representation off $T$. For the $3r$ designated rows on $T$ omit their own-exit edges entirely, retaining other exits and raw pairs. Make these rows terminals. The other rows, all private row dummies, all shared dummies and if necessary one padding dummy form an **even** interior $I$. Include one additional terminal dummy. All dummies form a clique. There are $q=3r+1$ terminals in total.

For a state $\tau$ delete the designated rows taking their own exits, and keep the other designated rows. Include the terminal dummy exactly when the number of kept designated rows is odd. Write $S_\tau$ for the resulting even terminal subset. A perfect matching on $I\cup S_\tau$ supplies all the remaining choices, and every legal choice of rows in that state has such a completion by parity. Deleted rows have fixed exits. The interior alone admits a perfect matching, for instance by using ordinary exits to private dummies and pairing leftovers. Each row has a non-designated exit since $m\ge4$.

Fix the following convention **once** using $W$. Off $T$ choose the bit one exactly for strictly positive gain at the given flags. This is optimal for every matching, ties included. There exist fixed vectors $d_0,d_e,d_{i,t}$ such that the whole displayed generator decoded with this convention equals

```math
d_0+\sum_{e\in M}d_e+\sum_{i\in T} d_{i,\tau_i}.
\qquad (2)
```

Here $t$ runs over 16 local states. Indeed each raw pair and exit is recorded by its edge, including both exits on a joint edge, or by its state for a deleted row. On $T$ the bit and products are given by the state. Off $T$ the bit and both products are a vector table on the four flag patterns. Put the $00$ entry into $d_0$ and the differences from it on the three special edges, exactly as for the scalar table. Dummy-to-dummy edges contribute zero. This avoids assuming that every possible optimal choice of bits is affine in the matching. In a chosen state, the maximum of $W$ under this convention still attains the global maximum, so its decoded image is the required vertex.

## The product dimension bound

Use commuting independent indeterminates $z_e$ per labeled edge and $y_{i,t}$ per local state on $T$. Order vertices with $I$ first. Form the skew matrix $H$ with upper triangular entries equal to sums of edge indeterminates between their endpoints. Use the following polynomials over the rationals, with brackets denoting principal submatrices.

```math
f_\tau=
\left(\prod_{i\in T}y_{i,\tau_i}\right)
\mathrm{Pf}\,H[I\cup S_\tau].
```

The Pfaffian expands into signed perfect matchings. Distinct labeled matchings have distinct monomials even with parallel edges, so none cancel. No planar orientation or unsigned enumeration is assumed.

Compare monomials first by the total $W$-weight of their variables from (2), then lexicographically on exponents in a single fixed ordering. This additive total order on exponent vectors suffices on finite supports, even with negative or irrational weights. A product has leading exponent equal to the sum of leading exponents, since any smaller choice strictly decreases the sum. For $\tau(x)$ the leading exponent decodes by (2) and $\pi$ to $p(x)$. Thus equal leading exponents of two products of the same length $k$ force equal sums of their $k$ target vectors, with the common affine offset counted $k$ times.

Write $\Sigma_k(X)$ for the set of sums of $k$ vectors from $p(X)$ with repetition. Taking one product per distinct sum gives linearly independent polynomials by their distinct leading monomials. We claim

```math
|\Sigma_k(X)|\le
\binom{L+kD}{L},\qquad
L=\binom q2+16r,\qquad D=\lfloor q/2\rfloor+r .
\qquad (3)
```

Indeed write $H$ in blocks as below. The interior Pfaffian is nonzero by its perfect matching and the edge variables, so the interior block is invertible over the rational function field.

```math
H=\begin{pmatrix} J & B\\ -B^\top & C\end{pmatrix},
\qquad Z=C+B^\top J^{-1}B,\qquad
\mathrm{Pf}\,H[I\cup S]=\mathrm{Pf}(J)\,\mathrm{Pf}(Z[S]).
```

For the last equality use the block upper triangular congruence with identity diagonal and upper block $-J^{-1}B$ restricted to the columns in $S$. It diagonalizes the two blocks and has determinant one. The Pfaffian transforms by the determinant under congruence, as seen by taking the top exterior power of the alternating form divided by the factorial of half its dimension. Equivalently that coefficient is the signed pairing expansion. The same exterior-power description gives nondegeneracy when the coefficient is nonzero.

Divide all products by the **same** nonzero $\mathrm{Pf}(J)^k$. This preserves linear independence over the rationals. They are now polynomials of degree at most $kD$ in the upper entries of the **same** $Z$ and the local state variables. There are $L$ such quantities. Their monomials up to that degree span a space of dimension at most the right side of (3), even if these rational functions have algebraic relations. We used leading terms before division only. This proves (3).

## Why sums force more than linearly many terminals

Split the shattered coordinates into two groups of size $a=\lfloor n/8\rfloor$, ignoring any surplus. Choose $k=\Theta(a\log a)$ dissociated binary vectors $v_1,\ldots,v_k$ of length $a$, meaning their subset sums are distinct over the integers. This is [Lev and Yuster, Theorem 1](https://arxiv.org/pdf/1005.0155#page=2). Only the order is needed.

For each $j$ choose arbitrary binary payload $w_j$ of length $a$ and a word in $X$ restricting to $(v_j,w_j)$. In the sum of the corresponding $k$ correlation vectors, the cross block is

```math
\sum_{j=1}^k v_j w_j^\top.
```

Each column determines its subset of the anchors by dissociation. Hence $\lvert\Sigma_k(X)\rvert\ge 2^{ak}$. In particular $r\ge1$ for large $n$. By (3) and the standard binomial estimate,

```math
\Omega(n^2\log n)\le ak\le L\log_2(e(1+kD/L))
=O\!\left(r^2\log(2+k/r)\right).
```

For $1\le r\le n$, first use $\log(2+k/r)=O(\log n)$ to obtain $r=\Omega(n)$. The same conclusion already holds for $r\gt n$. Now $\log(2+k/r)=O(\log\log n)$, proving (1).

The matching graph has $O(m)$ vertices and $O(m^2)$ labeled edges. Elimination and leading monomials are dimension arguments over formal variables. The common auxiliary score is chosen after the map and face and may require arbitrary real scale. This is an exact nonuniform necessity theorem. It makes no approximation, bit-time, circuit depth, or uniform formulation claim.
