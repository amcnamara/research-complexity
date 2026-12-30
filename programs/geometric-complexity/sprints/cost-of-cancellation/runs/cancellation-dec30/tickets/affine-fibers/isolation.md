# A common face can isolate many prescribed vertices in different polytopes

**Author lemma.** Write $p(x)$ for the binary singles and pair products, and $C_n$ for their convex hull. Assign **each** binary word $x$ a polytope $P_x$ with $p(x)\in P_x\subseteq C_n$. The polytopes may repeat and may have fractional vertices. For each $x$ require a cover by at most $K\ge1$ rectangles of the positive entries of every finite table of valid affine slacks against points of $P_x$. Rows need not be tight. A rectangle is a row set times a column set, all its entries positive. The cover may depend on the table.

Then for $h=\lceil16\log_2(2nK)\rceil$, some binary $h$ by $n$ matrix $A$, integer vector $b$ and family $X$ satisfy

```math
\begin{aligned}
|X|&\ge 2^{n-1}/(n+1)^h,\\[0pt]
Ax&=b,\qquad P_x\cap F(A,b)=\{p(x)\}\qquad(x\in X),\\[0pt]
F(A,b)&=\mathrm{conv}\{p(y):y\in\{0,1\}^n,\ Ay=b\}.
\end{aligned}
```

Indeed the last hull is the zero face of the expected squared norm of $Ay-b$. Throughout, evaluating a quadratic on a point of $C_n$ means replacing $y_i^2$ by $y_i$ on words and extending affinely. Equivalently, take its expectation in **any** word distribution giving that point. These are ordinary real equalities.

For $\log(2K)=o(n/\log n)$ the family has size $2^{n-o(n)}$ and shatters at least $\lfloor n/4\rfloor$ coordinates for sufficiently large $n$. Otherwise [Sauer, Theorem 1](https://doi.org/10.1016/0097-3165%2872%2990019-2) bounds its size by the binomial sum through $n/4$, at most $(4/3)^n3^{n/4}$ by weighting by $3^{-j}$ at level $j$.

## Vary a column of the equations

Fix $x$ and draw $A$ with independent fair entries. If a different point of $P_x$ lies on $F(A,Ax)$, it has a distribution on words $Y$ satisfying $A(Y-x)=0$ almost surely. For some $i$, this distribution has positive probability that $Y_i\ne x_i$.

Fix $i$ and **all columns except column** $i$. Call the set of rows with a one in that column $B\subseteq[h]$. Define, independently of $B$,

```math
v(Y)=Y_i-x_i,\qquad u_l(Y)=-\sum_{j\ne i}A_{lj}(Y_j-x_j).
```

Call $B$ bad if a distribution as above exists changing $i$ with positive probability. Choose one witnessing point of $P_x$ and distribution per bad $B$, once for all tests. Every supported word satisfies $u_l=\mathbf 1_{l\in B}v$. For **every** $D\subseteq[h]$ the slack of a valid affine inequality on $C_n$ at this point is

```math
\mathbb E_B\!\left[\left(\sum_{l\in D}u_l-v\right)^2\right]
=(|D\cap B|-1)^2\,\mathbb E_B[v^2].
```

The left side uses the **same row** whatever the pivot column. The last factor is positive, even if arbitrarily small. Thus a $K$-rectangle cover works for the predicate $\lvert D\cap B\rvert\ne1$ against the bad family.

If that family shatters $j$ coordinates, restrict to rows there and choose one column per trace. Of the $3^j$ disjoint pairs, a rectangle avoiding singleton intersections covers at most $2^j$ by [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Hence $j\le\log_{3/2} K\le h/8$. This use of shattering follows the [reviewed fixed-bit count](https://github.com/amcnamara/research-complexity/blob/5b4c4a34c3cb5082261f5b9682efb0351b181f14/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-transfer/review.md#restrict-before-counting). Here the columns being counted are choices of an equation coefficient vector. The witnesses may all be nonvertices.

By Sauer the conditional probability of a bad column is at most

```math
2^{-h}\sum_{j\le h/8}\binom hj
\le 2^{-h}(4/3)^h3^{h/8}
\le 2^{-h/4}.
```

A union bound over $i$ gives failure probability at most $n2^{-h/4}\le1/2$ for this $x$. Averaging gives a single $A$ good for at least half the words. There are at most $(n+1)^h$ values of $Ax$. Use the largest good class. No demand has been made that $A$ work for all original words.

## Why the choice of points matters

In the mixed matching model of the [earlier review](https://github.com/amcnamara/research-complexity/blob/5b4c4a34c3cb5082261f5b9682efb0351b181f14/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-transfer/review.md), take eight labels, no thirds, all bits pinned to zero, pairs forbidden and all rows but one pinned to exit one. These simultaneous fixings give a face by summing their nonnegative deficits. The remaining row can exit anywhere. Map exits one through four to $p(00),p(01),p(10),p(11)$, exit five to $(p(00)+p(11))/2$ and the rest to $p(11)$, extending linearly on the exit indicators. The image is $C_2$. One pattern of third bits serves every word. Even generators can go to nonvertices. Breaking ties before a common restriction can discard needed words.

On this face the only varying source coordinates are one-hot. Three selected coordinates cannot supply the three ones of $p(11)$ while also separating $p(01)$ and $p(10)$. Thus the all-ones argument for selecting coordinates fails at the first attempt to charge one source entry per output one. Likewise the earlier tree count needs distinct incident links between disjoint connected copy groups. An affine readout need not exhibit those groups. The example concerns the logic of those inferences, not asymptotic sufficiency.

## Formal scope

[Pivot.lean](Pivot.lean) imports the [pinned counting module](https://github.com/amcnamara/research-complexity/blob/ba12fc3c5e637c344a42e707c530ef53d5877021/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/Buckets.lean). `evaluate` proves the test identity before squaring. `pivot` takes the tied supports, one changed word per support and a cover of the nonzero-witness predicate. It proves the bound by the number of subsets with $3^j\le K2^j$. The equivalence with positive expectation on finite supports, application to affine slacks, probability estimates and geometry are hand arguments. From the repository root run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/affine-fibers
sh "$d/verify.sh"
```

With Lean 4.19.0 and the sibling mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors, `#print axioms` lists `propext`, `Classical.choice` and `Quot.sound` for each theorem. Independent review and priority remain open.
