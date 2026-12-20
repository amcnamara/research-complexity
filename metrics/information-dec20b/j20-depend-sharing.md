# Sharing visible components across levels of a block count

DEPEND · Family 442 · j20-depend-sharing · 20 December 2026 · start `a2d8fe80e`. Author proof. Independent review and priority open. No change to class obligations.

## Result

Fix $`d\ge3`$. Partition $`dn`$ visible bits into $n$ disjoint blocks of size $d$. Write $k$ for the number of all-one blocks. Give $k$ **any** distribution $w$ on $`\{0,\ldots,n\}`$, varying arbitrarily with $n$, then sample a uniform word given $k$. Let $P$ be this target. A rival draws one hidden label and samples one visible quadratic Gibbs law on all bits. The graph, cross interactions, strengths, precision, computation and sampling randomness are unrestricted. Allow limits of positive components. Let $`D_n(K)`$ be the minimum whole-word TV error with at most $K$ labels.

We give a polynomial-size linear program $`L_n(b)`$ with an integer budget $`0\le b\le n`$ for exceptional blocks. The dimension and bit-size statements below concern fixed $d$. For any sequence $`\epsilon_n\in[0,1]`$,

```math
\begin{aligned} &\exists\, K_n=\exp(o(n)):\quad D_n(K_n)\le\epsilon_n+o(1)\\[0pt]
&\qquad\Longleftrightarrow\quad \exists\, b_n=o(n):\quad L_n(b_n)\le\epsilon_n+o(1). \qquad (1) \end{aligned}
```

Equivalently, the finite number $`\min_b\{b/n+(L_n(b)-\epsilon_n)_+\}`$ tends to zero. If it stays bounded away from zero, there are constants $`c,\eta\gt 0`$ with $`D_n(\lfloor e^{cn}\rfloor)\gt \epsilon_n+\eta`$ eventually. Indeed a violating subsequence with $`c,\eta`$ tending to zero would contradict (1) on that subsequence. Conversely, at tolerances strictly above an achievable limiting LP error, the explicit construction below suffices with subexponential count. A strict lower gap gives exponential order, since $`2^{dn}`$ point masses always suffice. These statements allow oscillating sequences by passage to subsequences. They do not decide exact equality at a fixed tolerance from limiting errors.

For $`d=2`$, (1) holds here **under the extra assumption** that $`k/n`$ tends in probability to the set $`\{1/4,1\}`$. The unbiased central regime permits arbitrary microscopic oscillations in either dimension range. Biased interior pair levels need another argument.

The [coordinator comparison](j20-representation.md) at `d839dcee2` charges separate level enforcement in its upper bound. Our target uses one uniform conditional model per level. That fact alone misses the costs below. We optimize over distributions of exceptional type and balanced remainder that allow the same component to generate many values of $k$. No step conditions the rival on $k$.

## The finite test and construction

Let $`a=2^d`$ and index a type $t$ by the $a$ possible letters $v$ in a block, with $`t_v`$ their multiplicities. Write $`\ast`$ for the all-one letter and $`p=1/a`$. The target type probability is

```math
P_{\rm type}(t)=\frac{n!}{\prod_v t_v!}\, \frac{w_{t_*}}{\binom n{t_*}(a-1)^{n-t_*}} .
```

The LP uses the following probability vectors on types as columns.

1. For each $`m\le b`$ with $`r=n-m`$ even and each type $s$ of size $m$, take $`s+T_r`$, where $`T_r`$ is the type of $r$ fair blocks conditioned on every coordinate having exactly $`r/2`$ ones. Its mass at $t$ of size $r$ with those margins is
```math
\frac{r!}{\prod_v t_v!}\binom r{r/2}^{-d}.
```
Use zero off these margins. This includes $`r=0`$.
2. Include deterministic types $t$ with $`n-t_*\le b`$.

Minimize TV to $`P_{\rm type}`$ over convex combinations, linearizing absolute values in the usual way. Thus the paid exceptions can be placed anywhere, while the summary has only $a$ counts of at most $n$, or $`O_d(\log n)`$ bits. The number of rows and columns is polynomial in $n$ by enumeration of types. Multinomial coefficients and powers in these rational columns have $`O_d(n\log(n+1))`$ bits or fewer. Rational inputs give a rational LP with polynomial encoding length. For approximate inputs an error $`\delta`$ in TV of the count histogram changes the optimum by at most $`\delta`$ by contraction and the triangle inequality. No precision in a Gaussian approximation is needed to run the LP.

For a column of the first kind, assign the prescribed $m$ letters uniformly over all placements. On remaining blocks use the uniform law with the indicated margins. At any fixed placement a single quadratic law in closure implements the pins and margins by a diverging penalty on the sum of squares of the affine violations. The second kind needs only placements of at most $b$ exceptions among all-one blocks. Each realization after averaging is invariant under block permutations, hence uniform at each type. TV on types equals TV on words for such laws. With $`N_n`$ columns the construction gives

```math
D_n\left(N_n\sum_{j=0}^b \binom nj a^j\right)\le L_n(b). \qquad (2)
```

This is subexponential when $`b=o(n)`$ by the binomial bound. It also explicitly prices small budgets. The other direction of (1) needs a converse for arbitrary quadratic scores.

## Eliminating macroscopic levels in orders at least three

For a single count level $k$, let $`p_f`$ be the one-block law assigning $`f=k/n`$ to $`\ast`$ and the remaining mass equally elsewhere. The uniform law on the level is dominated by $`(n+1)p_f^{\otimes n}`$ because $k$ is a binomial mode. We show that on any compact set of frequencies excluding $`p,1`$ the overlap with any subexponential quadratic mixture vanishes, uniformly, even if one takes **any mixture of these target levels**.

Suppose overlap stays positive. Split it over the disjoint levels and pick a level with overlap at least $`\rho/(n+1)`$ against the original full proposal, where $`\rho\gt 0`$ is a lower bound on the total. Normalize that level's common part and draw the posterior label of the proposal. Write $`\pi`$ for the resulting label distribution and $`u_j`$ for the retained law at label $j$, whose original component was $`q_j`$. Then

```math
\sum_j\pi_j D(u_j\Vert p_f^{\otimes n})\le \log K+2\log(n+1)+\log(1/\rho)=o(n),\qquad \sum_j\pi_j D(u_j\Vert q_j)\le \log((n+1)/\rho). \qquad (3)
```

The first bound is domination plus label entropy, the second follows by the divergence chain rule on the lifted overlap. This is a comparison of submass, with no structural assertion about the retained law.

Given the retained label take two independent words from $`u_j`$. Record the bitwise disagreement mask $Z$. Let $A$ encode first-word bits on agreeing sites and $B$ those on differing sites, using a blank at each unused site. Under the corresponding doubled $`q_j`$, conditional on the mask, $A$ and $B$ are independent. In the sum of the two log scores written in signs, every quadratic crossing the split cancels. Positive approximation gives this independence on each positive mask also in closure. It follows by (3) and the conditional product divergence identity that

```math
I(A;B\mid j,Z)\le 2\log((n+1)/\rho).
```

Here and below information conditional on the label averages over it. But the first inequality in (3) gives divergence $`o(n)`$ from independent blocks of the single-block doubled $`p_f`$ experiment, given the label. Hence the left side divided by $n$ differs by $`o(1)`$ from the single-block mask conditional mutual information under $`p_f`$. Indeed for each joint or projected block alphabet in the four-entropy formula, data processing bounds the sum of marginal divergences and the conditional total correlation by $`o(n)`$. Pinsker and continuity on a fixed alphabet give the averaged marginal entropy comparison, including when $f$ tends to zero.

To test the single-block independence, flip precisely bits two and three in the mask. Set bits beyond the first three to one in the agreeing side. Write $`z=(1-f)/(a-1)`$. Up to common scaling, the two rows indexed by bit one and columns indexed by the differing pair $`00,01`$ have determinant $`z^3(z-f)`$, since the four weights are $`z^2,z^2,fz,z^2`$. This is nonzero throughout the compact set, including at zero. Continuity contradicts the information bound. The argument uses the [two-copy split](j20-check-level.md#keep-dependence-after-retention) checked at `d193427f9`. In particular it does not assume a positive floor for the target.

## Keeping the right amount of proposal mass

Suppose $`\log K=o(n)`$ for proposals $`Q=\sum_j\pi_j q_j`$, now using their original weights. By the preceding step choose $`\tau_n\downarrow0`$ slowly enough that all overlap outside the central window $`W=\{|k/n-p|\le\tau_n\}`$ and endpoint window $`E=\{k/n\ge1-\tau_n\}`$ is $`o(1)`$. For pairs this is the additional target hypothesis. On $W$, $`P/U\le\exp(o(n))`$ uniformly for uniform $U$ on words. Indeed the binomial level probability at parameter $p$ is at least $`e^{-nD(\mathrm{Ber}(k/n)\Vert\mathrm{Ber}(p))}/(n+1)`$ by changing the parameter to the mode. On $E$, $`U(E)\le\exp(-\Omega(n))`$.

Apply the unnormalized powers of [MIX](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) at `f9abf67f5`, keeping the missing mass available. Put $`R=\sum_j\pi_j q_j^{1-\delta}U^\delta`$ and choose $`\delta\downarrow0`$ with $`n\delta\to\infty`$ and $`\delta(\log K+\sup_W\log^+(P/U))=o(1)`$. The following bounds hold.

* On $W$ the overlap falls by at most $`o(1)`$. At a word split the old overlap by the proposal posterior into $`v_j\le\pi_j q_j`$. The corresponding summand of $R$ is at least $`v_j\exp(-\delta(\log^+(P/U)+\log(1/\pi_j)))`$. Summing losses costs at most the displayed budget.
* The increase of mass on any set is at most $`\delta`$ by weighted arithmetic-geometric mean. By Hölder $`R(E)\le U(E)^\delta=o(1)`$. Thus the unused budget $`1-\|R\|_1`$ is at least $`Q(E)-o(1)`$.
* For $`r_j=q_j^{1-\delta}U^\delta`$ let $`z_j`$ be its mass. The normalized components remain quadratic and
```math
\delta\sum_j\pi_j z_j D(r_j/z_j\Vert U)\le \sum_j\pi_j(-z_j\log z_j)\le1.
```
Indeed the weighted divergences to $`q_j,U`$ with weights $`1-\delta,\delta`$ sum to $`-\log z_j`$ before multiplying by $`z_j`$. Powers preserve closure at fixed positive exponent.

Use the unused budget to cover the endpoint overlap, up to $`o(1)`$, by deterministic type columns, charging at most $`n\tau_n`$ exceptions. More explicitly take the type projection of the old overlap on $E$ and scale down only if needed. The retained $R$ contributes at most $`o(1)`$ there. If $`\|R\|_1=o(1)`$ there is nothing more to prove. Otherwise pass to a subsequence on which it is bounded below, and normalize it. The resulting mixture has average component divergence $`o(n)`$ from uniform. We next show its type law is within $`o(1)`$ TV of a mixture of first-kind columns with $`o(n)`$ exceptions. Rescale by its mass, then fill any unused probability arbitrarily with the all-one column. Overlap on disjoint target regions can only increase on projecting to types. This proves the required LP comparison once the next lemma is established, using the subsequence argument also for oscillating masses.

## Lattice lemma for high-entropy quadratic components

For any fixed $`d\ge2`$, suppose the average divergence of visible quadratic components from uniform is $`o(n)`$. We prove the asserted mixture approximation **on the entire type lattice**. The argument extends [MIX's pair fluctuation theorem](j20-mix-fluctuation.md) at `1aefabac7`. Independent Gaussian noise in weak convergence alone would not suffice.

For each nonempty $`S\subseteq[d]`$ use the coordinate $`T_S=\sum_i\prod_{a\in S} x_{ia}`$. Singletons give the affine margins $A$, the other $`h=2^d-1-d`$ coordinates form $B$. With the empty coordinate $n$ fixed, inclusion-exclusion is an integer inverse from $`(A,B)`$ to types. Write $`\sigma_{ia}=2x_{ia}-1`$. With rows and columns indexed by nonsingleton sets define

```math
M_{S,J}=2^{-|S|}\mathbf1_{\{J\subseteq S\}},\qquad \Sigma=MM^\top .
```

This matrix $M$ is invertible by triangularity. We will construct a record $`R_0`$ determining $A$ and a real center $`c=\mathbb E[B\mid R_0]`$ such that, for $`G\sim N(0,\Sigma)`$ independent of the record,

```math
\mathbb E\,\mathrm{TV}\left(\mathcal L(B\mid R_0),      \mathcal L(\mathrm{round}(c+\sqrt n\,G)\mid R_0)\right)\to0. \qquad (4)
```

Rounding is coordinatewise on $`\mathbb Z^h`$ with no restriction to valid types.

### Group splitting and the central frequencies

Reveal the label. In each round draw a fresh second word independently from the **current** conditional law and record its disagreement mask against the first word. By cancellation the two new groups in each old group are independent quadratic laws conditional on all history. At a fixed number of rounds the result also holds in closure by continuity on positive histories. With expected conditional deficit $`d_j`$ from uniform after $j$ rounds and expected deficit $`e_j`$ of the next mask from uniform, bijectivity of the two-copy map gives $`d_{j+1}+e_j=2d_j`$. Choose $`g=2^\ell\to\infty`$ slowly enough that $`g(d_0+\log(n+1))=o(n)`$. Both the final deficit and the divergence of the mask history from independent fair masks given the original label are $`o(n)`$.

Freeze all letters of blocks having two positions in the same final group. Their expected number is $`o(n)`$ since under independent masks the block collision probability is at most $`\binom d2/g`$ and any fixed positive fraction of collisions has exponentially small probability. Use binary divergence on that event. Revealing those letters adds $`o(n)`$ to the expected deficit, preserving group independence. Within each group reveal the sum for each bit position, fixing the margins for a further cost $`O_d(g\log(n+1))`$. Apply [the bounded covariance record](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs) separately within groups. In brief, at variance $`t^2\gt 64`$ in a unit direction reveal its centered projection rounded to an integer. The entropy is at most $`2+t`$ by comparison with weights $`2^{-|k|}/3`$, while the squared norm of the mean grows in expectation by at least $`t^2-1/4`$. Iterate to termination. The final mean square is bounded by twice the final deficit by marginal Pinsker, so the entropy paid is at most the initial deficit at this step.

Call the resulting record $`R_0`$. Conditional groups on the remaining sites are independent, have sign covariance operator norm at most 64 and still have summed deficit $`o(n)`$ in mean. For the remaining signs write $`m=\mathbb E[\sigma\mid R_0]`$, $`V=\sigma-m`$. Couple within groups to fair independent signs $`U'`$ by successive maximal couplings against a fresh fair sign, independently across groups. With $`e=V-U'`$ we have

```math
\mathbb E\|m\|^2=o(n),\qquad \mathbb E\|e\|^2=o(n).
```

Indeed summed conditional squared means given the preceding draws are at most twice the deficit by the chain rule. The mismatch probability is half the absolute conditional mean, so Cauchy–Schwarz bounds the expected mismatch count by $`o(n)`$. Centering differences only reduces second moments.

For each $J$ of size at least two, on unfrozen blocks the sum of products of signs at positions $J$, minus its conditional mean, differs in mean square by $`o(n)`$ from the corresponding sum using $`U'`$. Here are details for the higher degrees.

* Expand into $`m,V`$. The all-mean term is the conditional mean by distinct groups. For the term containing only $V$ factors telescope against $`U'`$, making one factor $e$ in each difference. Each remaining sum has either a mean factor and at least one centered factor, or an error factor and at least one other centered factor. Take one small factor ($m$ or $e$), and mark a different centered position.
* For a fixed such sum, sort terms by the unordered set of groups carrying centered factors. Distinct sets are conditionally orthogonal since an unshared group occurs once with mean zero. Within one set split further by assignments of its groups to those positions, losing at most $`d!`$ by Cauchy–Schwarz. Holding all groups but the marked one fixed, its centered coordinates have covariance norm at most 64, or one for the fair signs. Each block uses a distinct marked coordinate. Its coefficient is bounded in absolute value by a constant times its small factor, since the other factors are bounded and no other centered factor uses the marked group. The sum of squared coefficients over all classes has expectation $`o(n)`$ by the two norm bounds.

Expanding $`x=(1+\sigma)/2`$ now gives $`(B-c)/\sqrt n`$ equal up to $`o_{L^2}(1)`$ to $M$ times the normalized vector of fair sign product sums on unfrozen blocks. Its summands are iid given the record, centered with identity covariance before applying $M$, and their number divided by $n$ tends to one. Consequently the conditional characteristic functions converge at every fixed frequency in mean absolute error to those of $G$ by the iid CLT. Also $`\mathbb E\|B-c\|^2=O(n)`$.

### Uniform Fourier tails despite arbitrary interactions

We give the extra smoothing argument. Throughout, constants may depend on fixed $d$. For $`\theta\in[-\pi,\pi]^h`$ the phase on a single letter is $`\sum_S\theta_S\prod_{j\in S}x_j`$ over nonsingletons. Some two-bit face has mixed difference $`\beta`$ at distance at least $`c_d\|\theta\|`$ from $`2\pi\mathbb Z`$. Indeed every $`\theta_S`$ is an alternating sum of such differences, by fixing two positions in $S$, varying the rest of $S$ and setting the other bits to zero. This works modulo $`2\pi`$ as well.

Before seeing frequencies assign disjoint chunks of blocks of positive fixed fractions to all pairs of positions. Within each chunk choose all blocks whose assigned first position is on side zero of the first mask and second position on side one. Exclude frozen blocks. Additionally condition on all bits outside these pairs. For every pair and every assignment of its $`d-2`$ outside bits we have at least $`\kappa n`$ chosen instances except on a set of probability $`o(1)`$ for a fixed $`\kappa\gt 0`$. In fact the joint divergence of the unrecorded first word and the masks from independent uniforms given the label is $`o(n)`$ before the extra revelations, by the deficit recursion. Under that reference this follows with exponentially small failure by independent blocks. Excluding $`o_{\Pr}(n)`$ frozen blocks does not affect the assertion.

Given $`R_0`$ and the extra bits, the two strings $`X,Y`$ on the chosen endpoints are independent since they belong to different first-mask sides. Their expected conditional deficits still sum to $`o(n)`$ by the chain rule. For a sufficiently small fixed $`\zeta\gt 0`$, trim each side where its density relative to fair exceeds $`e^{\zeta n/2}`$. The expected removed mass is $`o(1)`$ by the deficit bound and the bound $`1/e`$ on the mean negative log-density part. Discard environments failing the face counts or losing over half on either side. Normalize the good sides separately, giving maximum density $`e^{\zeta n}`$ for large $n$. This changes the joint law by $`o(1)`$ in TV when the discarded environments are omitted as submass. Crucially **the same trimming works for every frequency**.

At a good environment the phase up to a constant is

```math
\sum_j(\alpha_j X_j+\gamma_j Y_j+\beta_j X_jY_j).
```

At least $`\kappa n`$ positions have the mixed angle just identified. We prove that the characteristic function has magnitude at most $`C\exp(-c n\|\theta\|^2)`$ with uniform positive constants. The binary branching argument follows [Rao and Yehudayoff, Lemma 8, PDF page 8](https://homes.cs.washington.edu/~anuprao/pubs/GapHam.pdf#page=8) with varying phase increments.

Fix $X$. Reveal $Y$ sequentially. At a prefix let the two branch probabilities be $`p_j,q_j`$. The two child complex expectations have magnitudes $`a,b`$ and relative angle $`\phi_j+\beta_j X_j`$, where $`\phi_j`$ absorbs $`\gamma_j`$ and the future phases and depends only on the $Y$ prefix and $`X_{\gt j}`$. Ignore the phase of the $X$-only part throughout. If a child has zero magnitude choose its argument arbitrarily. Write $`s_j=\sin^2((\phi_j+\beta_j X_j)/2)`$. The squared magnitude at the node is

```math
(p_j a+q_j b)^2-4p_jq_jab s_j \le(1-p_jq_j s_j)(p_j a^2+q_j b^2).
```

This follows from $`(a-b)^2+4ab s_j\ge s_j(a+b)^2`$. Iterate and apply Jensen in $X$ to bound the squared characteristic magnitude by $`\mathbb E\prod_j(1-p_jq_j s_j)`$.

Except with exponentially small probability fewer than $`\kappa n/2`$ visited nodes have $`\min(p_j,q_j)\lt 1/4`$. Indeed for fair law $U$ and trimmed side law $V$, the expectation under $V$ of $`\sqrt{U(Y)/V(Y)}\exp(c_0 N_{\rm bad})`$ is at most one for small absolute $`c_0\gt 0`$, by iterating the factor $`(\sqrt{p_j}+\sqrt{q_j})/\sqrt2`$, uniformly below one at a bad node. Apply the maximum density bound with $`\zeta`$ sufficiently small. Now fix a good $Y$ path and expose $X$ in reverse order. At each remaining large-angle node at least one choice yields $`s_j\ge\sin^2(\beta_j/2)/4\ge c'\|\theta\|^2`$ by the sine subtraction formula. Under fair $X$, a positive fraction of these successes thus occurs with exponentially small failure, by domination of fair coin tosses. The same holds under the trimmed law by reducing $`\zeta`$ again. This proves the tail estimate, absorbing the exceptional exponential into it on the compact torus.

### From Fourier control to the actual columns

Average the good trimmed sublaws back over the extra bits given $`R_0`$. Their conditional characteristic functions still have the uniform bound, while their central convergence in mean is unchanged because the expected TV modification is $`o(1)`$. For the conditional trimmed masses $`p'_R`$ of $B$, Fourier inversion with the change of variables $`u=\sqrt n\,\theta`$ gives

```math
\mathbb E\sup_{z\in\mathbb Z^h} \left|n^{h/2}p'_R(z)-\phi_\Sigma((z-c)/\sqrt n)\right|\longrightarrow0 .
```

Indeed the expected absolute difference between the centered characteristic functions and the Gaussian one is dominated on the rescaled torus by an integrable Gaussian envelope, taking the trimmed transform zero outside. Use dominated convergence and the inverse Fourier formula for the normal density $`\phi_\Sigma`$. On every ball of radius $`L\sqrt n`$ about $c$, there are $`O_L(n^{h/2})`$ points. Replacing density samples by unit-cell integrals costs $`o(1)`$ in summed error there by uniform continuity. The expected tail of the original law is $`O(1/L^2)`$ by the second moment, and likewise for the rounded normal. Undo the trim and let $L$ grow. This proves (4). Compare [COINS, equation (4)](j20-coins-symmetry.md#product-estimate-and-fourier-inversion) at `29cc87205` for the inversion step with a different observation model.

Conditional mean types differ from the uniform type by $`o_{\Pr}(n)`$, since the original unconditional divergence is $`o(n)`$ and iid type deviations by fixed fractions are exponentially rare. Use boundedness and conditional expectation. Round $c$ coordinatewise and invert with the actual integer $A$ to get an integer type $t$ within $`O_d(1)`$ of that conditional mean. It is nonnegative except with probability $`o(1)`$. Take $`r=a\min_v t_v`$ and $`s=t-(r/a)\mathbf1`$. Thus $`m=n-r=o_{\Pr}(n)`$. Discarding $`o(1)`$ mass permits a deterministic $`b_n=o(n)`$ bounding $m$.

The first-kind column for $s$ has the actual affine margins. Its remaining $B$ coordinates are within $`o(1)`$ TV of the rounded normal in (4). To see this, the vector of all nonempty monomial sums on $r$ fair blocks has a lattice normal local limit by Fourier inversion. The one-letter support includes zero and the evaluations at every nonempty subset, a triangular integer basis with diagonal one. The characteristic modulus is therefore strictly below one off the origin in the torus, and bounded by $`e^{-c\|\theta\|^2}`$ near it by positive covariance. Taylor expansion at zero and the preceding inversion argument give uniform scaled point errors tending to zero. Divide the joint masses at the mean margins by their probability, asymptotic to $`(2/(\pi r))^{d/2}`$ by the central binomial formula. The conditional Gaussian has covariance $`\Sigma`$ per block because singleton signs are orthogonal to all higher sign products. This gives convergence in TV by summing first on balls of fixed scaled radius and then using total mass one. Adding $s$ translates the center to $`\mathrm{round}(c)`$. Replacing $r$ by $n$ and this center by $c$ costs $`o(1)`$ by continuity in TV of nonsingular normals after rescaling and contraction under rounding, since $`r/n\to1`$. All conclusions hold in mean over the records by boundedness. This completes (4), the column approximation and (1).

## What the criterion distinguishes

**Broad and sparse weights.** The binomial histogram $`\mathrm{Bin}(n,p)`$ gives uniform words and one label. A law tending in TV to that histogram also costs one at every fixed positive tolerance eventually. At the opposite endpoint, a fixed number of holes $`n-k\le b`$ permits polynomial cost by (2). In contrast, suppose all but $`o(1)`$ of the target mass lies on $`o(\sqrt n)`$ central count values with $`k/n\to p`$ uniformly there. Every first-kind column with $`m=o(n)`$ assigns those values $`o(1)`$ mass. Indeed the lattice estimate for the balanced bulk gives a rounded normal of variance of order $n$ in the full-set coordinate, up to $`o(1)`$ TV, uniformly over shifts. Endpoint columns miss them. Hence any fixed positive overlap costs exponentially many labels. This generalizes the [central pair level](j20-check-level.md) and shows why the uniform upper cannot be explained by charging each of its individual central levels.

**Alternation on adjacent levels.** For $`0\lt \alpha\le1`$ let

```math
P(x)=U(x)\frac{1+\alpha(-1)^k}{1+\alpha(1-2p)^n}.
```

The limiting error with any subexponential count budget is exactly $`\alpha/2`$. Uniform gives the upper bound. For the lower bound test even $k$ in a central window shrinking in frequency but much wider than $`\sqrt n`$ in counts. The target mass tends to $`(1+\alpha)/2`$. First-kind columns at sublinear budgets have even probability $`1/2+o(1)`$ uniformly by the rounded normal approximation. For example translating that normal by one changes TV by $`O(1/\sqrt n)`$ and exchanges the parities after rounding. Endpoint columns miss the window. Apply (1). This also works for $`d=2`$. The same argument gives asymptotic uniformity of residues modulo any fixed integer on the first-kind columns. A continuous CLT without the lattice estimate would miss this obstruction.

**A residual tilt.** Take $`d\ge4`$. Inside each count level reweight by $`\exp(\lambda\sum_i\chi_i)`$, where $`\chi_i`$ is the product of the first three signs of block $i$ and $`\lambda\ne0`$ is fixed. Keep the count masses arbitrary. Every subexponential proposal now loses asymptotically all overlap on any compact frequency range in $`[0,1)`$. In (3) use the one-block law with mass $f$ on the all-one letter and remaining probabilities proportional to $`\exp(\lambda\chi)`$ elsewhere. This gives the same conditional law and mode bound. Set bit four to zero in the agreeing side of the three-bit test. On the face the two copies have equal parity products. The conditional weight matrix on the two rows and two columns used there is proportional to a matrix with diagonal entries $`e^{-2\lambda}`$ and off-diagonal entries $`e^{2\lambda}`$, up to exchanging rows. Its determinant is nonzero. Thus the overlap assertion follows as before. Concentration at $`k/n\to1`$ still permits subexponential point masses. In particular the very same binomial histogram gives one label before the residual tilt and exponential cost afterward at every fixed TV tolerance below one.

## A matching intermediate order

For $`d\ge3`$ let the blocks be iid with law $`p_{p+h}`$ from (3), with $`h=h_n`$ of either sign, $`n^{-1/2}\ll |h|\ll1`$ where $`\ll`$ denotes little-oh. This is the count family with weights $`\mathrm{Bin}(n,p+h)`$. At every fixed TV tolerance strictly between zero and one the optimal log count is

```math
\Theta_d(n|h|) \qquad (6)
```

with constants also allowed to depend on the tolerance. The LP classification alone gives no rate here.

For the upper bound, independently leave each block fair except with probability $`\theta=|h|/(1-p)`$ for positive $h$ or $`\theta=|h|/p`$ for negative $h$. In an exception pin it to the all-one letter or respectively to a uniformly chosen other letter. This realizes the target exactly as an average of product components. Draw $M$ independent components and average their word masses. The expected chi-square divergence of that average from $P$ is

```math
M^{-1}\left[\left(\sum_v \frac{\mathbb E q(v)^2}{p_{p+h}(v)}\right)^n-1\right]\le M^{-1}(\exp(O_d(n|h|))-1),
```

where $q$ is the random single-block distribution. Indeed the variances sum to $`O_d(\theta)`$ and the denominators are bounded below. Cauchy–Schwarz and averaging give the claimed count.

For the lower bound use the [earlier mask method](../information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask) for a retained distribution at fixed overlap. Let $u$ be the normalized common part with overlap $`\rho`$ bounded below. Draw its proposal posterior label $J$ and write $`u_j`$ for the conditional word law. Relative to uniform put

```math
D_*=\mathbb E_J D(u_j\Vert U)\le\log K+(D(P\Vert U)+\log2)/\rho=\log K+O(nh^2+1).
```

The estimate follows by splitting $P$ into common and residual parts. For $`T=\sum_i\chi_i`$, $`\mathbb E_P T=nh/(1-p)`$ and $`\mathrm{Var}_P(T)\le n`$, so $`\mathbb E_u T=nh/(1-p)+O(\sqrt n)`$ by domination. We prove

```math
|\mathbb E_u T|\le O_\rho(D_*+\sqrt n).
```

Double conditionally as in (3) with the same label. The conditional mutual information of the sides given $`J,Z`$ is at most $`2\log(1/\rho)`$, and the expected conditional first-word deficit from uniform is at most $`2D_*`$ by the bijection with the mask. Retain triples with agreement pattern $`(+,-,-)`$ in signs. For one triple given the label let $`m_S`$ be the expected product on subset $S$. Expanding the three mask indicators gives

```math
\mathbb E[\chi\,\mathbf1_{(+,-,-)}\mid J]=\tfrac14(m_{123}+m_1m_{23}-m_2m_{13}-m_3m_{12}).
```

The proper products cost $`O(D_*)`$ in summed absolute expectation by $`2|ab|\le a^2+b^2`$, marginal Pinsker and disjointness.

To bound the left sides summed, condition on $`J,Z`$ and expose the retained triples in order. At each step write $X$ for the first sign and $Y$ for the product of the other two. Given the past, the absolute product of their means is at most the current triple deficit by Pinsker and subadditivity. The absolute covariance is at most $`\sqrt{2 I(X;Y)}`$ under this conditional law by Pinsker against its product marginals. Summed expected deficits cost at most $`2D_*`$ by the chain rule. Summed conditional mutual informations cost at most the total between sides. Indeed take the three entropy chains of the two projected strings and their joint law, conditioning each separate entropy additionally on the other past to get a lower bound. Cauchy–Schwarz thus costs $`O_\rho(\sqrt n)`$ for the covariance sum. This proves the display and forces $`\log K=\Omega(n|h|)`$, proving (6). The argument uses no closure of quadratic laws under marginalization.

## Observations, verification and open range

A permutation between two disjoint partitions preserves the competitor family and maps their targets with the same count histogram exactly. Thus the optimal cost and the LP values are independent of the partition. Implementing the placements in (2) needs the actual blocks. Estimating or finding them is a separate question. Compare [VALUE on hidden counts](j20-value-hidden-count.md) and [SYNTH on signed scans](j20-synth-identify.md#when-the-relevant-count-is-hidden) at `7260e93ba`. The latter test uses the alternating family above, where the representation threshold is $`\alpha/2`$. Its observation bound alone does not prove this threshold.

The [Python replay](j20-depend-sharing.py) enumerates the rational columns and verifies matching primal and dual certificates for nine small disjoint-column instances, including central and alternating weights. It checks 101 nonuniform moment identities and 64 mask determinants. [Lean](j20-depend-sharing.lean) verifies the scalar branch contraction, two-angle comparison and mask identity at trust zero with standard axioms. The entropy and conditional independence steps, Fourier inversion, approximation theorem and rates are handwritten. Independent review should challenge the simultaneous trimming across all frequencies, the release of the unused endpoint mass, and the transfer of the conditional Gaussian to exact balanced columns.

The unquantified little-oh in (1) does not determine the smallest polynomial or intermediate budget in general. In particular $`b=o(n)`$ can entail superpolynomial count in (2). The main missing extension for arbitrary pair histograms is a replacement for the near-uniform splitting argument at a biased interior frequency. At $`d=2`$ the one-block background of any fixed interior frequency is itself quadratic. The three-bit determinant test cannot discard it.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-sharing.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-sharing.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
