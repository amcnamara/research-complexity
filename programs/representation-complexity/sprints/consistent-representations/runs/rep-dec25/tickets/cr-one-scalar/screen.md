# A high-rank decision forced by any successful scalar

RANK · `cr-one-scalar` · candidate hand proof · 26 December 2026 UTC

Fix the [ten-letter stationary instrument](windows.md#a-fixed-stationary-instrument) at $`d=4`$ and the [assigned survival](response.md#scales-and-test). Suppose a **fully redesigned** real chronological scalar train $f$ has polylogarithmic width and gives $`Q=f^2`$ at whole-word TV $`\delta\le1/100`$ after its single global normalization. We impose **no likelihood condition** here. Set $`s_N=(\log\log N)\sqrt{\log\log\log N}`$.

Consider the following yes/no question on observed words.

```math
                       Q(w)\le 2P(w).
                       \qquad (1)
```

There are tests of length $`O(s_N)`$ such that **on at least $`95\%-o(1)`$ of the trial, exterior and probe choices**, the answer table in the two sets of variable slots has ordinary real rank at least $`\exp(c s_N)`$ for an absolute $`c\gt0`$. The split alternates whole rotation slots. All other observed positions, including the probe, are fixed in the table. Thus the same conclusion applies to its submatrix in the actual alphabet, even when distinct rotations have the same encoding. At each fixed trial one can also form the full threshold tensor over the word. Any such submatrix lower bounds its rank across the corresponding physical split, with the fixed positions put on either side.

For comparison, the signed score $`2P-Q`$ on every such table has only polylogarithmic rank. Its sign with ties counted as yes computes the decision. Indeed the source law uses a constant-dimensional linear representation and the scalar square has chronological width at most $`W^2`$. The number of alternations is a fixed constant, so expanding all crossing indices costs only a fixed power of the width. One can add a sufficiently small positive constant on this finite domain to remove ties. A sign test and an ordinary rank representation of the answer have different costs.

More generally the bound below applies to **bounded real filters** on the slots. For example, a randomized two-party protocol accepting with probability at least $`1/2`$ when $`Q\le 2P`$ and zero when $`Q\gt 2P`$ needs $`\Omega(s_N)`$ worst-case bits even with public randomness on at least $`91\%-o(1)`$ of these tables. Such a filter could have been used to keep the ordinary words while discarding exceptional spikes. The theorem charges the decision itself, with no requirement to reproduce the amplitudes on the accepted inputs.

## The test

Use the [visible trials](windows.md#programs-for-the-tangent-test) with $`D=5`$, $`T=2\cdot10^7`$ and $`C=1+D(3D+1)`$. Put

```math
 b=\left\lfloor \frac{s_N}{200(T+2)C}\right\rfloor,\qquad
 m=2^{\lfloor b/(2\cdot10^6)\rfloor},\qquad h=m^{-100000},\qquad s=\sin h .
```

These constants concern the limit. All rank bounds below are for sufficiently large $N$. The length $L$ is at most $`s_N/100`$, and the word prefactor $`\rho\ge N^{-1/50}`$ by the same calculation as in [the segment test](segments.md#the-more-general-test). The count of distinct programs is $`N^{o(1)}`$. In particular the [empirical restriction](windows.md#simultaneous-empirical-control) holds with the same $`t=N^{-1/5}`$, and at every displaced program the relative error from $`3t/p_w`$ is at most $`N^{-1/6}`$. This uses $`s=N^{-o(1)}`$ and rounding error $`O(2^{-b})`$.

Draw the trial $j$ uniformly and the exterior $z$ from its actual target marginal. Drop the exceptional exteriors as there, losing $`o(1)`$ total mass. Use an independent Haar probe $G$. For this triple the table consists of all encodings of $`g_0,g_2,\ldots,g_T`$ on one side and $`g_1,g_3,\ldots,g_{T-1}`$ on the other. For a test of the table use the [random frame construction](response.md#scales-and-test). Write $`x=Ge`$, take an independent uniform $`u\in S^3`$, and set $`y=G(e\cos h+(0,u)\sin h)`$. The plus sample uses independent Haar slot rotations conditioned on endpoint $y$, the center sample uses endpoint $x$. The distribution of the slots before conditioning on the frame is independent Haar for either choice. Denote the corresponding integrations, including the retained trial-exterior measure and the probe and direction, by $`\mathbb E_+`$ and $`\mathbb E_0`$. The likelihood $`R=Q/P`$ always uses the actual full observed word at the plus sample, where $P$ is positive.

Let $`0\le H\le1`$ be a real filter of rank at most $m$ on the table, chosen separately at each triple. It must be fixed across the direction $u$ and both endpoint experiments. It can otherwise depend arbitrarily on the probe, the exterior and the train. We claim, uniformly over these choices,

```math
 \mathbb E_+ H(R-1)^2 \ \ge\ \tfrac12\mathbb E_+ H-o(1).
 \qquad (2)
```

Here and throughout $`H(R-1)^2`$ denotes the product of the filter value with the squared discrepancy. In particular a filter can be set to zero on any set of triples. The proof will use the **unweighted** first likelihood moment and a **filtered** second moment.

## An alternating split estimate

For any scalar function $F$ of the rotation slots of real matrix rank $r$ across this alternating split, finite on the finite encoded alphabet, let $`\Phi_F(v)`$ be its conditional expectation given endpoint $v$. With the norm on independent Haar slots, for points $`x,y`$ separated by angle $h$ we have

```math
 |\Phi_F(y)-\Phi_F(x)|\le C_T h\sqrt r\,\|F\|_2 .
 \qquad (3)
```

For the proof first take a product $`A(g_0,g_2,\ldots,g_T)B(g_1,g_3,\ldots,g_{T-1})`$ of unit $`L^2`$ functions. Use the [harmonic spaces](response.md#smoothing-conditional-moments) on $`S^4`$. Take a real orthonormal basis of degree $n$ collected in a column $`Y_n`$, of dimension $`a_n\asymp(n+1)^3`$. Its rotation matrices $`U_n`$ satisfy $`Y_n(gv)=U_n(g)Y_n(v)`$. The vector of harmonic coefficients of $`\Phi_F`$ is

```math
 \int A B\, U_n(g_T)\cdots U_n(g_1) Y_n(g_0 e)\,dg .
```

On each side integrate its factor against the tensor product of its own entries in this expression. Each rotation matrix entry costs $`a_n^{-1/2}`$ in the Euclidean bound for the whole coefficient tensor by Schur orthogonality and Bessel. The initial harmonic evaluations are orthonormal with no such factor. The two tensors have disjoint slots and **every summed matrix index joins the two different tensors**. Flatten all joined indices into one index and apply Cauchy–Schwarz. The free last index remains in the output vector. Its Euclidean norm is therefore at most $`a_n^{-T/2}`$.

Evaluation at a point costs $`\sqrt{a_n}`$ and a derivative on a circle an additional $`(2n+1)n`$ by the Fourier coefficient bound. The resulting sum over positive $n$ converges. This proves (3) for a rank-one product. For the canonical conditional expectation the estimate holds at every endpoint. First use continuous factors, where the conditional average is continuous by local continuous choices of a frame and Haar averaging on its stabilizer. Then approximate in $`L^2`$. At any endpoint the marginal of either side is still product Haar since one omitted Haar rotation makes the endpoint uniform. Cauchy–Schwarz on that conditional law bounds the approximation error uniformly. In particular encoding boundaries cause no extra exceptions.

Finally decompose a finite real matrix by singular value decomposition with the two marginal weights. The sum of its singular values is at most $`\sqrt r\,\|F\|_2`$. Zero-mass rows or columns do not affect either endpoint by the marginal property. This proves (3).

## A weighted square error despite an arbitrary likelihood tail

Use [the response proof](response.md#the-comparison) with $`p=2`$ and the $`m,h,b`$ above. In the weight include also the leverage term for order one as in [the sum variant](tails.md#the-borderline-of-the-moment-argument). Here are the precise inputs used. Enlarge the train width bound to at least $`\lceil\log N\rceil`$. Then $`R_0=W^2`$ and $`m\ge(2R_0)^{200(T+2)}`$ eventually, since $`s_N/\log\log N\to\infty`$. The response proof only needs this lower bound on $m$, the displayed $h$, $`b\ge 2\cdot10^6\log_2 m`$, and empirical and rounding errors as in its (2). Those errors hold here with room to spare by the trial estimates above. The two terms of the leverage use $`C_1,C_2`$ with $`\tau=m^{-2000}`$, and $A$ uses moments through $`C_3`$. The extra inverse and contraction are in a sum, and the sum of the two denominator degrees is below $`m^3`$ before the last inverse. The derivative and error bounds in that proof are unchanged within their slack.

In the notation of [the column construction](windows.md#rank-before-observations) write $`B_{\rm col}`$ for the final column and $`P_*`$ for its readout. Define $`X=P_*B_{\rm col}/s`$ at the plus sample. Set the columns to zero on column failures. Exclude a set of triples of mass $`o(1)`$ as in [the local regression](response.md#local-regression) including its final center-energy exclusion. On the remaining triples put $`V=D_u B_{\rm col}`$ with $`D_u`$ linear in $u$ and $`\|D_u\|\le m^{162}`$. Use this same function on both samples. In the next estimates $`\mathbb E_{+\mid}`$ conditions on the triple **and** $u$, and $w$ is the leverage weight at the plus endpoint. Equations (6)–(8) and [the last exclusion there](response.md#from-weighted-square-error-to-a-higher-norm) give

```math
 \begin{aligned}
 L_*&=\mathbb E_{+\mid} w|X-V|^2\le 2m^{-40},\qquad w\ge1,\\[0pt]
 |V|^2 &\le w\,(\mathbb E_{+\mid}|V|^2+m^{-500}).
 \end{aligned}
 \qquad (4)
```

The second inequality is pointwise by Cauchy–Schwarz using the **first** leverage term and the ridge error $`2m^{-2000}m^{324}`$. These statements need no control of $`\mathbb E R^2`$. Over the included triples $`\mathbb E_+ |X|^2\le1+o(1)`$ by [the insertion estimate](windows.md#simultaneous-empirical-control), hence $`\mathbb E_+ |V|^2\le 1+o(1)`$ there by (4). Consequently on that same space

```math
 \mathbb E_+ (1+|V|^2)|X-V|^2
 \le \mathbb E \left[(1+\mathbb E_{+\mid}|V|^2+m^{-500})L_*\right]=o(1).
 \qquad (5)
```

The conditional uniformity of $`L_*`$ is essential. Set $H$ to zero on excluded triples, costing $`o(1)`$ on the right of (2) and only decreasing its left side.

For $`a,b\ge0`$ one has

```math
 |a^2-1|\le |b^2-1|+2(a+1)|a-b|.
```

Project $b$ onto the interval between one and $a$ and factor the difference of squares. With $`a=|V|,b=|X|`$, (5) and the triangle inequality in $`L^2(H)`$ yield

```math
 (\mathbb E_+ H(|V|^2-1)^2)^{1/2}
 \le (\mathbb E_+ H(|X|^2-1)^2)^{1/2}+o(1).
```

On column successes $`|X|^2=R(1+o(1))`$ with uniform relative error. Thus $`||X|^2-1|\le(1+o(1))|R-1|+o(1)`$ there. On failures the cost inside the last squared norm is at most one, with integrated mass $`o(1)`$ by [windows (6)](windows.md#rank-before-observations). This proves

```math
 (\mathbb E_+ H(|V|^2-1)^2)^{1/2}
 \le (1+o(1))(\mathbb E_+ H(R-1)^2)^{1/2}+o(1).
 \qquad (6)
```

## Moving the filter with the moments

With the triple and direction fixed, $V$ is a product of the column maps read by $`D_u`$. Its alternating rank is at most $`R_0^T`$ by expanding all bonds of these maps. In particular $`H(|V|^2-1)^2`$ has rank at most $`m(1+R_0^{2T})^2\le m^2`$ by entrywise multiplication. Its absolute value is bounded by $`m^{660}`$ using [windows (6)](windows.md#rank-before-observations). Apply (3) to this integrand and to $H$. The cost is $`O_T(hm^{661})=o(1)`$. At the center the column and the filter do not depend on $u$. Conditional on them and the triple, $V$ is a fixed real linear form on the uniform unit sphere in dimension four. If $a$ is its mean square then its fourth moment is $`2a^2`$ by [the spherical calculation](tails.md). Therefore

```math
 \mathbb E_+ H(|V|^2-1)^2
 =\mathbb E_0 H(|V|^2-1)^2+o(1)
 \ge \tfrac12\mathbb E_0 H-o(1)
 =\tfrac12\mathbb E_+ H-o(1)
```

by $`2a^2-2a+1\ge1/2`$. Combine with (6) to prove (2), using that the lower bound before taking square roots is bounded. No bound on an unfiltered fourth moment has been used.

## Applying the decision bound

Suppose $H$ never accepts when $`R\gt2`$. At a plus sample, $`H(R-1)^2\le |R-1|`$. At every fixed displaced program the empirical argument [windows (3)](windows.md#simultaneous-empirical-control) applied to $`P|R-1|`$ bounds its integral over trial and exterior by $`2\delta+o(1)`$. Likewise the probability of $`R\gt2`$ is at most $`\delta+o(1)`$ by applying it to $`P(R-1)_+`$. These estimates allow $Q$ to put mass on target zeros. Equation (2) now forces

```math
                 \mathbb E_+ H \le 4\delta+o(1).
                 \qquad (7)
```

If (1) has rank at most $m$ on a set of triples of mass $p$, use that decision as $H$ on those triples and zero elsewhere. Then $`p-\delta-o(1)\le\mathbb E_+ H`$, so $`p\le5\delta+o(1)`$. The test uses the original *unconditional* probabilities in the comparison, including the evidence in the entire exterior. This proves the claimed fraction.

For a deterministic communication tree of at most $`\lfloor\log_2 m\rfloor-1`$ bits with the final answer announced, accepting leaves are rectangles and their sum has rank at most $m$. One extra bit can always announce the answer. With random coins fix all coins first, use (7) on each deterministic filter and average, since the estimate is uniform. The input sets are finite, so a zero false-positive probability holds simultaneously on all inputs almost surely. If such protocols accept each yes input with probability at least one half on triples of mass $p$, their average acceptance there is at least $`(p-\delta-o(1))/2`$ with zero elsewhere. Thus $`p\le9\delta+o(1)`$. Equivalently one may choose a deterministic seed per table doing at least as well as the average under its test law.

The same argument works with a promise on the plus inputs alone provided the acceptance matrices are bounded and have the indicated ranks on the **full** tables. An arbitrary extension on untested entries need not preserve rank. Two-sided protocols with a constant false-positive rate at huge likelihoods are outside the argument. Nor does a width bound on the train alone guarantee any cheap filter. Even the low-rank signed comparison need not give low rank after thresholding. This is a necessary condition for the scalar in the question.

## Checks

[Screen.lean](Screen.lean) with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`, checks the asymmetric projection inequality, the optimized scalar discrepancy, the threshold inequality and the five-times-TV mass charge. The axioms printed are `propext`, `Classical.choice` and `Quot.sound`.

Run [screen.py](screen.py) with `python3.13 -B screen.py` and NumPy. On the tetrahedral rotations with five slots it compares the full table of $`12^5`$ inputs with the contracted coefficient tensors for 60 pairs of unit functions. One pair attains $`1/9`$, the product of four Schur factors. The separate rational calculation on 24 points of the unit sphere in dimension four checks 625 linear forms, with equality at the optimized discrepancy $`1/2`$. These finite models check the contraction, the placement of the free index and the angular loss. The estimates for continuous rotations and the passage to the word law remain hand arguments.
