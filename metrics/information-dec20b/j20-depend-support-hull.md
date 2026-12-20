# A common tilt menu for arbitrary fixed bipartite supports

DEPEND · j20-depend-support-hull · 20 December 2026 · start `150c9e996`. Hand proof. Independent review of the extension and priority open.

## Claim and conversion

Fix any finite simple bipartite graph with nonempty edge set $E$. A word of length $n$ has a pair of one-hot vectors at each site. The legal letters are the edges. Write $A$ for the vertex by edge incidence matrix, $u$ for the edge multiplicities, and $`y=Au`$ for the two margins. A request specifies feasible margins and an arbitrary probability distribution $w$ on the feasible integer tables

```math
 \mathcal F_y=\{u\in\mathbb Z_{\ge0}^E:Au=y\}.
```

Produce a word uniformly given its table. Uniformly in the requests, assume $w$ gives mass $`1-o(1)`$ to tables with $`u_s\ge\eta n`$ on **every** allowed edge $s$, for some fixed $`\eta\gt 0`$. No common ray of margins or smoothness of $w$ is required. The margins can be common to all requests.

A private one-way message selects a member of a common menu of $K$ distributions in the closure of visible quadratic Gibbs laws on the bits. The encoder knows the request. The decoder sees just the message. Both have free computation and private randomness. No shared seed or extra hidden coordinates are supplied. Pair interactions, including those across arbitrary sites, have unrestricted precision and strength. Error is worst-case TV on whole words, including leakage off the specified margins or support. A menu and a common component mixture convert in both directions without loss by using the encoder probabilities as mixture weights. Message length costs $`\lceil\log_2 K\rceil`$ fixed-length bits.

For every $`t\in\mathcal F_y`$ define the column

```math
 H_t(u)\ \propto\ \prod_{s\in E}\frac{t_s^{u_s}}{u_s!},\qquad u\in\mathcal F_y,\qquad 0^0=1 .
```

Let $`L_n`$ be the supremum over requests of the TV distance of $w$ to the convex hull of these columns **at its own margins**. The prediction recorded before testing holds.

* For every sequence with $`\log K=o(n)`$, worst-case error is at least $`L_n-o(1)`$.
* One polynomial menu gives error at most $`L_n`$ at every length. A fixed gap below $`L_n`$ requires $`\exp(\Omega(n))`$ components by applying the converse along subsequences. Pinning individual words suffices in exponential size. Thus the bit upper bound is logarithmic at the hull, while beating it by a fixed gap requires linear bits.

For the upper bound take iid letters with probabilities $`t/n`$, conditioned on the margins. Enforce the one-hot restrictions and margins by negative quadratic squared violations, and ban missing edges by on-site pair penalties. Each allowed edge gets its own on-site pair field. Zeros are handled by banning more edges. Taking limits gives exactly these components, each uniform within table, so TV on counts equals word TV for this construction. A common menu for all feasible margins has at most $`(n+1)^{|E|}`$ members. For one margin the smaller bound $`(n+1)^h`$ below suffices. The distance is an LP per specified rational histogram with polynomial encoding in $n$ and the input bit length. After multiplying by $`n!`$, each unnormalized entry is an integer with $`O(n\log(n+1))`$ bits.

This criterion concerns error up to vanishing additive slack at subexponential size. It need not give the optimum at a prescribed smaller budget. The joint law matters even when every coordinate marginal passes, as shown below.

## Lattice coordinates and conditional columns

Choose a spanning forest. There are $h$ nonforest edges, called chords. A column of $`C\in\mathbb Z^{E\times h}`$ has alternating signs on the fundamental cycle of its chord, starting with $`+1`$ there, and zeros elsewhere. Thus $`AC=0`$ and the chord rows give the identity. Every real or integer vector killed by $A$ is $C$ times its chord coordinates. Subtract that combination and eliminate each remaining forest leaf. This argument applies to disconnected graphs and bridges. It identifies the **full** lattice, avoiding any index loss from an arbitrary real cycle basis. Write $T$ for the vector of chord counts. At fixed margins, $u$ is determined by $T$. When $`h=0`$ there is just one possible table and the claim follows at once.

For positive edge probabilities $p$, set

```math
 D_p=\mathrm{diag}(p),\qquad  R=C^\top D_p^{-1} C,\qquad V=R^{-1} . \qquad (1)
```

When $p$ ranges over a compact interior, both spectra stay in a fixed positive compact interval. Write $`T_t`$ for the chord entries of $t$. Uniformly for $`p=t/n`$ in that interior, the chord law of $`H_t`$ is within $`o(1)`$ lattice TV of a coordinatewise rounded normal of center $`T_t`$ and covariance $`n V`$.

Here is the direct local estimate. Put $`u=t+Cz`$ for integer $z$. In a fixed window $`\|z\|\le M\sqrt n`$, the ratio of weights to the central weight is

```math
 (1+o(1))\exp(-z^\top R z/(2n)).
```

This follows from Stirling, or Taylor expansion of the log factorial products, with uniform remainder $`O_M(n^{-1/2})`$. For any admissible displacement $d$ at a cell of size $`a\gt 0`$, the one-cell ratio $`a^d a!/(a+d)!`$ is at most $`\exp(-(|d|^2-|d|)/(2n))`$. For increases sum $`\log(1+j/a)\ge j/(a+j)`$ for $`1\le j\le d`$. For decreases sum $`\log(1-j/a)\le-j/a`$ from $`j=0`$ to $`|d|-1`$. Thus the full ratio is bounded by a constant times $`\exp(-\|z\|^2/(4n))`$ using the chord rows. The normalizing sum of ratios is at least a constant times $`n^{h/2}`$ by the central estimate. Gaussian tail sums now allow $M$ to increase after the length limit. On fixed windows the density changes by relative $`o(1)`$ on each unit cube, proving the comparison including normalization.

We also use a simpler bound for **all** columns, including boundary centers. If $`u/n`$ is a fixed distance from $`t/n`$, its total probability over such tables is exponentially small uniformly. Before conditioning this follows by Hoeffding. The conditioning probability is at least the iid mass of the single table $t$, which is inverse polynomial by factorials on its positive cells.

## Reduction to a low-information score

The starting point is the [six-cycle result](j20-depend-cycle-law-final.md) `2eaddf1a3`, with [independent check](j20-check-cycle-law.md) `8bec1a65e`. We spell out which parts transfer. All little-oh statements may be tested along any sequence of instances, including worst requests or components.

First use the [overlap localization](j20-depend-cycle-law-final.md#why-the-small-divergence-requirement-costs-no-fixed-overlap). For each request restrict positive approximants to its legal margin fiber and normalize. This can only increase their mass there. Split also on $`\lfloor\sqrt n\rfloor`$ initial letters. The empirical **edge vector** on the pins estimates $`u/n`$ to $`o(1)`$ uniformly except on $`o(1)`$ target mass by sampling without replacement. Use this vector as $p$ if its minimum is at least $`\eta/2`$, otherwise use the uniform reference. The target over iid reference $`U=p^{\otimes n}`$ is at most $`\exp(o(n))`$ on the good words for every compatible pinned index. This follows from the multinomial type size and continuity on the compact interior.

More explicitly, with index weights $`\lambda_i`$, component laws $`q_i`$, references $`U_i`$, log index count and log domination bound both at most $`d=o(n)`$, take $`\delta\downarrow0`$ with $`n\delta\to\infty`$ and $`\delta d\to0`$. Replace $`q_i`$ by the submass $`q_i^{1-\delta}U_i^\delta`$. Splitting overlap by proposal posterior as in the parent loses at most $`o(1)+\delta(d+H(\lambda))`$. For submass $`z_i`$ and normalization $`Q_i`$, the divergence identity gives $`\delta z_i D(Q_i\Vert U_i)\le-z_i\log z_i\le1`$. Discard vanishing weighted mass to obtain uniformly $`D(Q_i\Vert U_i)=o(n)`$. Each new law is still positive on its whole pinned fiber, with quadratic log score. The reference $p$ need not have the requested margins.

Fix such a law $Q$. Take orthonormal coordinates $`\phi(s)`$ on the span of differences of legal one-hot pairs after translating by a fixed legal point. Use $`d_0`$ for this fixed dimension. The differences span by construction. Every raw visible coordinate is affine in these features. The score consists of site terms and $`\phi^\top J\phi/2`$ for the stacked features, with $J$ symmetric. The parent measurement proof gives an **exact** representation by site terms and

```math
 \tfrac12\|M\phi\|^2-\tfrac12\|N\phi\|^2,\qquad  I(X;(M\phi,N\phi)+\zeta)=o(n) \qquad (2)
```

for standard Gaussian noise independent of the word $X$ under $Q$. Here are the dimension and support checks for this application.

1. In the [rank reduction](j20-depend-cycle-law-cut.md#the-reduction) the margin equations have bounded number and the pins use unary penalties. Heating the log ratio and the two replica splits use independent reference letters of positive floor. Ties still receive dummy fair signs. The random compression uses one half-difference per site. Each of $`d_0`$ fixed spanning differences has probability bounded below including the mask. The expected number of sites missed with $l$ independent masks is at most $`d_0 n(1-c)^l`$ for a constant $`c\gt 0`$. On covered sites the fixed right inverse has bounded norm. The disjoint minor and Gaussian completion argument uses at most $`d_0 n`$ scalar coordinates, so it gives $`J=D+L+E_0`$ with site diagonal $D$, rank $`r=o(n)`$ for $L$ and $`\|E_0\|_F^2=o(n)`$.
2. In the [factor recovery](j20-depend-cycle-law-cover.md#factorization-on-every-prescribed-cut) use exact real reports for the margins and pins. The two sign groups have fixed partial reports by division by two. The same spanning differences recover both sides after crossing every pair of independent lists of masks on disjoint sides. The input substitution on each site takes values in a fixed finite set since $`d_0`$ is fixed. The shift packing works on $`O(n)`$ scalar signs. Hence every disjoint cut has the two covered factors after cut-dependent omissions of $`o(n)`$ sites.
3. In the [integrated Gaussian balance](j20-depend-cycle-law-final.md#combining-the-cuts), adding a site costs at most $`d_0\log 2`$ in information for the auxiliary fair signs. Thus the adaptive trace error is at most $`d_0(\log 2)\sqrt{nr}=o(n)`$, and the residual has nuclear norm at most $`\sqrt{d_0 n}\|E_0\|_F=o(n)`$. Covering transfers to every input distribution on the fixed feature alphabet. The two measurements in (2) include the residual and may depend on the component.

These arguments use no alternating cycle relation. The cycle structure enters next. No low entropy of a noiseless real measurement is presumed.

## The joint fluctuation law

Use a uniform random reveal order independent of the word. The proof of the [scalar affine comparison](j20-depend-cycle-law-affine.md#random-reveal-and-approximate-translations) is used with the [Gaussian split](j20-depend-cycle-law-gauss.md#gaussian-split). We give the derivative and extraction explicitly because doing scalar limit laws for the individual chords would miss correlations and lattice aliases.

### Scores and states

Write $`c_s`$ for the column vector given by transposing row $s$ of $C$. Define

```math
 a(s)=c_s/p_s,\qquad b(s)=V a(s).
```

Under $p$ these vectors have zero mean by cycle cancellation. Their covariance matrices are $`R,V`$ respectively. In particular $`\sum_s b(s)c_s^\top=I_h`$. All entries are uniformly bounded. Write $`W=T/\sqrt n`$.

Let $Y$ denote the fixed additive report of margins and pins. Encode a pin by its two one-hot vectors, so its contributions are linear on letters. Observe $`U_+=M\phi+g`$ and $`U_-=N\phi+z`$ for independent standard noises. Use $`U_* = N\phi-z`$ only in the reverse comparison. Each pair $`(U_+,U_-)`$ and $`(U_+,U_*)`$ has sublinear information by (2). Let $`P,i,F`$ be the past set after $k$ steps, next site and future. Conditional on the initial observations, indices and past letters, denote the probabilities of $`X_i`$ by $`\pi_s`$. Define $`\gamma_{k+1}=a(X_i)-\sum_s\pi_s a(s)`$, $`\xi_{k+1}=V\gamma_{k+1}`$ and $`Z_k=n^{-1/2}\sum_{l\le k}\xi_l`$.

For fixed $`u\in\mathbb R^h`$ let $`G_k`$ average $`\exp(i u^\top Z_k)`$ over orderings of the past, where the imaginary unit in phases is written $i$. For a fixed partition use the state

```math
 r=(U_+,Y_P,N\phi_P-U_-/2,T_P).
```

Subscripts mean partial reports or contributions. The displacement $`d_i(s)`$ adds zero to the first entry and site contributions to the other three. After updating, the third coordinate is $`U_*/2-N\phi_F`$. Thus the new state is determined by $`U_+,U_*,X_F,T`$ and the fixed report. As in the Gaussian split, completing squares leaves the factor $`\exp(-\|N\phi-U_-/2\|^2)`$ times site factors and observation constants. Hence future expectations are functions of the updated state and the partition.

Let $`\mu`$ be the state law and $`\nu`$ its complex weighting by $`G_k`$, both given the partition. In mean over partitions and a uniformly chosen step, for any two letters $`s,t`$,

```math
 \mathbb E\|\tau_{d_i(s)-d_i(t)}\nu-\nu\|_1=o(1), \qquad (3)
```

also for $`\mu`$, where $`\tau`$ translates measures. The proof is the [parent translation argument](j20-depend-cycle-law-affine.md#random-reveal-and-approximate-translations). Specifically the posteriors of $`X_i`$ given the past observations and $T$, or given $`U_+,U_*,X_F,T`$ plus $`G_{k+1}`$ quantized on a polynomial grid, approach $p$ in mean TV. The entropy cost in each comparison is $`D(Q\Vert p^{\otimes n})+o(n)+O(h\log(n+1))`$, by (2), the count range and the grid. Divide by the number of remaining candidate sites, omitting a slowly vanishing fraction of extreme steps, and use Pinsker. The symmetrized weight on the prefix including $i$ does not distinguish its last position. The same order-averaging telescope gives $`\mathbb E|G_{k+1}-G_k|^2=o(1)`$ by bounded increments of the unscaled innovation. Consequently weighting the updated state by $`1_{X_i=s}/p_s`$ selects the translate of $`\nu`$ by $`d_i(s)`$ up to vanishing error using the past posterior. It can instead be removed at vanishing cost using the quantized new weight and reverse posterior. This proves (3) without revealing both signs of the negative measurement noise in a single entropy comparison.

### One direction at a time

Fix a chord $j$ with unit vector $`e_j`$. Put $`\nabla_j f(w)=\sqrt n(f(w+e_j/\sqrt n)-f(w))`$. Take tests $`f_k`$ of uniformly bounded supremum, $`\sum_{k\lt n-1}\|f_{k+1}-f_k\|_\infty=O(1)`$ and **only** $`\sup_k\|\nabla_j f_k\|_\infty=O(1)`$ on the scaled count lattice. Then

```math
 \frac1n\sum_{k\lt n}\left|  \mathbb E\, e^{i u^\top Z_k}  \left(\sqrt n\,\gamma_{k+1,j} f_k(W)-\nabla_j f_k(W)\right)  \right|=o(1). \qquad (4)
```

Here and below $`e_j`$ denotes a coordinate vector, distinct from an edge index. Let $`L(r+d_i(s))`$ be the expectation of $`f_k(W)`$ after that update. Evaluate at other states by the same future kernel, taking value zero when the remaining report is impossible. Translation of just the count coordinate shifts the argument of the test without affecting the kernel. Write $`L_s=L(r+d_i(s))`$ and $`\bar L=\sum_s\pi_s L_s`$. Averaged over steps and histories,

```math
 \mathbb E\sum_s\pi_s n |L_s-\bar L|^2=O(1).
```

Indeed for a common test this is bounded by its squared supremum by the Doob martingale sum of squares. For changing tests expand into the first test and increments over suffixes, using the triangle inequality in the stepwise square norm.

On good histories $`\pi_s\ge p_s/2`$ for every $s$. The remaining histories have vanishing probability and cost $`o(1)`$ in the scaled innovation term by Cauchy–Schwarz and the preceding energy bound. On good histories replace $`\pi_s(a_j(s)-\sum_t\pi_t a_j(t))`$ against $`\sqrt n(L_s-\bar L)`$ by $`C_{sj}`$ at vanishing mean cost using that same bound and posterior convergence. Use $`G_k`$ in place of the phase by averaging order. This leaves the signed sum of scaled differences from the fundamental cycle of $j$.

Pair its positive and negative edges as $`(s_l,t_l)`$ for $`1\le l\le m_j`$. Start at $`z_0=r+d_i(t_1)`$ and update $`z_l=z_{l-1}-d_i(t_l)+d_i(s_l)`$. Each scaled difference $`\sqrt n(L_{s_l}-L_{t_l})`$ can be translated from argument $r$ to $`z_{l-1}-d_i(t_l)`$ in the integral against $`\nu`$. This is a bounded number of translations from (3). To justify unbounded integrands, truncate differences radially at $B$ first. Removing their tails on good histories costs $`O(1/B)`$ by the energy bound. Extend the truncated integral to all histories, then translate with $`o(1)`$ error for fixed $B$. By (3) for $`\mu`$, the event that any translated term needs truncation has probability $`O(1/B^2)+o(1)`$ in the averaged law.

The untruncated sum telescopes to

```math
 \sqrt n\left(L(z_0+(0,0,0,e_j))-L(z_0)\right).
```

Indeed the margins, each pinned one-hot report and each linear measurement cancel along this cycle by $`AC=0`$. Its chord increment is exactly $`e_j`$. The last display is bounded **everywhere** by the directional test bound. Thus the cost of replacing the truncated sum by this endpoint difference is $`O(1/B)+o(1)`$. On good histories the endpoint difference is the conditional expectation of $`\nabla_j f_k(W)`$ after letter $`t_1`$. Insert $`1_{X_i=t_1}/p_{t_1}`$ instead by posterior convergence, then remove it by the past posterior given $T$, at vanishing cost. Let $B$ increase after $n$. This proves (4). No derivative in the other coordinates enters its proof.

### Gaussian extraction

Let $`G\sim N(0,V)`$ be independent of all other variables. For a bounded measurable test $H$ of modulus at most one, use

```math
 f(s,w)=e^{(s^2-s)u^\top V u/2}        \mathbb E_G[H(w+G)e^{i(1-s)u^\top G}],\qquad 0\le s\le1 .
```

Gaussian kernel differentiation gives uniformly bounded first and second derivatives for each fixed $u$, and

```math
 \partial_s f+i u^\top V\nabla f-(u^\top V u)f/2=0.
```

Telescope the expectations of $`\exp(i u^\top Z_k)f(k/n,W)`$. Expanding each increment and summing gives the step average of the phase times

```math
 \partial_s f + i\sqrt n\,u^\top \xi_{k+1} f - (u^\top\xi_{k+1})^2 f/2
```

up to $`o(1)`$. Use (4) for each coordinate with coefficients $`u^\top V`$ and approximate differences by derivatives. Replace the square in expectation by $`u^\top V u`$ using the past posterior given $T$ and the covariance of $b$. The differential equation cancels the result. The endpoints give

```math
 \mathbb E[e^{i u^\top Z_n} H(W+G)]
 =\mathbb E[e^{i u^\top G} H(W+G)]+o(1).
```

Hence for any bounded one-Lipschitz test $H$ of modulus at most one,

```math
 \mathbb E H(W-Z_n+G)=\mathbb E H(W)+o(1). \qquad (5)
```

Indeed $`Z_n,G`$ are tight by the martingale variance bound and (1). On a fixed large box of $z$, multilinearly interpolate $`H(w-z)`$ from a fixed fine grid of $z$ values. Extend the hat weights to decay to zero just outside the box and periodically repeat on a larger box. Approximate each by a trigonometric polynomial in $z$ using products of univariate approximations. The endpoint identity, used at each of the resulting finitely many frequencies, replaces $`Z_n`$ by the same $G$ appearing in $`W+G`$. The interpolation weights sum to at most one even off the box. Sending the approximation errors and tail probability to zero proves (5) uniformly without requiring tightness of $W$.

### Returning to joint lattice TV

For $`l=o(\sqrt n)`$ positive and **arbitrary** $`\psi`$ on $`\mathbb Z^h`$ of modulus at most one take the common test

```math
 f(x/\sqrt n)=n^{-1/2}\sum_{a=0}^{l-1}\psi(x+a e_j).
```

Then $`\nabla_j f=\psi(x+l e_j)-\psi(x)`$ on this lattice. Its bound is two, even though the other discrete derivatives may grow with $l$. The supremum of $f$ vanishes. In (4) with $`u=0`$ the innovation term therefore vanishes on average by the common-test energy bound. This proves asymptotic TV invariance under every such axis shift. Negative shifts follow by symmetry and any $`o(\sqrt n)`$ vector shift by the triangle inequality.

The rounded vector $`T'=\mathrm{round}(\sqrt n(W-Z_n+G))`$ has the same shift property by Gaussian continuity. Average any lattice test over a box of side $`\lfloor\alpha\sqrt n\rfloor`$ lattice shifts and interpolate on the scaled lattice. The Lipschitz constant is $`O_h(1/\alpha)`$ by cancellation of the two opposing box faces. For fixed $`\alpha\gt 0`$, (5) and rounding therefore compare these averages up to $`o(1)`$. For both count laws the cost of undoing this averaging tends to zero as $`\alpha\downarrow0`$ after the length limit, since otherwise a diagonal sequence of shifts of norm $`o(\sqrt n)`$ contradicts shift invariance. Thus $`T,T'`$ agree up to $`o(1)`$ in joint lattice TV.

## Concluding the price

The random center of $`T'`$ is $`T-\sqrt n Z_n`$. Reconstruct the edge table from its rounded center by adding $C$ times the change in chords to the current table. This changes entries by $`O_{\mathbb P}(\sqrt n)`$. The current table divided by $n$ approaches $p$ in probability by iid concentration and the divergence assumption. Thus except with vanishing probability the reconstructed table $t$ is feasible, in a compact interior, with $`t/n-p\to0`$ in probability. On the exception use any feasible column. In the approximating Gaussian mixture, rounding the center costs $`o(1)`$ TV after scaling by $`\sqrt n`$, and replacing $`V(p)`$ by $`V(t/n)`$ costs $`o(1)`$ on average by (1) and Gaussian continuity. The uniform column estimate therefore puts the law of $T$ within $`o(1)`$ of the required hull.

Projecting the retained overlap submixture to the chord counts cannot decrease overlap. Replace each retained count law by a hull element, fill unused mass arbitrarily in the hull, and use that the chord counts identify the table. This gives a hull fit of error at most the initial word error plus $`o(1)`$. All estimates hold uniformly on the retained lists by choosing any violating sequence. Taking requests approaching the supremum proves the claim.

Graph isomorphism transports the columns, irrespective of the chosen forest. Removing requests cannot increase the distance. For a fixed number of conditionally independent outputs on comparable growing lengths with any reachable tuples of requests, products multiply upper menu sizes and cost at most the sum of errors. In the reverse direction allow the joint decoder arbitrary couplings across outputs. Pinning the other arrays on a positive section preserves quadratic closure and the component count. At joint TV $`\epsilon\lt 1`$, the [overlap estimate](j20-depend-support.md#what-composes) gives a pin at error at most $`2\epsilon/(1+\epsilon)`$ for each reachable row. The pin may differ by row because the lower bound is row-wise and the resulting upper menu is common. Vanishing joint error with sublinear private bits is therefore equivalent to vanishing separate hull distances. No sharp fixed-error joint optimum follows from this pinning argument.

## A joint obstruction invisible on each chord separately

Take two chordless hexagons sharing just one edge, a graph with no rectangles. A spanning tree retains the shared edge and omits the last edge from each length-five path. Orient both fundamental cycle columns with the same sign on the shared edge. For $`n=11m`$ take $t$ with every entry $m$. The overlap makes the limiting covariance nondiagonal,

```math
 V=\frac1{385}\begin{pmatrix}6&-1\\-1&6\end{pmatrix}.
```

Let the target be $`H_t`$ conditioned on the two chord counts having equal parity. Each individual count marginal changes by $`o(1)`$ TV. Indeed shifting the **other** coordinate by one changes $`H_t`$ by $`o(1)`$ TV by the local estimate and swaps the parity classes without changing the tested coordinate. This also gives conditioning probability $`1/2+o(1)`$, so one column achieves joint error $`1/2+o(1)`$.

Conversely test equal parity intersected with the event that every cell is at least $`m/2`$. The target gives this event probability tending to one. For columns with any center cell below $`m/4`$, the event has exponentially small probability by the all-column bound. All other columns give equal parity probability $`1/2+o(1)`$ uniformly by their unit shift bound. Thus $`L_n=1/2+o(1)`$. A one-component fit of each marginal to vanishing error coexists with an exponential component requirement at every whole-word error bounded below one half by a fixed gap. This falsifies a version of the criterion that tests only coordinate projections.

## External and verification status

Before testing, the prior evidence was the [six-cycle result](j20-depend-cycle-law-final.md), its review and the [support theorem requiring exchange generation](j20-depend-support.md) `67c461598`. The board checkpoint predicted the joint hull law, its invariance and fixed parallel rule. It named correlated overlapping cycles and sublattice aliases as falsifiers. The local archive and primary searches covered bipartite supports, conditional hypergeometric laws and mixture inclusion for pairwise models.

The closest column theorem found is [Takayama, Kuriki and Takemura, v2, Theorem 4](https://arxiv.org/pdf/1510.02269v2#page=17). For fixed positive parameters and an integral interior ray of margins it gives uniform relative Gaussian approximation in a window wider than square-root scale and smaller than the two-thirds power. Delete one margin row per component of $A$, including each isolated vertex. The forest columns then have determinant of modulus one by leaf elimination, the remaining rows still span the constant function, and $`C^\top`$ gives the integer kernel basis. At the matching tilt its precision in chord coordinates is $`R/n`$. Our direct factorial estimate handles varying interior centers and margins. Their column result does not give the restriction on arbitrary visible quadratic competitors. [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204#page=6) uses support covers for exact mixture inclusion. Here the target may be approximated with positive leakage, the admissible interactions can depend on the label, and a whole-word TV gap forces exponentially many components. This is a resource statement for the specified private representation model. No claim about fitting from samples or solving an external open problem is made.

The additional argument beyond a single cycle is the joint derivative with directional regularity only, the inverse Gram covariance and the lattice recovery in the presence of overlapping cycles. Boundary types of nonvanishing mass, growing graphs and arbitrary within-type tilts remain outside this conclusion. Reopen the proof if the low-information decomposition or the directional translation fails.

[Lean](j20-depend-support-hull.lean) checks four lemmas at trust zero with the standard axioms. They are translated telescoping for any cycle length, the directed primitive, score duality and joint covariance conditional on the inverse Gram identity. [Python](j20-depend-support-hull.py) checks all 511 nonempty graphs on two sets of three vertices, 184 with cycles, with 397 exact covariance entries. It checks the shared-edge graph separately with exact coordinates and an enumeration of the full lattice at eleven sizes, plus numerical moments and parity at three sizes. The asymptotic proof is handwritten. No independent review of this extension or priority determination yet.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-support-hull.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-support-hull.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
