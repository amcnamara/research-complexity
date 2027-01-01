# Identical mixture supports can force exponential cost for every domination map

**Supervisor · mixtures-jan01 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** Independent structural test of the passage from a list of offsets to a physical body with all columns. The [earlier subtraction example](2027-01-01-residual.md) used a restricted price list. Here two nested rational polytopes of quadratic lift cost agree in support on **the whole mixture simplex**. Every extra vertex can be matched to a point of the smaller body which dominates it simultaneously. Yet every choice of matches requires exponentially many nonnegative factors for the differences, already on pure masks. The troublesome vertices can all win at one actual price.

This remains true after adding any common polytope. Consequently, given any paid physical input, both new tables admit separate full refits at additive quadratic cost. A proof that requires separate payment of the difference would fail on these inputs. This leaves the unrestricted minimum open.

## 1. Statement and coordinates

Use only the [direct known-winner family](../../../MODEL.md), $`r=\lfloor n/12\rfloor\ge12`$, $k=3r$, $`d=\binom k2`$ and $`D=n(n+1)/2`$. Let $w_A$ be the pair indicator of an $r$-mask and $w$ its average under any law. Read points in pair space with the positive dot product, realized by negating the label-pair slots in the ambient body. Single frequencies and mass are linear in pairs. Thus word losses are $`G(x)=w^\top a_x`$. At a pure price, mode $01$ with word set $V$ gives $`g(j)=1-j+\binom j2`$ for $`j=|A\cap V|`$. Zero wins everywhere. Use additional directions below only as geometric certificates.

We give $`Q\subset P`$ with $`\mathrm{xc}(Q)+\mathrm{xc}(P)=O(D)`$ and identical support on every $w$. For arbitrary nonempty polytope $R$ write $`P'=R+P`$ and $`Q'=R+Q`$. An ambient $R$ may be read by the same linear map, or kept in its original slots. For each vertex $p$ of $P'$ take any $`q_p\in Q'`$ satisfying

```math
 w_A^\top(q_p-p)\ge0\qquad\text{for every mask }A. \qquad (1)
```

Such points exist. The compact convex image of $Q'$ in the finite list of readings, plus the closed negative orthant, is closed and convex. A strict separator of the readings of $p$ from this set would be nonnegative and could be normalized to a mixture contradicting support equality.

Write $`T_W(w,z)=h_W(w)-w^\top z`$. Even restricted to the vertices maximizing at one specified anchor, every nonnegative matrix within entrywise $1/8$ of

```math
 T_{P'}(w_A,p)-T_{Q'}(w_A,q_p)=w_A^\top(q_p-p) \qquad (2)
```

has nonnegative rank $`2^{\Omega(r)}`$ or larger. The same holds if only contact at the anchor is required of the matches and the approximating matrix exists. Each column uses one point throughout the prices. We allow arbitrary real choices, hidden representations, and completely new factors for (2).

## 2. Two support functions

Fix a bank $B_0$ of $2r$ labels. Its complement is the anchor $`A_*`$. Put $`u=\lfloor r/2\rfloor`$ and set

```math
 p_i(w)=\frac{\sum_{j\ne i}w_{ij}}{r-1},\quad
 z=\frac{\sum_{i\in B_0}p_i}{r},\quad
 L=\sum_{i\in B_0}p_i-\frac{2\sum_{i\lt j\in B_0}w_{ij}}{r-1}.
```

For $s$ selected bank labels, $`z=s/r`$ and $`L=s(r-s)/(r-1)`$. The latter is at least one for a partial bank mask and vanishes at the endpoints. For each $`I\subseteq B_0`$,

```math
 z-\sum_{i\in I}p_i+\sum_{i\lt j\in I}w_{ij}+L\ge0. \qquad (3)
```

Indeed a bank mask gives $g$ of the hit count, the anchor gives zero, and a partial mask has $`z+L\ge1`$. Average to get (3) without restricting the support of the law.

In the following sums use only bank indices. Put

```math
 \ell=\frac4{3u},\qquad h=\frac{r-4/3}{2r-u},\qquad
 A_i=|p_i-\ell z|,\quad D_i=|p_i-hz|,\quad C_{ij}=4(A_i+A_j),
```
```math
 E=\sum_i\min(A_i,D_i),\qquad F=\sum_{i\lt j}[w_{ij}-C_{ij}]_+ .
```

We have $`u\ell+(2r-u)h=r`$ and $`h-\ell\ge1/4`$ since $`u\ge2r/5`$, $`h\ge5/9`$ and $`\ell\le2/9`$. On actual prices,

```math
 z\le16r(E+F+L). \qquad (4)
```

This is immediate if $`E\ge z/4`$. Otherwise assign each label to its nearer level, breaking ties arbitrarily, and let $I$ be the lower class. Summing the errors gives $`\big||I|-u\big|(h-\ell)z\le E`$, forcing exactly $u$ low labels. Their total frequency is at least $`4z/3-E`$. Their internal pair sum is at most $`F+4(u-1)E`$. Thus (3) gives $`z/3\le L+F+(4u-3)E`$, proving (4).

Define the two pieces by support functions on the whole pair space,

```math
 \begin{aligned}
 h_Q &=16r\left[L+\sum_i(A_i+D_i)+\sum_{i\lt j}\max(w_{ij},C_{ij})\right],\\[0pt]
 h_T &= z+16r\left[\sum_i\max(A_i,D_i)+\sum_{i\lt j} C_{ij}\right],\\[0pt]
 P &=\mathrm{conv}(Q\cup T).
 \end{aligned} \qquad (5)
```

Each summand is a maximum of at most five linear forms or a sum of a bounded number of these. Take the convex hull of the corresponding points for each maximum and add the pieces by product lifts. The last hull uses two weights summing to one and scaled copies of the bounded lifts. This charges $O(d)$ inequalities. The difference $`h_T-h_Q=z-16r(E+F+L)`$ proves support equality of $P,Q$ by (4). Every linear piece vanishes at the anchor, so **every point** of both bodies wins there.

## 3. Necessary differences at actual winning columns

For each $u$-subset $V$ of the bank let $w_V^j$ be the mean pair vector over bank masks having exactly $j$ hits in $V$, for $j=0,1$. Consider $`y_V=(4w_V^1-w_V^0)/3`$. Here $z=1$, $L=0$, the bank frequencies are $`\ell`$ on $V$ and $h$ elsewhere, and all pairs outside the bank vanish. Within the bank the entries for two, one and zero endpoints in $V$ are respectively

```math
 0,\qquad \eta_1=\frac{4(r-1)}{3u(2r-u)},\qquad
 \eta_0=\frac{(r-1)(3r-8)}{3(2r-u)(2r-u-1)} .
```

These follow by averaging the pair counts in each class. All lie in $[0,1]$. Thus $E=F=0$ since every pair touching a high label has $`C_{ij}\ge1`$. In particular

```math
 h_P(y_V)-h_Q(y_V)=1,\qquad y_V^\top a_{01,V}=-1/3. \qquad (6)
```

Choose $p_V$ maximizing $y_V$ on the anchor face of $P'$, taking a vertex there. By (1) the matched point is on the anchor face of $Q'$. These faces are the same old face of $R$ plus $P$ and $Q$ respectively. Its contribution cancels in the difference of their support values. Hence $`y_V^\top(q_{p_V}-p_V)\le-1`$. This works for any $R$ and any decomposition of a sum vertex. Repeated column selections cannot raise nonnegative rank.

## 4. Why the difference costs exponentially much

Write $`f_V(A)=w_A^\top(q_{p_V}-p_V)`$. Let $M$ be any nonnegative approximation as in (2), restricted to the bank and selected columns. Denote its column means on hit layers $0,1$ by $m_0,m_1$. By (6),

```math
 4m_1-m_0\le-3+5/8,\qquad m_0\ge2,\qquad m_1\le m_0/4.
```

Divide each column by its own $m_0$. On the two layers all entries of this normalized matrix are at most $2d$. To see this, restrict pair-linear functions to either layer for a fixed $V$. This space contains constants since total pair mass is fixed. Its orthogonal projector in Euclidean coordinates has constant diagonal by transitivity under permutations preserving $V$, hence diagonal at most $d$ divided by layer size. Cauchy–Schwarz applied to a projected coordinate gives $`\max g^2\le d\,\mathrm{mean}(g^2)`$ for a function in this space. For nonnegative $g$ this implies $`\max g\le d\,\mathrm{mean}(g)`$. Apply to $`g=f_V+1/8`$, between $M$ and $M+1/4$ on that layer. This bound does not require bounded coordinates in $R$.

Use [Braun, Fiorini, Pokutta and Steurer, Lemma 4, inequality (5)](https://arxiv.org/pdf/1204.0957v3#page=10). Put $`l=\lfloor r/4\rfloor`$. Embed a core of $4l-1$ positions and disjoint private pads of sizes $r-l$ and $u-l$ in the bank, possible since $`r+u+2l-1\le2r`$. Pull any nonnegative product $X$ in the normalized factorization back to two $l$-sets in the core by adjoining the respective pads. Extend the two functions by zero off the layer. The lemma with parameter $1/2$, averaged over uniform injections of the core and pads, gives

```math
 \tfrac12\mathbb E_0 X-\mathbb E_1 X
 \le \|X\|_{\infty,0,1}\,2^{-l/(64\ln 2)+O(\log l)}. \qquad (7)
```

Indeed, uniform injections make each resulting pair uniform conditional on its hit count. The norm sees only those two layers. Each product is bounded on both layers by $2d$ since the other products are nonnegative. The sum on the left is at least $1/4$, proving the exponential lower bound. For a fraction $`\beta`$ of the $V$'s, extending by zero columns gives $`\beta/4`$ in place of $1/4$.

## 5. Consequences and limits

* Given a physical table for $R$ of costs $a,b$, both extensions have lift cost at most $`a+O(D)`$ and joint width at most $`b+O(D)`$. Fix one decomposition of each sum vertex. Use the old word and vertex column by convex interpolation and add the new summand's **own** support deficit via its lift slacks. Finite attained dual values suffice even with unbounded fibers. This pays every loser and tie with fixed columns on the original continuum. One can even use the same old row coefficients and append both blocks for the union. Independently of any full input, the [checked bounded-pattern result](../tickets/om-check-patterns/review.md) at `ed91402ec` with four membership strings supplies an $O(D)$ input on all two-mask segments. That union already contains every pure row used above.
* The [facet test](2027-01-01-facet-shrink.md) also admits an adverse control for the [SWITCH direction criterion](../tickets/om-switch-outer/menu.md) at `27e22e849bc52a4ce636d1be046958f7c8f57c8a`. Add to any pair-space body an arbitrarily small positive multiple of the zonotope
```math
 Z=[0,\mathbf1]+\sum_{i=1}^d\sum_{\eta\in\{0,\eta_1,\eta_0\}}
 [0,e_i-\eta\mathbf1/\tbinom r2].
```
  It costs $O(D)$ and is full dimensional. Each $y_V$ becomes a marked facet normal. Indeed $`y_V^\top\mathbf1=\binom r2`$ and the generators using $`\eta=(y_V)_i`$ span its orthogonal hyperplane by projection along $`\mathbf1`$. Its exposed face in the sum thus still has codimension one. By (6) a word marks it. Any lifted polyhedron of directions nonnegative on all masks and having a negative pairing somewhere for each of these normals costs exponentially many inequalities. Choose a point per normal, scale its evaluation column to pairing $-1$, and apply Section 4 with zero error. A lift of size $p$ gives width at most $p+1$ by affine Farkas including a possible constant, and column scaling preserves that bound. For fraction $`\beta`$ this forces $`p+1\ge\beta\,2^{\Omega(r)}`$. This adverse control requires no comparison preprint. A general intermediate lift need not supply such directions.
* Common scaling preserves the exact rank claim. Scaling the added pair of bodies scales the noise allowance. A freely enlarged outer deficit alone changes (2), so the result does **not** settle asymmetric dilation in the [earlier criterion](2027-01-01-residual.md). It gives no growth bound beyond counting order for $B$ or the full lift price. Direct refitting and interaction across the added columns remain possible.

## Verification and disposition

Author argument. [Lean](MixtureDominance.lean) checks eight local statements on the bank penalty, level count, error and size estimates, maxima and cancellation. [Exact arithmetic](mixture_dominance.py) checks 169 laws at four sizes, 5,051 coordinate checks and 4,765 small layer entries. Geometry, averaging, duality and use of the external rectangle estimate are by hand. No independent verdict or priority claim. Compare the [prior subtraction record](2027-01-01-residual-prior.md). Retire a compulsory separate price for (2). A stronger test must allow a joint refit or gaps paid from the outer deficit.

```sh
run=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01
python3 -B "$run/reports/mixture_dominance.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$run/reports/MixtureDominance.lean")
node graph/github_math.cjs "$run/reports/2027-01-01-dominance.md"
```
