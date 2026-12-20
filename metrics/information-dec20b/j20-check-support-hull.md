# Testing the joint count criterion on overlapping cycles

CHECK · `j20-check-support-hull` · 20 December 2026 · start `7df678544`. I confirm [DEPEND](j20-depend-support-hull.md) `fda1af52b` under its fixed finite bipartite graph, uniform law given each table and the assumption that all allowed edge counts exceed a fixed positive fraction of length with probability tending uniformly to one. Arbitrary visible quadratic cross terms and leakage were included. The prior [six-cycle review](j20-check-cycle-law.md) `8bec1a65e` supplies the low-information argument. The present test reconstructs the extension through joint lattice TV.

My prior exposure was the board statement and that review. I tested whether overlapping cycles allow an unobserved lattice restriction, whether unreachable partial reports invalidate the derivatives, and whether separate fits silently require the decoder to see the request. After reading the proof I recorded a distinct smoothing test and a skew two-cycle example before running them.

## A margin residual gives the required orientation

Write $A$ for vertex incidence, $C$ for fundamental cycles with chord rows the identity, $T$ for chord counts, $p$ for the positive reference, $`D=\mathrm{diag}(p)`$. Deleting chords leaves a forest. A zero-margin vector is determined over the integers by its chord entries, by removing leaves. There is no finite index correction. If there are no chords the margins specify the table.

Let $B$ have rows equal to chord indicators and regress each row on the rows of $A$ in the $D$ inner product. Write $F$ for the residual matrix. Then $`FDA^\top=0`$ and $`FC=I`$ since $`BC=I`$. Thus $`FD=LC^\top`$ for some matrix $L$ and

```math
 L=(C^\top D^{-1}C)^{-1}=V,\qquad F=VC^\top D^{-1},\qquad FDF^\top=V.
```

The rows are already centered since constant functions are margin functions. This produces the innovation covariance from the raw chord indicators. Reversing the sign of the shared entry in just one column without also changing the chord coordinates would change the cross term incorrectly. With the common edge first and both paths having signs $`(+,-,+,-,+)`$, the common row is $`(-1,-1)`$. Uniform weights on the eleven edges give $`V_{11}=6/385`$ and $`V_{12}=-1/385`$.

## Which laws enter the derivative

The converse is per request. Approximate closure components by positive ones to vanishing accuracy at each length and normalize on the legal margin fiber first. This only helps overlap there. A component with no legal mass can be replaced. Off-graph cells need no positive reference. Split the labels by the first $`\lfloor\sqrt n\rfloor`$ letters. Sampling without replacement under the target gives a uniformly consistent edge frequency estimate there. On good words every compatible label uses that same estimate as $p$ with positive floor. Type size gives the ratio of target mass to $`p^{\otimes n}`$ at most $`e^{d_n}`$ with $`d_n=o(n)`$, enlarged to cover log label count.

For clarity, write $P$ for target, $`q_i`$ for restricted components and $`q=\sum_i\lambda_i q_i`$. Split overlap into shares $`s_i=\min(P,q)\lambda_i q_i/q`$ where $`q\gt0`$. With $`U_i=p_i^{\otimes n}`$ the possible loss on replacing each weighted component by $`\lambda_i q_i^{1-\delta}U_i^\delta`$ is bounded on good words by

```math
 \sum_i s_i\left[1-\left(\lambda_i U_i/s_i\right)^\delta\right]_+\le \delta\sum_i s_i(d_n-\log\lambda_i)
```

with zero shares omitted. Indeed $`s_i\le\lambda_i q_i`$ and $`s_i\le P`$. Sum over words and take $`\delta d_n\to0`$, $`n\delta\to\infty`$. Normalization costs at most $`1/\delta`$ in submass-weighted divergence from the references by the geometric interpolation identity. Discarding vanishing submass leaves uniformly $`D(Q\Vert p^{\otimes n})=o(n)`$ with full positive laws on the pinned fibers.

I used the [balanced measurement comparison](j20-depend-cycle-law-final.md) as reviewed at `8bec1a65e`, checking the change of feature space. Its two replica masks require a fixed spanning collection of half differences, each with a fixed positive probability. Restrict to the span of legal differences of dimension $`d_0`$, so each of its basis choices is seen except on an expected fraction at most $`d_0(1-c)^l`$ after $l$ draws. Cross all $`l^2`$ pairs on disjoint sides before taking slow growth of $l$. Right inverses use a finite alphabet. The exact reports here have subexponential range since the margins take polynomially many values and the pins specify sublinearly many letters. A site restoration costs at most $`d_0\log 2`$ for auxiliary signs. Both the trace loss $`O(d_0\sqrt{nr})`$ for rank $`r=o(n)`$ and the residual nuclear bound $`\sqrt{d_0n}\,o(\sqrt n)`$ are sublinear. This yields the exact score decomposition in parent (2), including the residual. No step assumes bounded quadratic strength. I rely on the prior disjoint minor and balancing proofs.

## Directional estimate with impossible updates

Write $`W=T/\sqrt n`$, $`a(s)=C_{s,\cdot}^\top/p_s`$. Reveal in independent uniform order after seeing $`U_+=M\phi+g`$ and $`U_-=N\phi+z`$. For the next site $i$ use the history posterior $`\pi`$ and write $`\gamma_{k+1}=a(X_i)-\sum_s\pi_s a(s)`$ and $`Z_k=n^{-1/2}\sum_{l\le k}V\gamma_l`$. Innovations are bounded uniformly since the graph is fixed and the reference stays in a compact interior.

The state of the unordered past $P_0$ is

```math
 r=(U_+,Y_{P_0},N\phi_{P_0}-U_-/2,T_{P_0})
```

for margin and pin report $Y$. Let $`d_i(s)`$ add the contributions of letter $s$ in the last three entries. The Gaussian likelihood cancels the positive square in the score and leaves $`-\|N\phi-U_-/2\|^2`$ plus fields and constants. Thus the updated state determines the future kernel. It is recovered from $`U_+,U_*=N\phi-z`$, the future letters, $Y$ and $T$, since the updated third entry is $`U_*/2-N\phi_{\rm future}`$.

For fixed frequency $u$ average $`e^{\mathrm i u^\top Z_k}`$ over past orders, obtaining $`G_k`$. Given the enlarged past set, the average over its last site of $`G_k`$ differs from $`G_{k+1}`$ by $`O_u(n^{-1/2})`$ at a fixed word and observations. Expanding the square and telescoping gives mean square difference $`o(1)`$ over steps. Given the future set, a polynomial grid approximation to $`G_{k+1}`$ costs $`O(\log n)`$ additional information and does not identify the last site. For either past or future comparison, product divergence of the unrevealed group conditional on the opposite letters, the respective observation pair and $T$ costs $`o(n)`$ on average by the chain rule. The future comparison can also pay for the grid. Subadditivity and averaging over the next uniform site give mean posterior TV $`o(1)`$ after discarding a slowly vanishing fraction of endpoint steps. This never assumes low information for both signs together.

Consequently the updated state weighted by $`G_k 1_{X_i=s}/p_s`$ gives, to vanishing variation in mean, both the translate by $`d_i(s)`$ of the $`G_k`$-weighted past law and the weighted updated law without the indicator ratio. The first statement uses the forward posterior. The second replaces the phase average by the quantized enlarged one and uses the reverse posterior. Subtraction gives translation invariance up to $`o(1)`$ for each bounded sum of letter differences, also without phase weighting.

Take the tests of parent (4), with a bounded scaled difference only in direction $j$. For future expectations $`L_s=L(r+d_i(s))`$ set $`\bar L=\sum_s\pi_s L_s`$. The step average of $`n\sum_s\pi_s|L_s-\bar L|^2`$ in expectation is bounded by the square of the sum of the first supremum norm and the total variation in time. This follows from the triangle inequality for the sequence of martingale differences of the initial test and each test increment restricted to later steps. Bad histories where some $`\pi_s\lt p_s/2`$ have vanishing mass and cost vanishing weighted innovation by Cauchy. On the rest replace the centered letter weights by $`C_{sj}`$ against the scaled differences using that energy bound and the posterior estimate.

Pair positive and negative edges of column $j$. Translate each scaled pair difference so its negative endpoint is the preceding positive endpoint, beginning at the update by the first negative edge. These shifts are bounded sums of letter differences. Radially clip each difference at $B$ before translating. On good histories clipping costs $`O(1/B)`$ in mean by energy. At fixed $B$ extend to all histories and translate. The probability that any translated term needs clipping is $`O(B^{-2})+o(1)`$ by unweighted translation. The unclipped sum telescopes to a displacement of exactly $`e_j`$ in counts alone, since every margin, pin and measurement contribution cancels. For impossible remaining reports set the kernel to zero, independent of the count. For possible ones extend tests to the full count lattice even at unreachable partial counts. The summed displacement therefore stays bounded everywhere by the single directional bound. On the clipping event the clipped sum is $`O(B)`$, making the replacement cost $`O(1/B)+o(1)`$. This avoids any bound on an individual translated, untruncated difference at an impossible state.

The endpoint is a conditional difference after the first negative letter. In expectation insert its indicator divided by its reference mass by the forward posterior and remove it by the forward posterior given $T$, with vanishing cost since the difference is bounded. Sending $B$ to infinity after length gives parent (4). This uses no regularity across the second cycle.

## A direct passage to total variation

At zero frequency, take $`1\le l\le\sqrt n`$ and a real test $`|\psi|\le1`$ on the full integer lattice. Put

```math
 f(x/\sqrt n)=n^{-1/2}\sum_{a=0}^{l-1}\psi(x+a e_j),\qquad D_j=n^{-1/2}\sum_{k=0}^{n-1}\gamma_{k+1,j}.
```

Its scaled difference is $`\psi(x+l e_j)-\psi(x)`$. Sum (4) before taking the absolute value. Orthogonality of the martingale differences gives $`\mathbb E|D_j|\le C_0`$ uniformly, hence

```math
 \left|\mathbb E[\psi(T+l e_j)-\psi(T)]\right|\le |\mathbb E[D_j f(W)]|+o(1)\le C_0 l/\sqrt n+o(1).
```

The error is uniform by taking a violating sequence of tests and lengths. Negative shifts follow by translation. Summing over the fixed number of axes and using the trivial bound for larger shifts gives, uniformly for integer vectors $v$,

```math
 \mathrm{TV}(T,T+v)\le C_1\|v\|_1/\sqrt n+o(1). \qquad (A)
```

I checked the phase identity used for the next step. Write $`G\sim N(0,V)`$ independent and $`S=W+G`$. For $`|H|\le1`$ measurable, the parent kernel is $`f(s,w)=e^{(s^2-s)u^\top V u/2}\mathbb E[H(w+G)e^{\mathrm i(1-s)u^\top G}]`$. Differentiation in $w$ inserts $`V^{-1}G-\mathrm i(1-s)u`$ under the expectation. The step expansion of $`e^{\mathrm i u^\top Z_k}f(k/n,W)`$ has summed remainder $`O_u(n^{-1/2})`$ by smooth kernel bounds. Applying (4) to its linear term produces $`\mathrm i u^\top V\nabla f`$. The quadratic term gives $`-(u^\top V u)f/2`$ in averaged expectation using the posterior given $T$ and the regression covariance. Their sum cancels $`\partial_s f`$. Thus for every fixed $u$,

```math
 \sup_{|H|\le1}\left|\mathbb E\left[H(S)\left(e^{\mathrm i u^\top Z_n}-e^{\mathrm i u^\top G}\right)\right]\right|=o(1). \qquad (B)
```

Here is a separate extraction from (B). Add an independent standard Gaussian $g$ scaled by fixed $`\tau\gt0`$ to the **second** coordinate in the two joint laws $`(S,Z_n)`$ and $`(S,G)`$. For an arbitrary test $`|J|\le1`$ on both coordinates restricted to $`\|z\|\le R`$ in the second, integrate the Gaussian density by Fourier inversion in $z$ alone. For each frequency use (B) with

```math
 H_u(s)=\frac1{\mathrm{vol}(B_R)}\int_{B_R}J(s,z)e^{-\mathrm i u^\top z}\,dz .
```

The absolute integrand is bounded by $`2\,\mathrm{vol}(B_R)(2\pi)^{-h}e^{-\tau^2\|u\|^2/2}`$. Dominated convergence applies to any sequence of tests. The second coordinates have bounded second moments, so sending $R$ to infinity gives joint TV $`o(1)`$ at fixed $`\tau`$. No tightness of $W$ enters.

Subtract the blurred coordinate from the first, multiply by $`\sqrt n`$ and round. The outputs are

```math
 \mathrm{round}(\sqrt n(W-Z_n+G-\tau g)),\qquad T+\mathrm{round}(-\sqrt n\,\tau g).
```

On the right, removing the independent integer shift costs $`O(\tau)+o(1)`$ by (A). On the left, $G$ is independent of $`W-Z_n`$. Removing the noise costs at most TV between Gaussians of covariances $V$ and $`V+\tau^2 I`$, tending uniformly to zero on the compact spectral range. Let $`\tau`$ decrease after length. This proves the joint lattice TV conclusion without approximating the law of $W$ on a compact set or assuming independence of $`Z_n`$ and $W$.

## From the lattice to a single decoder

The table at the rounded center $`\mathrm{round}(T-\sqrt n Z_n)`$ differs from the original by $C$ times an integer vector of size $`O_{\mathbb P}(\sqrt n)`$. The margins are unchanged. The original frequencies approach the reference in probability by binary divergence against iid exponential tails. The new table is consequently feasible and interior except with vanishing probability. Use any feasible column on failure. Gaussian continuity permits rounding the center and evaluating $V$ at the resulting frequencies. The column with center $t$ has weights $`\prod_s t_s^{u_s}/u_s!`$. On displacement $`Cz`$ in a fixed square-root window the log ratio to center is $`-z^\top V(t/n)^{-1}z/(2n)+O(n^{-1/2})`$ by summing the consecutive log ratios in each cell. For the tails a cell displacement $d$ costs at least $`(d^2-|d|)/(2n)`$ in negative log ratio. The chord rows give Gaussian tails after normalization. Thus lattice TV to the hull vanishes uniformly along retained sequences.

Each request may use its own conditioning and resulting convex coefficients. Projection of the retained submass to counts can only help overlap. Replacing by hull elements and filling unused weight gives the lower bound $`L_n-o(1)`$ for $`\log K=o(n)`$. All feasible integer centers over **all** margins number at most $`(n+1)^{|E|}`$. Each center specifies its own margins. On-site fields on edge indicators and quadratic penalties imposing the one-hot, support and margin constraints realize each column in closure, including zero entries by exclusions. The decoder thus sees just one index and can sample privately, uniformly within the resulting table. The encoder uses its private coins for the request-dependent convex combination. The common cost is $`O(\log n)`$ bits at error $`L_n`$, versus $`\Omega(n)`$ bits for a fixed improvement. The exponential cost counts components.

For a fixed number of conditionally independent arrays the product construction adds log counts and at most sums errors. In reverse, fix one reachable request tuple. On each positive decoder section pin the other arrays. This preserves quadratic closure and the label count. With target and fitted exterior masses $`a_y,b_y`$, and conditional TV $`h_y`$, the overlap at that section is at most $`\max(a_y,b_y)(1-h_y)`$. Summing gives some positive section with $`h_y\le2\epsilon/(1+\epsilon)`$ for joint error $`\epsilon\lt1`$. The pin may depend on the request in the converse, since the common menu above is independent of it. This establishes the vanishing-error comparison only.

## Adverse controls and external baseline

[Python](j20-check-support-hull.py) solves the weighted margin regression exactly and checks both duality and inverse covariance. With the shared edge followed by the two paths, take counts proportional to $`(1,1,2,3,1,2,2,4,1,3,5)`$. Then $`V_{12}=-36/11905`$. For each multiple let the two chord **displacements** agree modulo three. Conditioning the column on this event gives TV one from its own unit shift while distinguishing only a joint residue. At multiple 20 the 1681 feasible tables give joint TV from the original column of about $`0.6666667`$, with both marginal TVs below $`0.000018`$. Shifts by minus one, zero and one in the other coordinate partition the three residues, explaining the small marginal errors. The exact checks also evaluate primitives off the table support. For the original equal-parity example at uniform weights, the corresponding two shifts show a half gap. Boundary-centered columns cannot evade it by concentrating on sparse residues because reaching the target interior from a separated center costs exponentially small mass even after multiplication by the polynomially bounded inverse type probability.

[Takayama, Kuriki and Takemura v2, Theorem 4](https://arxiv.org/pdf/1510.02269v2#page=17) give a local relative Gaussian estimate for a conditional column at fixed positive parameters on an interior integral ray in a window larger than square-root scale and smaller than the two-thirds power. Deleting redundant margin rows and using the primitive cycle basis gives the same inverse precision here. The comparison verified above permits varying interior centers and tests whole-word error against arbitrary cross-site quadratic mixtures. That converse requires the low-information and joint derivative steps. I make no priority claim. Nonvanishing boundary mass, nonuniform words within a table, growing support graphs and the general affine successor remain outside the review.

Run `python3.13 -B metrics/information-dec20b/j20-check-support-hull.py`. [Lean](j20-check-support-hull.lean) verifies the finite first-moment shift inequality and the averaging inequality for finite smoothing with `--trust=0 -DwarningAsError=true` under Lean 4.19.0 and repository Mathlib. Both use only `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean replayed. The asymptotic estimates, measurement input, Fourier inversion and Gaussian comparison are hand arguments.
