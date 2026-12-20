# Stationary realization after noise, independent check

CHECK · `j20-check-stationary-noise` · start `f0732f528` · 20 December 2026. [RANK](j20-rank-stationary-noise.md) `33356a11e`, (1)–(6). Prior exposure to stationary realizations and finite cut ranks is retrospective. Before opening the parent I recorded possible failures from diffuse tails, phase changes, intermediate lengths and uncharged initialization.

**Confirmed by hand.** For every stationary finite-alphabet process of finite full real Hankel rank $r$, every strictly positive finite memoryless observation channel gives a single exact stationary finite hidden Markov model (HMM). The converse holds for linearly injective observation channels. Independent uniform replacement of fixed probability strictly between zero and one satisfies both premises. Exact simulation here means equality of all word probabilities after observation. Even binary rank three permits arbitrarily large minimum homogeneous state count at a fixed positive replacement rate below one.

[Boyle and Petersen, Theorem 4.38, p. 38](https://petersen.web.unc.edu/wp-content/uploads/sites/17054/2018/04/06Jan2010.pdf#page=38) give Heller's corrected criterion for the reduced stochastic module. Its cone must contain the initial element, support a nonnegative terminal functional, be invariant under the positive word algebra, be pointed and be finitely generated. Finite linear dimension alone supplies no such finite generation. Here it is obtained on conditional blocked laws after noise, then implemented directly with all phases paid. No claim of priority, channel classification or efficient synthesis.

## Disjoint events and phase splitting

The two-sided extension exists by consistency on intervals, using stationarity to delete first symbols. Let $`\mathcal T`$ be the intersection of completed futures. At each cut the past versus future pairing has rank at most $r$. Indeed for any finite families of bounded functions of the two halves, approximate in mean square by functions on adjacent finite intervals. Those pairing matrices factor through the corresponding Hankel submatrix. All size $`r+1`$ minors vanish also in the limit.

Suppose there were $`r+1`$ disjoint positive tail events. Approximate each indicator in mean absolute error less than its own mass divided by $`2(r+1)`$ by a cylinder, and put a common cut to the right of every approximating cylinder. All original indicators are still future tests. Pair the approximants against these indicators. Each diagonal entry beats the sum of the absolute off-diagonal entries in its row, contradicting the rank bound. Successive splitting therefore stops with at most $r$ atoms covering the space modulo null sets. Invertibility and invariance permute these atoms. Let $p$ be a common period.

On one atom $A$ group $p$ successive letters as one symbol. The conditional law is stationary for this blocked shift. At an aligned cut its past-future pairing factors through the original pairing by putting $`\mathbf1_A/P(A)`$ on the future test. Thus the blocked rank stays at most $r$. The blocked future tail is trivial. A conditional tail indicator extended by zero off $A$ belongs to each completed original aligned future. These cuts are cofinal and $A$ is an atom. There is no claim that the one-site shift preserves this conditional law or even the dimension of its predictive span.

This gives the needed mixing directly. For a fixed bounded centered function of an aligned finite past, its projections onto the successive blocked future spaces tend to zero in mean square. Indeed nested orthogonal projections have squared differences equal to differences of squared norms, so they converge to an element of every future space with mean zero. Correlations against arbitrary bounded shifted cylinder indicators therefore vanish by Cauchy–Schwarz.

## One inner polytope per phase

Fix the atom. Use the parent's notation $K$ for the closed convex hull of normalized clean block predictive rows, $`\pi`$ for their unconditional law, $C$ for the positive cone on $K$ and $T$ for the update forgetting one block. These are finite dimensional because the empty-word coordinate fixes normalization and finitely many word coordinates determine the row span. Thus $K$ is compact and $C$ closed. The mass of a cone element is its empty-word coordinate. Slicing a predictive row by a clean block gives the next row times the block probability, or zero. Hence slicing preserves $C$.

For each past length, $`\pi`$ is the barycenter of all the corresponding positive-past rows with strictly positive weights. A supporting functional maximal there is constant on all those rows, for every length. This proves relative interior. On the translation space use the ball $`B=(K-\pi)\cap(\pi-K)`$. By mixing, $`T^n`$ sends every member of a finite affine basis of predictive rows to points converging to $`\pi`$. Since affine coefficients in that basis are bounded on $K$, one common $n$ for the finitely many atoms gives $`T^n K\subseteq\pi+B/2`$ in each. A singleton needs no norm argument.

Put $`g=pn`$, $`w_*=\min W`$ and $`c=w_*^g/2`$. For any observed word $y$ of length $g$, its unnormalized update is a sum over all clean words with weights between $`2c`$ and one. In cone order on the chosen atom this gives, for all $`x\in K`$,

```math
 c\pi\preceq 2c T^n x\preceq F_y x\preceq T^n x\preceq 3\pi/2 .
```

The outer inequalities follow by scaling the two points $`\pi\pm2(T^n x-\pi)\in K`$ and adding nonnegative multiples of $`\pi`$ as needed. The update has mass $`b\in[2c,1]`$. Therefore $`z=F_y x/b`$ satisfies $`z\succeq c\pi`$ and $`cz\preceq\pi`$. In particular $`z+cB\subset K`$ by retaining the mass $c$ on an arbitrary $`\pi+s`$ for $`s\in B`$. Also $`\pi\pm c(z-\pi)\in K`$ by convexity for the plus sign and positivity of $`\pi-cz`$ for the minus sign.

For an independent construction truncate just once. In translation coordinates take

```math
 L=(K-\pi)\cap (c^{-1}+c)B .
```

Every required center $`z-\pi`$, including zero for the initial law, has its whole translate of $`cB`$ in $L$. Take a maximal $`c/2`$-separated net of $L$. In any direction of dual norm one the maximum over the net falls short of the maximum on $L$ by at most $`c/2`$, whereas each center is below that maximum by at least $c$. Separation puts every center inside the convex hull of this one net. Translating back gives legal vertices in $K$, so the same inclusion applies to their next updates. Disjoint open balls of radius $`c/4`$ about net points give the bound

```math
 \left(1+4(c^{-1}+c)/c\right)^{\dim K}
 \le (5+80w_*^{-2g})^{r-1}.
```

A singleton uses one vertex. This verifies (5) without assuming any common geometry across the atoms.

## One fixed rule and all lengths

At a vertex choose $y$ with its update mass and a destination with the convex coefficients just obtained. The unconditional sum of masses is one by summing the memoryless channel and using clean normalization. Multiplying a convex state distribution by this transition for a fixed $y$ represents exactly the unnormalized update by linearity. Starting with coefficients of $`\pi`$ proves equality for every concatenation. Marginalization gives incomplete final blocks.

A site rule draws the entire block and destination on its first step, retaining only destination and pending suffix after emitting the first letter. The empty suffix marks a block start. With $a$ atoms and $q$ output letters the multiplicative charge is $`a\sum_{j=0}^{g-1}q^j`$, retaining every label. Mixing the initial atom distributions by their probabilities gives the original stationary output law after observation. If the initial hidden distribution is $`\mu`$ and the transition ignoring letters is $M$, all $`\mu M^j`$ give that same output law. Any subsequential limit of their Cesàro averages is stationary since shifting the average changes it by $`(\mu M^n-\mu)/n`$. Each finite word probability is linear and continuous in the initialization. This costs no states.

Conversely the noisy Hankel matrix through length $k$ on both axes is the clean one acted on by direct sums of tensor powers of the channel through $k$, including the identity on the empty word. A linear left inverse recovers its rank. Every finite minor is included eventually, and an HMM factors each such matrix through its state set. For uniform replacement the constant direction is fixed and the complementary direction space is scaled by $`1-\tau`$, ensuring invertibility for $`\tau\lt1`$.

## Rank and lack of a uniform cost

[Fanizza, Lumbreras and Winter v2, Theorem 6](https://arxiv.org/pdf/2209.11225v2#page=6) give a spectral obstruction as an angle varies for internally depolarized instruments. Here the sum transition is unchanged under exterior replacement, and the two-letter correlation exposes its eigenvalues.

Use the parent's even $`m\ge4`$ polygon, $`\delta=1/(8m^3)`$, $`\lambda=(1-\delta)e^{2\pi i/m}`$ and $`d=((1-\tau)\delta/2)^2`$. The probability times next state mean for a fixed letter and its probability are affine in the hidden coordinate $v$ by conditioning on the fair reset destination. This gives a three-real-coordinate recursion counting mass. Ignoring output sends $v$ in expectation to $`\lambda v`$, so a stationary start has mean zero. On reset the average sign before noise is $`\mathrm{Re}(v)/2`$ and its product with the new coordinate averages to $`1/2`$. Rotation contributes zero to both sign averages. The lag with $j$ intervening sites is consequently $`d\,\mathrm{Re}(\lambda^j)`$. In the past and future use the constant and the two nearest signs on each side. The pairing matrix splits into a unit entry and a two-by-two Hankel block of these lags whose determinant is $`-d^2(\mathrm{Im}\,\lambda)^2\lt0`$. These functions are linear combinations of length-two indicators, proving exact rank three.

For any homogeneous HMM the same lag sequence is of the form $`u M^j v'`$ by signing the endpoint matrices and summing the others. Its generating function has uncanceled poles at the reciprocals of $`\lambda`$ and its conjugate, so $M$ has eigenvalue $`\lambda`$. Normalize a right eigenvector to have one coordinate one and all moduli at most one. Starting there, the random coordinate at step $j$ has mean $`\lambda^j`$. Its expected squared distance to $`e^{2\pi i j/m}`$ is at most $`2(1-(1-\delta)^j)\le2j\delta`$. Thus for each $`0\le j\lt m`$ some coordinate is within $`1/(2m)`$ of that root. The disks are disjoint since the root spacing is at least $`4/m`$. Exactly $m$ states are necessary and sufficient. The example permits no rank-only bound even for a fixed binary channel. It gives no approximate lower bound from these tiny correlations.

## Reproduction

[Python](j20-check-stationary-noise.py) takes iid bits of bias $`1/5`$, each repeated twice with uniform phase. The aligned phase has a point hull, the split phase a segment parameterized by the probability of the pending bit. For the latter take as vertices the two posteriors after seeing the first half through the channel. The unconditional bias is between them and every two-letter update ends at one of them. Three block labels and four reachable pending states give seven paid states. The script verifies stationary averaging and 6,138 word probabilities by exact rational arithmetic for reversed, nearly singular and highly skew channels.

Run `python3.13 -B metrics/information-dec20b/j20-check-stationary-noise.py` and from the math checkout run `lake env lean --trust=0 -DwarningAsError=true` on the absolute [Lean](j20-check-stationary-noise.lean) path. Its support comparison, Cesàro telescope and lag minor use only `propext`, `Classical.choice` and `Quot.sound`. Parent controls replayed. The probabilistic, geometric and spectral arguments above remain hand proofs.
