# All scalar wall contributions can go through one final maximum

WALL · Structural theorem for a supplied convex scalar graph · Author proof

**Claim.** Suppose a finite acyclic graph of arbitrary real signed affine operations and $G\ge2$ binary maxima computes a convex function $f$ on all of $\mathbb R^d$. There is another graph for exactly $f$ with $O(G^2)$ physical maxima in which **one fixed final maximum accounts for the entire jump at generic points of every scalar wall**. Every other gate contributes zero there under the [signed residual rule](result.md#charging-a-gate-after-opposite-signs-recombine), for either crossing direction. More precisely, the last two inputs are locally the two affine continuations across the wall. The earlier wiring through the variable radius below has zero net sensitivity there.

If the supplied graph has just one tied comparison at generic points of every scalar wall, $7G-2$ maxima suffice. This includes the size minimizers of [the chain control](chain.md). In particular the nonparallel jumps forced on $L$ different gates in every size minimizer can all be concentrated on one gate at linear cost. The full quadratic statement allows coincident switches, open ties, biases and arbitrarily many paths of opposite signs. For $G=1$ the original switch suffices if a wall exists.

A scalar wall is a relatively open codimension-one interface across which the scalar affine gradients differ. Generic excludes a finite union of codimension at least two in the price space. We make no assertion about individual jumps at higher ties. Equality of the functions there is exact. We work with an already supplied graph. This does not give such a graph for any target of unknown cost.

## Extrapolation

Use the positive-part form (2) of [the chain proof](chain.md#a-two-value-test-for-the-last-comparison) with slot differences $s_i$ and input rows $a_i$. There are finitely many formal affine forms for each $s_i$ by fixing a bit for each earlier maximum. Include even infeasible choices. Call the zero hyperplanes of the nonconstant forms the arrangement. Choose a direction $v$ transverse to all these hyperplanes. In a region avoiding them, all signals are affine and each comparison has strict sign or is identically tied, by induction.

We construct a continuous piecewise affine radius $\delta(x)\ge0$ by signed gates. Whenever positive it has the following property. On the segment $x+t v$ for $`|t|\le 2\delta(x)`$ the graph is affine on each side of at most one cut. The radius will be positive at generic wall points with the cut at $t=0$. At those points the four sample locations below will have neighborhoods of stable comparisons, allowing identical ties.

Use four fresh physical copies of the supplied graph and a single output maximum.

```math
\begin{aligned}
A_\pm(x)&=2f(x\pm\delta(x)v)-f(x\pm2\delta(x)v),\\[0pt]
f(x)&=\max(A_-(x),A_+(x)).
\end{aligned}
```

Each candidate underestimates by convexity at the midpoint. At least one half-segment is affine, so one candidate is exact. If the radius vanishes, both are exact. At a generic wall the two samples on each side have the same affine formula and stable choices there. By continuity they keep these formulas on a neighborhood of the center. In each candidate the two coefficients on the radius cancel exactly, leaving that side's affine continuation. The final switch thus carries the true output gradient jump.

For the gate-level assertion, each sample circuit on that neighborhood has strict comparisons or identical ties in its own input space. An identically zero difference there has zero gradient, so any consistent resolution gives the same affine gradient by induction. There is no local jump source inside these four copies. The only input from the radius calculation to the copies is the scalar $\delta$. On either selected branch its reverse coefficient is zero by the two equal affine slopes with opposite weights. Thus every possible source inside the radius calculation has zero collected contribution, even when comparisons there switch on the same wall. This distinguishes signed residuals from first switches, numbers of ties, and ancestor costs.

## A linear bound in the simple case

Let $H\ge1$ bound all absolute slopes along $v$ of all formal comparison forms. This bounds the variation of each $s_i$ per unit parameter on the line, by piecewise affinity and continuity. Take the second smallest $b$ of the $`|s_i(x)|`$, counting repetitions, and set $\delta=b/(3H)$. When $b\gt0$ all but at most one comparison are strictly fixed on the segment. The exceptional comparison has affine inputs there and can cut it only once. At a wall with one tie this comparison has nonzero transverse slope and cuts at the center. The sample locations are then strict. A repeated hinge can make this radius zero along a whole visible wall. The next section addresses that failure.

The original graph costs $G$, and $`|s_i|=2\max(0,s_i)-s_i`$ is free given the hinge. Keeping the two smallest entries takes one maximum for the first pair, then at most two per entry by taking the minimum and maximum of the old minimum and the new value and comparing the larger to the old second minimum. Use the sum to get the other output of a pair comparison. This costs $2G-3$. Add $4G$ for samples and one final gate. This simple implementation can have depth linear in $G$.

For the explicit $F_L$ graph one can take $v$ equal to one on the pool coordinates, $-1$ on $z$ and $-j-1$ on $y_j$. All nonconstant formal comparison slopes are nonzero and have magnitude at most $r+L+1$. The same gate remains responsible across all split neighborhoods, including the nearby individual walls. At the central simultaneous ties the radius can be zero.

## A radius for arbitrary coincidences

Retain $H$. Choose $R\gt0$ so any line parallel to $v$ meets distinct **parallel** arrangement hyperplanes at parameters separated by more than $4R$. For each parallel pair the separation is positive and independent of the starting point. There are finitely many pairs. If there are none take $R=1$.

Try the $G+1$ scalar candidates

```math
r=R\qquad\text{and}\qquad r=\min(R,|s_i(x)|/3)\quad(1\le i\le G).
```

For each candidate use the continuous guard

```math
C=\min_i\max(0,r-|s_i(x)|,|s_i(x)|-2r).
```

Only $C\gt0$ can produce a positive radius. Then $r\gt0$ and every slot difference is either small ($`|s_i(x)|\lt r`$) or large ($`|s_i(x)|\gt2r`$). On $`|t|\le r/H`$ all large comparisons keep strict sign. Freeze them at this sign and temporarily replace **all small positive-part outputs** by zero. Denote the resulting affine comparison gradients at the small indices by $n_i$. We want to accept only if their span has dimension at most one. This test will use affine operations and binary maxima even though the frozen choices vary with the input.

**Why this suffices.** On the open set of prices where those large signs stay fixed, the small preactivations equal their frozen affine forms plus fixed linear combinations of earlier small positive parts. This follows by eliminating the large gates in order. Hence all actual affine pieces of small preactivations there have gradients in the span of the $n_i$. More precisely, their formulas come from the formal choices with these large bits, so every possible nonconstant zero plane there belongs to the arrangement and has normal in this span. If its dimension is at most one, all such planes are parallel or identical. The parameter interval has length $2r/H\lt4R$. At most one distinct plane cuts it. Away from that plane, induction gives locally stable signs or identical ties, including at sample locations when the cut is central.

**Why there is a passing radius on a wall.** Exclude intersections of distinct nonparallel arrangement hyperplanes. Choose $r$ as the smallest positive candidate, or just $R$ if all differences vanish. The small differences are exactly the zeros and the others have magnitude at least $3r$. Here $C\ge r$. Replacing the tied outputs by zero preserves **every** value at $x$. Every nonconstant frozen small form therefore vanishes there. Their gradients have rank at most one by the exclusion. At a genuine wall some nonconstant comparison must vanish, and the common plane cuts the segment at its center. This proof allows zero affine forms on an entire open cell.

## How to test rank with signed gates

Choose fixed real weights $\alpha_i$ so that $n=\sum_{\rm small}\alpha_i n_i$ is nonzero whenever at least one $n_i$ is nonzero. The possible lists are finite. Fix also a vector $w$ so that every possible independent pair $n,n_i$ has

```math
D_i=n(v)n_i(w)-n(w)n_i(v)\ne0 .
```

Here covectors act on vectors. Since $n_i(v)\ne0$ for nonzero $n_i$, each excluded choice of $w$ is a proper hyperplane. Take $\eta\gt0$ at most the smallest nonzero $`|D_i|`$, or one if none. In dimension one the test always passes. We now show how to obtain $rD_i$ without multiplying variable signals.

For a trial radius compute

```math
P_i=\max(0,s_i(x)-r),\qquad E_i=\max(0,2r-|s_i(x)|),\qquad
[b]_a=\max(-a,\min(a,b))\quad(a\ge0).
```

On a passing gap test, $P_i$ is at least $r$ on large positives and zero elsewhere. The analogous active set for $E_i$ is the small indices. Given a vector input $p$ to a probe, compute in order

```math
d_i(p)=a_i(p)+\sum_{j\lt i} B_{ij}[d_j(p)]_{M P_j},\qquad
o_i(p)=[d_i(p)]_{M E_i}.
```

The first two probes use $p=rv,rw$. Form $U=\sum_i\alpha_i o_i(rv)$ and $V=\sum_i\alpha_i o_i(rw)$. The third probe uses $p=Uw-Vv$. These are all linear combinations of signals with **constant** coefficients.

Choose $M$ large enough that, under the intended frozen bits, every unmasked derivative in all three probes has magnitude at most $Mr$. Such a constant exists by considering the finite possible frozen patterns at unit scale. The intended third probe at unit scale is $n(v)w-n(w)v$. By induction on gates the clips then pass the full value or zero as prescribed. Thus $U=rn(v)$ and $V=rn(w)$, justifying that third input at scale $r$. On a small index the third reading is exactly $rD_i$. All its other readings are zero. Therefore $`Z=\sum_i|o_i(Uw-Vv)|`$ vanishes in rank at most one and is at least $r\eta$ in higher rank. No interpretation of the probes is needed when $C=0$.

Use the radius

```math
\delta(x)=\frac1{2H}\max_{\text{trials}}\max(0,\min(C,r-Z/\eta)).
```

A positive value comes from a trial with a true gap and rank at most one. Its segment is contained in the certified interval. At the generic wall trial above $Z=0$ and $C\ge r$, guaranteeing positivity. The formula is continuous everywhere. In particular it performs no zero test in the graph.

## Costs and precision

Per trial there are three passes through $G$ comparisons with at most two clips per comparison per pass, plus linear-size masks, sums and extrema. This gives $O(G^2)$ physical maxima, including the input computation, four shifted copies and final maximum. All trials can run in parallel. The maximum depth is $O(G)$ with balanced reductions. For a normalized graph with $W$ printed affine entries the wire count is $O((G+1)(W+d+G))$ using scalar fan-out, since each probe repeats the supplied linear dependencies. The proof is nonuniform over the reals.

**Interpolation.** If at most $t$ comparisons tie at generic scalar wall points, count repetitions and identical ties too. Test the cap and just the first $\min(G,t+1)$ order statistics of the absolute differences, divided by three and capped as before. If some differences are nonzero at such a point this includes the least positive one. If all vanish, the cap works. The gap and rank checks still protect correctness everywhere else, even when no trial succeeds. Insertion into a running sorted list of that length costs $O(G(t+1))$ maxima, as do the retained trials together. Each pair comparison returns both ordered entries using the sum. This size variant does not require a depth bound.

In particular, let $p$ be the affine dimension of the output gradients. For any fixed slot choices the comparison gradients are a unit triangular transformation of the raw rows, of rank at least $p$ by [the dimension argument](chain.md#a-two-value-test-for-the-last-comparison). On a generic wall, take any consistent choices at the wall. All tied comparison gradients lie in a common line or vanish. Hence $p\le G-t_x+1$ for the actual tie count $t_x$. This gives $O(G(G-p+2))$ maxima, linear overhead even with coincidences at bounded excess over dimension.

There is also a polynomial bit bound **given rational data in (2)**. Here are explicit safe choices. Take $N$ the product of the printed denominators and $E$ the total coefficient bit length plus $G+d+1$. All formal affine forms after multiplying by $N$ have integral coefficients of magnitude at most $B=2^{4E+4}$. Indeed each expansion uses at most $2^G$ paths per coordinate, with no repeated coefficient occurrence along a path. Use base $T=B^3$, indices $0\le l\lt d$ and

```math
v_l=T^l,\qquad w_l=T^{dl},\qquad \alpha_i=T^{d^2i},\qquad
H=1+dB\max_l |v_l|,\qquad R=1/(8H^2).
```

A nonzero integer polynomial with coefficients of magnitude less than $T$ cannot vanish at $T$ by considering the lowest nonzero digit. This gives transversality and the nonvanishing sum property. In $N^2 D_i$ the exponents for triples (summand, first coordinate, second coordinate) are distinct, with each coefficient the corresponding minor of two cleared covectors of magnitude at most $2B^2$. If rank exceeds one some such minor is nonzero, giving $Z\ge r/N^2$ and allowing $\eta=N^{-2}$. This directly proves the needed rank test even without first choosing generic real constants. Distinct parallel planes have line parameters differing by the difference of their roots at the origin, each rational with denominator at most $H$, so the cap works. With $`J=1+dB\max_l(|v_l|,|w_l|)`$, one can take $M=2G(\max_i\alpha_i)J^2$ by bounding each formal derivative on the first two vectors and then on the third. All these constants have polynomial bit length. No samples are rounded.

## Adverse cases and verification

Repeated copies of $\max(0,x)$ at zero defeat the second-smallest-gap shortcut. Two independent small forms at the origin of $\max(0,x)+\max(0,y)$ show why the dimension test matters. Even rank one alone does not suffice with unrestricted radius. On $\max(0,x-1)+\max(0,-x-1)$ at zero, samples at distances two and four give two strictly negative extrapolations. The separation cap rules this out. Convexity is essential for the upper envelope rule. For $`-|x|`$, on a short segment crossing zero the continuation from the far side can strictly overestimate the value.

Run `python3 -B concentration.py` here. [The rational replay](concentration.py) uses a simplex with duplicate, flat and offset comparisons and the four-slot image with duplicate and open ties. It checks 212 inputs including scales below the cap, 58 wall crossings with 38 multiple ties, and 116 nearby two-sided extrapolations. It compares the rank tests with minors, including 232 higher-rank trial rejections over the original and nearby prices. These counts include repeated tests of the same directions. Enumeration of formal masks is only for small verification constants.

[Concentration.lean](Concentration.lean) proves the two-sided convex bound given an affine half, affine cancellation, clip behavior given the bound, the scaled determinant identity with separation and rejection. Use the [Lean command](chain.md#comparison-and-checks) with `Concentration.lean`. Each of the five axiom lists uses only `propext`, `Classical.choice` and `Quot.sound`. The full graph construction, geometry, choice of constants and estimates are human proofs. See [comparisons](sources.md).

**Scope.** This refutes a polynomial-size obstruction using only how many distinct gates have nonzero aggregate contributions on generic scalar walls. Ancestors still perform real work. The construction may increase size quadratically and gives no claim of concentrating nonscalar information, high-codimension derivative graphs or all restricted computations that live wholly inside the exceptional set. It neither constructs a cheap full correlation graph nor raises its known size lower bound.
