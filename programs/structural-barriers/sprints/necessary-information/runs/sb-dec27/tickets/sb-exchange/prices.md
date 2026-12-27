# A strict slice bound and the first binary control

Fix $t\ge3$, $p=t+1$ and $M=2^p$. Use the [parent model and continuous optimum](../sb-residues/faces.md#from-a-supplier-partition-to-permitted-types) at `f0c7acc964c13774db597485db9cf67fb87c585a`. At most $M$ arbitrary products must cover every word. The minimum maximum side size is $K$, the minimum common report length is $Q$, and $\lambda$ minimizes normalized maximum side size with real symbol masses. Put

```math
k=2^t-1,\qquad l=2^{t-1}-1,\qquad D=k^2+k+1 .
```

**Candidate bounds.** For every alphabet size $h$ and entry length $b$,

```math
\frac{k+1/D}{M}\le\lambda\le\frac{k}{M-1},\qquad
b\lceil h\lambda\rceil\le bK\le Q\le b\left\lceil\frac{hk}{M-1}\right\rceil . \qquad (1)
```

If $\lambda=k/(M-1)$ the two optimized bit prices agree at **every** size. For $M=32,t=4$ the bounds on $\lambda$ are $113/241$ and $15/31$. A persistent penalty there requires

```math
\frac{469}{1000}\lt\lambda\lt\frac{15}{31},\qquad b=1 . \qquad (2)
```

The projection lower bound in (1) applies even to parts of the unit cube with measurable one-dimensional projections. Enlarge each part to the product of its projections and take the masses of the label membership types in each axis. Every selection of positive-mass types has nonempty intersection by choosing representatives.

## The orbit at the upper endpoint

Use starts $`(i,2i,\ldots,2^{t-1}i)`$ modulo $n=M-1$, for all $n$ choices of $i$. This is the orbit of [Rotem, Schejter and Slomka, v1, Proposition 2.7 and proof](https://arxiv.org/pdf/2410.12021v1#page=10) with multiplier two. They cover a torus by open cubes of side one half. Evaluating on the grid in units of $1/n$ gives the discrete offsets $1,\ldots,k$. Here is a discrete verification.

Before coordinate $j+1$ keep $2^{t+1-j}-1$ possible scaled starts $2^j i$ separated cyclically by at least $2^j$, initially all residues. The permitted interval of starts has $k$ positions. Its complement has $2^t$ positions and holds at most $2^{t-j}$ of the candidates. Retain $2^{t-j}-1$ consecutive candidates in the permitted interval. Doubling separates consecutive retained starts inside the interval by at least $2^{j+1}$. With at least two retained starts, the arc from last to first through the complement before doubling crosses $2^{t-j}+1$ old spacings since it passes all discarded candidates. Its length is at least $2^t+2^j$. After doubling the internal span, the wrap gap is at least $2(2^t+2^j)-n\gt 2^{j+1}$. With one start no spacing is needed. One remains after the last coordinate.

Pull each interval back along $x\mapsto\lfloor nx/h\rfloor$ on zero-based indices. Each side is a cyclic interval of length at most $\lceil hk/n\rceil$ by differencing ceilings. The [parent cyclic matrix argument](../sb-array/square.md#square-proof) gives one common report of that many entries, with no label sent to the reader. This replaces **all** axes by a single admissible profile whenever the width matches. Normalization and the need to report all patterns on each side give the lower bit inequalities.

## Counting excess above the slice bound

A type in one coordinate consists of the labels using a given symbol. An admissible profile allows a family of types per axis such that every tuple of allowed types has a common label. The upper bound allows us to work below $1/2$. Fixing a type leaves a cover on its labels in one fewer dimension. Fixing types in two axes leaves a cover on their intersection in two fewer. As in [Kopparty and Sha, v1, Theorem 3.6](https://arxiv.org/pdf/2410.22040v1#page=8), starting at one and iterating $a\mapsto\lceil a/\lambda\rceil$ increases $a$ to at least $2a+1$. Thus

```math
|S|\ge k,\qquad |S\cap T|\ge l\quad\text{for different axes},\qquad M\lambda\ge k .
```

These inequalities apply also to types used only as constraints. We count **which pairs** exceed the second minimum.

Within one optimal profile close each family upward. This preserves admissibility and its minimum maximum load $\alpha$ in each axis, since supersets can also be shrunk back. At optimum make every load exactly $\alpha$ by adding each slack label to enough type mass, splitting masses as needed. Minimize the common load on this equal-load polytope and take a vertex. If there are $r$ distinct membership rows among labels on the support, the vertex uses at most $r$ types. Indeed with $s$ positive masses and the load variable, only normalization and the $r$ distinct load equations constrain the $s+1$ variables locally, and $0\lt\alpha\lt1$. A nonzero null direction would give a segment through the vertex. In particular $s\le M$.

For a binding coordinate with $c$ labels tied on the original optimal face, padding preserves the tie. Shrinking any padded optimum to the original types gives an old optimum, and each of the $c$ labels already has its maximum allowed mass there. No positive-mass padding could have added any of them. Thus $s\le M-c+1$.

For axis $X$ write $x_S$ for its chosen masses and set

```math
e_X=M\alpha_X-k,\qquad
d_X=k\alpha_X-l=\frac{1+k e_X}{M},\qquad
E(S,T)=|S\cap T|-l .
```

Here $k^2-Ml=1$. Types larger than $k$ have total mass at most $e_X$ because the average size is $k+e_X$. For any type $S$ of size $k$ in another axis the average of $E(S,T)$ over $T$ in $X$ is exactly $d_X$.

## Small excess forces a contradiction on three axes

Assume $\lambda\lt(k+1/D)/M$, so every $e_X\lt1/D$. For any type $S$ of size $k$ in $X$, some type $T$ of size $k$ in a different axis $Y$ must have $E(S,T)\ge1$. Otherwise all excess would come from larger types, giving $d_Y\le(k-l)e_Y$, contrary to $D e_Y\lt1$. Averaging against $T$ back in $X$ gives $x_S\le d_X$. Each label must occur on at least $k$ types of size $k$, since

```math
(k-1)d_X+e_X\lt\alpha_X
```

by the same inequality $D e_X\lt1$. Counting incidences gives at least $M$ types of size $k$. The vertex bound forces exactly $M$, with no larger ones. Now $e_X=0$ and $d_X=1/M$, so all weights are equal. Every label occurs exactly $k$ times.

Take three axes with type-by-label incidence matrices $A,B,C$. The matrix $AB^{\mathsf T}-lJ$, where $J$ is all ones, is a nonnegative integer matrix with all row and column sums one. It is a permutation matrix, and so is $AC^{\mathsf T}-lJ$. Reorder the rows of $B,C$ separately to make both permutations identities. Since $I+lJ$ is invertible over the reals, $A$ is invertible, giving $B=C$. But then $BC^{\mathsf T}$ has diagonal $k\gt l+1$, impossible for another such cross pair. This proves (1). The step uses three distinct axes. For two axes the cyclic square with eight labels at width $3/8$ has exactly the required pair matching.

## A small support costs more

Let $X$ be binding and use its padded vertex. In $Y$ use equal loads $\lambda$ by further padding if necessary. Write $e=M\lambda-k$ and $d=k\lambda-l$. Call a type of size $k$ in $X$ heavy if $x_S\gt d$, and let $H$ be their total mass. No such type has any excess against a type of size $k$ of $Y$, by integral excess and the average $d$ against that type. Each heavy type has average excess $d$ against the whole of $Y$. For a larger type $T$ of $Y$ the contribution from heavy types is at most the total $`d+\lambda(|T|-k)`$. Consequently

```math
H d\le (d+\lambda)e . \qquad (3)
```

This uses no bound on the support of $Y$. If $s$ bounds the support size of $X$, the remaining types of size $k$ have mass at most $d$ each. The following tests are necessary.

| Case | Required mass |
|---|---|
| $H=0$ | $1\le sd+e$ |
| $H\gt0$, $e=0$ | Impossible by (3) |
| $H\gt0$, $e\gt0$ | $1\le H+(s-2)d+e$ |

The last line reserves one type for a heavy minimum and one for a larger type. For $M=32$ and $\lambda\le469/1000$ we have $0\le e\le1/125$, $d\le7/200$ and $H\le72/625$ by (3). For $s\le27$ even the larger of $27d+e$ and $H+25d+e$ is strictly below one. Thus every group in every binding coordinate has at most five labels in that range. The [parent small-group argument](../sb-residues/four.md#two-ways-to-make-the-residual-price-exact) and [finite comparison](../sb-residues/faces.md#the-finite-comparison) imply eventual equality. For larger entry lengths their outside count already gives $c\le9$ while failure requires $c\ge2\cdot2^b+2$. This proves (2).

## Coverage

[Excess.lean](Excess.lean) checks `charge`, the weighted double count in (3) given its row and column inequalities, `threshold`, the two implications of $De\lt1$, and `control`, the numerical mass contradiction at support size 27. All use `propext`, `Classical.choice` and `Quot.sound`. The vertex, cross matrix and array arguments are hand proofs. [excess.py](excess.py) checks the discrete orbits through five axes, normalizing the first input to zero and merging identical survivor sets, the pullbacks through $h=2n+1$, the two-axis exception and rational samples of the thresholds. Run `python3 -B excess.py`. These tests check constructions and arithmetic, with no enumeration of the general onset bound or proof of optimality in the open interval.
