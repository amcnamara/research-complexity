# A counting proof for dimension three

**Candidate theorem.** The [true mean dominates the all-receiver redraw](fibers.md) in binary dimension $K\le3$ for arbitrary $N,L$ and all independent erasure probabilities. It holds already conditional on any vector of counts $m_i$, with the reception sets independently uniform given their sizes. The [common order of success probabilities](ordered.md#what-already-fails-at-dimension-three) can fail at dimension three. Here the order is on ratios of counts of subsets, which suffices by [the Fourier comparison](responses.md#a-sufficient-condition-for-the-other-profiles).

## Counting with an extra compulsory position

For sequences with nonnegative coefficients write $A\preceq B$ if

```math
A_j B_k\ge A_k B_j \quad\text{whenever }j\lt k.
```

We identify a polynomial with its coefficient sequence. The right polynomial puts relatively more weight at larger sizes. For nonzero polynomials positive on a single interval of indices this is equivalent to both endpoints shifting weakly to the right and the adjacent ratio comparisons on the overlap. Indeed the latter multiply to compare any two indices of the overlap. This order is transitive on such polynomials. We ignore zero summands and treat an identically zero side directly. Holding either side fixed, nonnegative sums on the other side preserve the inequalities.

Let $V$ be a binary vector space of dimension at most two. There are compulsory vectors and a finite list of optional positions with nonnegative weights. Each position has a specified vector or supplies an independent uniform vector in $V$. Similarly the compulsory list may contain a fixed number of independent uniform vectors as well as specified ones. Define

```math
A(x)=\sum_{J}x^{|J|}\left(\prod_{j\in J}w_j\right)\Pr(\text{the compulsory list and the positions in }J\text{ span }V).
```

For an extra compulsory vector $v$, let $B(x)$ be defined in the same way, still counting just the optional positions. We claim

```math
A\preceq xB. \qquad (1)
```

In fact $A_m B_m\ge A_{m+1} B_{m-1}$ holds coefficientwise in the optional weights. Delete zero weights. If $A$ is nonzero and the compulsory list has fixed rank $u$ and $r$ random vectors, its first successful size is $\max(0,\dim V-u-r)$. Select independent optional fixed vectors modulo the compulsory fixed span up to the required number, and fill any remaining shortage with optional random vectors. Each random vector can supply one prescribed direction with positive probability. The same argument applies after adding $v$, which increases $u$ by at most one. The largest successful index is the total number of optional positions in either polynomial. Thus the adjacent comparison proves (1).

### Coefficientwise comparison

Take $v$ fixed first. In each product expand both factors with **independent draws** of their random vectors. Group terms by the positions used twice and the positions used just once. They carry the same weight monomial in both products. Suppose the single positions number $2a$. For the first product they split $a,a$ and for the second $a+1,a-1$. If $a=0$, only the first product contributes.

Add all positions used twice to the compulsory list. We now have a fixed common span $U$ and $t$ compulsory uniform vectors drawn independently on each side. Reveal the vectors for all single positions before splitting them. Each such position is used on only one side, so this has the right law for every split. Let $E$ be the list of their $n$ nonzero positions and $z=2a-n$ the number of zero positions.

For any sublist of positions $S\subseteq E$, let $G(S)$ be the probability of spanning with $U$, the rows of $S$ and the $t$ uniform vectors. Let $H(S)$ be the corresponding probability with $v$ also compulsory. Set

```math
Q_j=\sum_{\substack{S\subseteq E\\ |S|=j}}G(S) H(E\setminus S),\qquad d_j=\binom z{a-j}-\binom z{a+1-j}.
```

The required difference for this grouping is $\sum_{j=0}^n d_j Q_j$, since the zeros have no effect except on sizes. Take binomial coefficients to be zero outside the allowed range. Binomial symmetry gives $d_{n+1-j}=-d_j$ and $d_j\ge0$ for $2j\le n+1$. Keep the nonnegative unpaired term at zero. For the rest it suffices to prove

```math
Q_j\ge Q_{n+1-j}\qquad (1\le j\le(n+1)/2). \qquad (2)
```

For $k\ge3$, among any $k$ nonzero positions at most one can be essential to their joint span with $U$. Otherwise two essential vectors form a basis of a plane and every other vector lies in the intersection of the two complementary lines, hence is zero. For each of at least $k-1$ deletions, $G$ stays unchanged and transferring the position to the other side cannot decrease $H$. Each smaller sublist has at most $n-k+1$ preimages. Thus

```math
(k-1) Q_k\le(n-k+1) Q_{k-1}\qquad (3\le k\le n).
```

Consequently $Q_j/\binom{n-1}{j-1}$ is nonincreasing for $2\le j\le n$. The two binomial denominators match at the paired indices in (2).

For $j=1$ assume $n\ge2$. If the dimension remaining after $U$ is at most one, the deletion argument also holds at $k=2$, proving the comparison. Otherwise $U=0$ in dimension two. If $t=0$, $H(\varnothing)=0$ so $Q_n=0$. For $t\ge1$ put $b=1-2^{-t}\ge1/2$. A nonempty sublist spans with the random vectors with probability at least $b$, since one nonzero row leaves just one dimension. Also $H(\varnothing)\le b$ because $v$ supplies at most one dimension. Therefore $Q_1\ge n b^2\ge b\ge Q_n$. This proves (2) and then (1). Averaging the extra vector $v$ proves the claim also for an independent uniform extra vector.

### Consequences of the order

* Taking $v=0$ gives $A\preceq xA$, the ordinary log-concavity comparison.
* Adding an optional position of weight $w\gt0$ changes $A$ to $A+wxB$, weakly to the right by (1).
* Making that position compulsory and still counting it changes $A+wxB$ to $wxB$, again weakly to the right. Adding a new compulsory position counted in the size changes $A$ to $xB$.

These comparisons can be iterated with fresh compulsory randomness and shifted by a common power of $x$. In the application below every intermediate is nonzero because the initial list already has a spanning realization.

## From a plane to the coefficients in three dimensions

Work at any stage of [the one-row argument](responses.md#one-fresh-row). We have a fixed spanning list $X$ in binary dimension $K\le3$, a current uniform row $y$ and $t$ more fresh uniform rows. Let $D_m$ be the expected number of spanning $m$-subsets of this list including all positions as candidates. Thus $D_m=\binom Nm\mathbb E F_m$. For a nonzero normal $u$, put $W=\ker u$. Let $A(x)$ count spanning sets in $W$ using

* the fixed rows of $X$ lying in $W$ with unit weights,
* $t$ optional fresh uniform rows in $W$ with weights $1/2$.

The magnitude at $u$ in the normalized Fourier expansion of $F_m$ is

```math
a_m(u)=\frac{A_{m-1}}{2D_m} . \qquad (3)
```

Indeed, given all other rows, only samples using $y$ with the other selected rows spanning exactly $W$ contribute to that coefficient. Such a sample contributes $-1/2$ before normalization. Each selected fresh row other than $y$ must lie in $W$, explaining its weight. If $A=0$ all these magnitudes vanish.

We show $xA\preceq D$. Expand $D$ by the selected rows **outside** $W$, now regarding $y$ as one of the $t+1$ interchangeable fresh rows. At least one outside row must be selected. Fix the selected outside indices, with $b$ fixed and $z$ fresh rows there. Each selected outside fresh row costs a factor $1/2$ and has the uniform law on the other coset. The other fresh indices are either unselected or selected inside $W$, exactly optional positions with weights $1/2$. Choose a pivot among the selected outside rows. Full span is equivalent to spanning $W$ by the selected inside rows and all the differences of the other outside rows from the pivot. This is row elimination.

* If $z\ge1$, take a fresh outside pivot and condition on its value. The other $z-1$ fresh outside differences are independent uniform in $W$. The $b$ fixed outside differences are specified vectors of $W$. Starting with $xA$, make $z-1$ of its $t$ optional fresh positions compulsory and counted. Add $b$ new compulsory counted differences. The number of optional fresh positions left is $t+1-z$ as required.
* If $z=0$, use a fixed outside pivot. Add one optional fresh position of weight $1/2$ to the inside list and add $b-1$ compulsory counted differences.

In either case the initial $x$ counts the pivot, and fixed positive factors independent of degree do not affect the order. By (1) each resulting polynomial is weakly to the right of $xA$. Summing them and averaging the pivot proves the claim. Hence (3) is nonincreasing with $m$ whenever $D_m\gt0$.

Apply [the reciprocal Fourier argument](responses.md#a-sufficient-condition-for-the-other-profiles) with the smallest count among the leaves, keeping all the counts. This proves positive product correlation at every exposure. The [minimum receiver comparison](center.md) then gives $T\ge R$ conditional on the counts and after averaging them. Infeasible profiles give zero on both sides.

## Scope of the argument

The reduction from (1) in dimension $K-1$ to (3) in dimension $K$ uses no rank-two assumption. In higher dimension a set of three nonzero rows can be a basis, with all deletions lowering its rank. Thus the simple deletion lower bound need not hold. A proof of (1) for all binary dimensions with these optional and compulsory positions would suffice for the full erasure comparison. Failure of (1) alone would not refute it.

## Checks and the Fourier step

[promotion.py](promotion.py) checks (2) on 1392 choices of dimension one or two, nonzero multisets through size eight, up to three common fresh draws per side and zero or nonzero $v$ up to change of basis. It verifies the deletion inequality and the comparison with up to eight zero positions. A separate 27 cases compare the padding formula to direct splits including zero rows and different fixed common spans.

[Spectrum.lean](Spectrum.lean) proves the reciprocal step of [the sufficient condition](responses.md#a-sufficient-condition-for-the-other-profiles) by a finite minimum argument in place of the geometric series. If $f=1-\sum_j a_j\chi_j$ and $b_i=\sum_y\chi_i(y)/f(y)$, the character product law and nonnegative character sums give

```math
b_i\ge\sum_j a_j b_{i+j}.
```

A negative minimum contradicts $\sum_j a_j\lt1$. Thus the $b_i$ are nonnegative. For $g$ with the same expansion and weakly larger subtracted coefficients we obtain $\mathbb E[g/f]\le1$. The zero character can have weight zero. The character hypotheses, the splitting and pivot arguments, and the passage to the full erasure law remain hand proofs.
