# Minimization cannot hide the checked rounding decisions

**Author result.** Use $n$ selectors and $n$ payload labels per side, $N=3n$ in the [chord construction (12)–(17)](../overlapping-columns/chords.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. The smaller problem keeps $s$ of each, with $s$ a constant fraction of $n$. Use the [fractional prices](../../reports/2026-12-30-093827-hidden-payments.md) at `1c7abd7e9dd893c5ed20c993b38329caf076f9e7`, with fixed $0\lt\delta\le1/128$ and common $P\gt n^2(1+\delta)$. The weights are in $[1-\delta,1+\delta]$. At each selector, independently split each weight between its two ends and retain the totals $`b_{iv}`$.

For a smaller price $w$ allow larger prices $v$ by any fixed system of linear inequalities and equations in $w,v$ and auxiliary variables. The allowed set at each $w$ is nonempty. Require

```math
 F(w)=\min_{v\ \mathrm{allowed}}h_Q(v)                              \qquad (1)
```

to be finite. A good completion belongs to the retained family and preserves all active word losses. In the coordinate embedding with other bits zero this forces the active totals to copy exactly. Use a word with one selector and one payload bit to read each such total. This test permits arbitrary variations of the spare payments and weights. Even legal points outside the retained family participate in the minimum.

## Quantitative conclusion

Use the original common grid of step $\eta=1/(4096N)$, phase $0\le\theta\le\eta$ and any positive margin $\mu$. Allow the phase computation and margin to change. For the initial total $b$ the index $j$ at a good point satisfies

```math
       j\eta+\mu\le b-\theta\le (j+1)\eta-\mu .                     \qquad (2)
```

Use the [gate height](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` including the [checks in step 1](../dense-mixtures/thresholds.md#a-short-certificate-for-all-selectors-together) on the clipped binary decisions. Write $H$ for its polytope in the normalization there. Suppose

```math
           h_Q=M h_H+h_{Q_0},\qquad M\gt0,                           \qquad (3)
```

where $Q_0$ is arbitrary. It suffices that (3) hold on the allowed fibers. The original addition uses $`Q_0=\{0\}`$. This covers every extra Minkowski summand, including ones of unrestricted cost, and every refactorization of this same support.

Fix a tied wing with $k$ free selectors and $p$ ordinary left labels and put $d=kp$. For some smaller price $w$ on that cube **every good completion** satisfies

```math
               h_Q(v)-F(w)\ \ge\ M d/2.                            \qquad (4)
```

A price admitting no good completion also defeats the transfer. At any fixed tolerance strictly less than (4), the uncovered set contains a relatively open neighborhood in the cube by the closedness argument below. The statement uses one distinct validation gate per chosen decision as in the unrolled binary searches, counting each physical gate once. More precisely, for the common phase there is such a price even on the diagonal of **each** product of whole grid cells inside the cube. Replace $d$ in (4) by the sum of the Hamming distances between the two adjacent index codes for the respective cells. In the usual fixed-offset binary coding, one can choose cells giving $\Omega(d\log N)$ differing checks. These estimates concern the specified gate normalization. The strict impossibility of exact coverage needs no uniform lower bound on coefficients across sizes.

## The cost of mixing

Recall that gate $i$ is a maximum of two linear forms $`L_{it}`$ in the price and earlier gates, at unit scale with constants read from the penalty. Write $u_i$ for the lifted variable, $`u_i\ge L_{it}`$. In the parent construction the cost is $c\cdot u$. For each dual presentation of a point $z\in H$,

```math
 c\cdot u-v\cdot z=\sum_{i,t}p_{it}(u_i-L_{it}),\qquad\space
 p_{it}\ge0,\quad\sum_t p_{it}\ge1\ \text{for each }i.              \qquad (5)
```

Indeed if the coefficient of $u_i$ in a later form $`L_{jt}`$ is $`B_{jti}`$, choose $`c_i=1+\sum_{j\gt i}\max_t|B_{jti}|(2c_j-1)`$ backwards. In the dual $`\sum_t p_{it}=c_i+\sum_{j\gt i,t}B_{jti}p_{jt}`$ lies between $1$ and $2c_i-1$ by induction. Sending the mass to a maximizing input gives equality of cost and support at every exact evaluation. This includes any choices at a tie.

At a good completion each checked bit $b'$ is zero or one and the check is $-\min(b',1-b')=\max(-b',b'-1)=0$. Average exact traces over any finite distribution of good completions at **one** $w$. The mean price is legal by convexity and the mean trace is feasible for the gate inequalities. It need not be a good trace. At this check its output is zero and its two slacks are $\bar b'$ and $1-\bar b'$. Take a dual maximizer in (5) at the mean price. Convexity of the remaining support gives

```math
 \mathbb E h_Q(v)-F(w)\ \ge\ \mathbb E h_Q(v)-h_Q(\mathbb E v)\space
 \ \ge\ M\sum_{\mathrm{checks}}\min(\mathbb E b',1-\mathbb E b').    \qquad (6)
```

In particular **all** good minimizers at the same price agree on every checked bit. This conclusion concerns even discontinuous choices of either optimizer. A positive cost for each checked switch suffices, with its own coefficient replacing the unit lower bound in (5).

## Forcing simultaneous changes at tied prices

Use the [guarded cube](../overlapping-columns/ties.md) with any fixed nonuniform weights, arbitrary fixed core payments and prescribed ordinary left subsets at the free selectors. At each selector place its subset and right guard $y$ first, the ordinary right labels next, the remaining left labels and right guard $z$ last. Crossing weights pay the later block. Independently vary the amount to each ordinary left label on its edge to the guard in the **same** block from $(1-\delta)/4$ to $(1-\delta)/2$, paying the rest to the guard. Use strict splits on any remaining internal edges. Each cut consisting of the first block and all but one ordinary right label has zero loss. All its crossing edges pay outside. The $d$ indicated left totals vary independently in intervals of fixed positive length. All other visible entries are affine on this cube. Thus $d=\Theta(n^2)$ is possible even with one wing held fixed.

For a fixed tolerance $\tau\ge0$ consider the good completions with $h_Q(v)\le F(w)+\tau$. For every fixed index pattern their projection onto the cube is closed. Indeed the price family is a polytope by projection of the fractional payment system. The retained family is a finite union of polyhedra by the positive margins, piecewise linear phase and bounded ranges. Intersecting with the specified checks and loss equalities preserves this form. The epigraph in (1) is a polyhedron by projection, using all vertices of $Q$ just to prove this fact. On the cube $F$ is the maximum of finitely many affine functions by reading the lower bounds on height there. Hence the tolerance condition again uses a finite union of polyhedra, and linear projection preserves this property, even for unbounded auxiliary fibers. These descriptions are for the closedness argument only. An uncharged restriction by such a union inside (1) would invalidate the proof.

Choose a whole cell $[a_i\eta,(a_i+1)\eta]$ inside each independent interval. Write the corresponding total as $(a_i+t_i)\eta$, $0\le t_i\le1$. The only possibilities under (2) are $a_i-1$ and $a_i$. The upper index occurs exactly when $t_i\eta\gt\theta$ at a good point. The low and high faces force the low and high choices respectively, including at extreme phases.

For the common phase, put all $t_i=t$. There are only two patterns anywhere on this diagonal. If good completions within tolerance cover it, the two closed projections must intersect by connectedness. Mix the two witnesses there equally. Each differing bit in a fixed encoding contributes $M/2$ in (6). Thus $\tau$ is at least $M/2$ times the number of such checks. Each adjacent pair differs somewhere. In fixed-offset binary search choose $a_i$ with shifted index a multiple of $`2^{\lfloor\log_2 N\rfloor}`$ in each interval. There are enough consecutive cells since the interval length is $(1-\delta)/4$ and the grid step is $1/(4096N)$. The low bits all flip. The count refers to these actual binary tests, with no uncharged decoding assumption for other encodings.

To get a single price attaining the stated bound, take tolerance $B$ equal to $M/2$ times the number of differing checks. If the closed sets fail to cover, the conclusion follows there. Otherwise take a point of their intersection. Every good witness there has an opposite witness of excess at most $B$. Their excesses sum to at least $2B$ by (6). Thus every good witness at this point has excess at least $B$.

## Separately chosen phases

For phases varying even by coordinate, retain the same common step, checked adjacent codes and closedness. For every $\tau$ strictly below the bound, again some price has no good completion within $\tau$. To see this, if the patterns covered the cell, label their closed projections by the binary vectors of low and high choices. Each face is covered by labels in that face. For any interior target $u$ of the unit cube there is a point where the convex hull of the available labels contains $u$. This is the vertex case of the polytopal KKMS theorem, for example [Frick and Zerbib, v2, Theorem 1.1](https://arxiv.org/pdf/1710.07722v2#page=2) with identical covers, the cube translated by $-u$, each vertex assigned to itself, and other sets empty.

Directly, triangulate the cube with mesh tending to zero. Label each vertex by any available pattern and interpolate affinely on each simplex to obtain a face-preserving map $f$ into the cube. The coordinatewise clipping of $x+u-f(x)$ into the cube has a fixed point by Brouwer. Such a point is interior by the face condition and satisfies $f(x)=u$. Extract a limiting point with a constant set of labels on the chosen simplices along a subsequence. All those labels occur at the limit by closedness. Taking $u$ the center, average a witness per label with coefficients realizing this target. Every differing bit between the adjacent codes averages to one half. Apply (6). This version only asserts the lower bound on the **supremum** of minimum good excesses.

The exact obstruction also needs no explicit validation penalty if the entire lifted test is polyhedral, minimizes a linear height and forces a finite-valued linear readout at every accepted exact-height point. Indeed two such tied witnesses can be interpolated at the same smaller price. The height stays minimal and every linear acceptance condition persists, so the readout is constant on the segment. For this variant use the closed projections of the accepted exact witnesses and require the readout to recover the same good indices. It suffices that exactness holds throughout the segment by the lift, even when retained membership itself is imposed only at its ends. This observation does not assert that an arbitrary numerical table carries those readouts.
