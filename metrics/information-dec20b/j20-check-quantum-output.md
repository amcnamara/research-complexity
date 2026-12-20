# Independent check of signed tensor outputs in one classical RBM

CHECK · `j20-check-quantum-output` · 20 December 2026 · start `d1dac116e`. I checked [MIX](j20-mix-quantum-output.md) `d1dac116e`, [ordered products](j20-mix-quantum-output-products.md) `ff70349da` and the visible interval step of [SYNTH](j20-synth-quantum-loss.md) `8be758072`. Prior exposure includes the [classical conversion](j20-check-output-general.md) `f77145346`. Before reading I recorded the risks of a dimension-dependent contraction, singular gauge drift, signed cancellation and the passage from few positions per term to bounded RBM parameters.

**Confirmed.** Let a nonzero real array $f$ on $n$ binary letters have real rank at most fixed $D$ at every prefix cut in the supplied order. A single classical binary RBM on the same visible letters approximates $`|f|/\|f\|_1`$ to any fixed whole-word TV tolerance $`0\lt\epsilon\lt1`$, in particular $`1/32`$, with $`\log(m+1)=o(n)`$ for hidden width $m$, zero visible biases, interactions $`O(n)`$ and hidden biases $`O(n^2)`$. This is a uniform size bound with unrestricted design and known tables.

Separately, for fixed-dimensional memory and time-dependent binary instruments fixed before the draw, the prefix leaves a Hermitian matrix and the suffix is a real linear functional of it. The cut rank is at most $`d^2`$ at Hilbert dimension $d$. This includes sums over unobserved Kraus labels. Nonnegativity and normalization give the desired observed probability law directly. Refining outcomes to single Kraus maps would not suffice for a visible rank reduction. For example, forgetting the measurements after uniformly choosing a Pauli basis and dephasing leaves all three Bloch directions multiplied by one third and the scalar coordinate unchanged. The six refined operators have rank one. A product-basis measurement on a complex amplitude train of width $s$ also qualifies by multiplying a rank decomposition at each cut with its conjugate. The resulting real matrix has rank at most $`s^2`$ since its real and complex ranks agree.

## Why large tensor powers do not cost a linear fraction

Use arity for the largest scope in a finite sum of arbitrary real tables. It is subadditive under multiplication. For the independent-letter product problem write $a$ for the supremum over fixed positive tolerances of the limiting upper fraction of arity at the fixed triple $`(D,\alpha,C)`$ in `ff70349da`. Here every consecutive product has expected operator norm to power $`0\lt\alpha\le1`$ bounded by $`C\ge1`$. The supremum $A$ over all triples is at most one. A fixed monomial of degree $h$ in entries of a child product costs at most fraction $A$ by using one entry of the tensor power product, of dimension $`D^h`$ and exponent $`\alpha/h`$. Its moment bound is unchanged. This remains true for bounded lists and coefficients by simultaneous approximation. Affine terms cost fraction $a$.

Divide into $b$ nearly equal children. For each draw a default with entries independent uniform on $`[-H,H]`$, where the probability of any specified child norm exceeding $`H/2`$ is at most $`1/16`$ by Markov. Take $`H\ge2`$. Mark if each entry differs by at most $`\rho\lt1`$. With $`\lambda=(\rho/H)^{D^2}`$ the independent indicators have means in $`[15\lambda/16,\lambda]`$. By the variance bound their sum lies in $`[3\lambda b/4,2\lambda b]`$ except with probability $`O(1/(\lambda b))`$.

I used an exponential weight for the discarded terms in the marked expansion. Keep at most $`r=\lfloor\lambda b/4\rfloor`$ marked differences. A term with $j$ such differences in the tail can be multiplied in the norm estimate by $`\exp(t(j-\lambda b/4))\ge1`$. For an exact mark set of size $l$ the conditional probability given the input is at most $`\lambda^l`$. After dropping this event at that price, each unmarked run costs at most $C$ in fractional moment, independently across runs, since their original input intervals are disjoint. Thus the discarded matrix $E$ satisfies

```math
 \mathbb E\|E\|^\alpha
 \le C e^{-t\lambda b/4}
 \left(1+\lambda C((DH)^\alpha+e^t(D\rho)^\alpha)\right)^b .
```

Here subadditivity precedes summation and the order of products never changes. Take $`t=8C((DH)^\alpha+1)`$ and then $`\rho`$ small enough for $`e^t(D\rho)^\alpha\le1`$ and $`\lambda\le1/8`$. This makes the moment exponentially small in $`\lambda b`$. All these choices precede the tolerance.

Expand the product also on unmarked children. Each summand on difference set $S$ has multiplier $`f_0(\sum_{i\in S}I_i)`$, where $I$ denotes the marks and $`f_0(j)=\mathbf1_{j\le r}`$. On the good count event drop $`|S|\gt b-\lambda b/2`$ and use the exact formula

```math
 \sum_{l=0}^{\lfloor2\lambda b\rfloor}(\Delta^l f_0)(0)
 \sum_{T\subseteq S,\ |T|=l}\prod_{i\in T}I_i .
```

Indeed the inner count is the binomial coefficient in the number marked in $S$, giving the finite difference expansion. No information outside $S$ enters. A term pays the higher price on at most $`2\lambda b`$ children.

Fix tolerance, then sufficiently large $b$. Exclude a fixed large box's exterior by the moment bound, and strips of width $u$ on each side of the mark comparisons by a joint bound $`2bD^2u/H`$. Freeze defaults with small total failure over inputs by averaging. Outside the strips each indicator equals a product of continuous ramps on the box. Polynomial approximation is uniform over shifts by a common Lipschitz bound, for instance by the binomial variance estimate in Bernstein approximation. Degrees and coefficient bounds are fixed. Choose this error and then the child tolerances small enough for the finite sum of products on the box. With $b$ fixed only a bounded list of lifted triples is needed. Sending $n$ to infinity first, and then taking the supremum over tolerances, gives

```math
 a\le(1-\lambda/2)a+2\lambda(A-a).
```

Hence $`5a\le4A`$ **uniformly** even though $`\lambda`$ can be arbitrarily small across triples. Taking the supremum gives $`A=0`$. This proves the approximation in probability. There is no assertion on the magnitude of the approximate product on the bad inputs.

## A second reference choice for changing norms

Normalize $`\|f\|_1=1`$. Use spans of actual remaining suffix tables with their sum norms. The sums of restriction norms equal the entering norm by partition of coordinates. Add inactive dimensions killed by restriction up to $D$. Thus the maps satisfy $`\sum_y q(T_yv)\le p(v)`$ for adjacent norms $p,q$. These are true norms even if many original representations have null directions. In coordinates from a maximal determinant basis of each ball, the cross-polytope and cube sandwich it by column replacement. Rescale to unit volume, preserving dimension-only comparison constants. Applying the summed inequality on a basis through any interval gives $`\sum_x\|M_x\|\le C_D`$ for its products. This compares Euclidean norms only at the two endpoints.

Let $v$ have the input cone law, obtained from uniform volume by radial projection. Its covariance $C_p$ and that of the output $C_q$ have eigenvalues bounded above and away from zero by the ball inclusions and radial integration. Set $`a_y=\mathbb E q(T_yv)`$, $`b_y=|\det T_y|^{1/D}`$. Zero $a_y$ implies a zero map. Otherwise write

```math
 U=T_y/a_y,\quad X=q(Uv),\quad \beta=b_y/a_y,\quad
 w=C_p^{-1/2}v,\quad L=C_q^{-1/2}U C_p^{1/2}.
```

The quantities $`\|U\|,X,\|w\|,\|L\|`$ are uniformly bounded at fixed $D$ because $`\mathbb E X=1`$ and the bounded cone has a uniform lower absolute moment in any unit direction by its covariance. When invertible, the inverse image of the output ball has radial multiplier $`1/X`$. Integrating volume and the outer product along these rays gives

```math
 \mathbb E X^{-D}=\beta^{-D},\qquad  \beta^D\mathbb E[Lww^\top L^\top X^{-D-2}]=I.
```

The second identity uses the same radial second moment $`D/(D+2)`$ for both balls before whitening. Jensen gives $`\beta\le1`$, also true at singular maps. Thus $`h=1-\sum_y b_y\ge0`$. Dropping the least singular direction of each interval product costs in summed operator norm at most the product of the step sums of determinant roots, hence at most $`e^{-\sum h}`$.

For a vector $z$ take scalar random variables

```math
 A=\beta^{D/2}\langle Lz,Lw\rangle X^{-(D+2)/2},\qquad
 B=\beta^{-D/2}\langle z,w\rangle X^{(D+2)/2}.
```

Then $`\mathbb E A^2=\mathbb E AB=\|Lz\|^2`$, so $`\|Lz\|^2\le\mathbb E B^2`$ by completing the square. On the bounded positive range of $X$ one has

```math
 X^{D+2}\le1+(D+2)(X-1)+C_D(X^{-D}-1+D(X-1)).
```

Indeed the positive power has bounded second derivative and the reciprocal power has second derivative bounded below by a positive number there. For $`\beta\ge1/2`$ the expected last bracket is $`\beta^{-D}-1=O_D(1-\beta)`$.

Take weights $`r'_y=a_y c_y`$ where $`c_y=\beta^{-D}`$ for $`\beta\ge1/2`$, and one otherwise. Their total $Z$ is positive and at most $`1+C_Dh`$ since $`\sum a_y(1-\beta)\le h`$. For every positive-weight letter,

```math
 \frac{\|Lz\|^2}{c_y}\le\|z\|^2+(D+2)\mathbb E[\langle z,w\rangle^2(X-1)]+C_D(1-\beta)\|z\|^2 .
```

When $`\beta\lt1/2`$ boundedness proves it directly, including the singular case. Summing with weights $a_y$ costs $`1+O_D(h)`$ because pointwise $`\sum a_y(X_y-1)\le1-\sum a_y\le h`$. Under normalized weights $`r_y=r'_y/Z`$ the expected squared action of the whitened matrix divided by its reference mass is exactly $`Z\sum a_y\|L_yz\|^2/c_y`$. This gives a factor $`1+O_D(h)`$. The parent's unmodified choice works as well since $`1-1/c_y=O_D(1-\beta)`$ and $L$ is bounded.

On consecutive independent letters the adjacent covariance changes cancel. Summing the iterated vector bound on a basis gives a second moment at most $`C_D\exp(C_D\sum h)`$ on every subinterval. Rank-deficient maps never need an inverse. This also supplies the two visible estimates from `8be758072` used here without assuming physical positivity of any truncated factors.

## Arity induction and normalization

Let $`a_D(n,\eta)`$ be the worst least arity for a normalized exponential fit to absolute arrays of bounded signed prefix rank, with sum error $`\eta`$ and arbitrary finite alphabets. Rank one is product after absolute values, with smoothing for zeros. At higher rank put $`\tau=\eta/100`$ for $`0\lt\eta\lt1`$ and fix $`K\ge2`$.

* Partition into $K$ equal-length cells up to rounding. If a cell has loss sum at least $`KB`$, take a subcell among $K$ subdivisions with loss at least $B$. All selected separators together cost $`n/K+2K`$ positions at most. Each gap consists of a core of aggregate loss at most $`K^2B`$ and at most two short ends of length at most $`\lceil n/K\rceil`$ each.
* On the cores use the independent reference above. For each end or separator use its whole-word norm divided by the sum of norms. Pieces are independent. Zero reference mass implies a zero product or zero letter map. Divide the matrices by their reference probabilities on support. The mean norm remains bounded by $`C_D`$ per piece. On separators drop one direction and split the truncated matrix through dimension $`D-1`$. The factors are bounded by splitting the singular values evenly. Clip core entries by the second moment bound. Quantize the short ends and separator factors on a fixed mesh.
* With $`N\le4K+3`$ pieces and mean norm error $`2\zeta`$ per piece the integrated error in the scalar is at most $`2\zeta N C_D^2(C_D+2\zeta)^{N-1}`$ by independence and telescoping. Choose $`\zeta`$ first for error at most $`\tau`$, then $B$ for $`e^{-B}\lt\zeta`$, then clipping and mesh. Taking absolute values preserves the error even at exact cancellation. Call the resulting bounded table $F$, with bound $`B_0`$ and mean at most $`1+\tau`$.

Fix the separator record and all unclipped core values. The pairs of short ends have independent type letters with product law $`\mu`$. On these letters $F$ is the magnitude of a signed array of prefix rank at most $`D-1`$ by cutting each factored separator. Pad to $`K+1`$ letters with fixed finite alphabets. The fitted score costs arity at most $`a=\max(1,a_{D-1}(K+1,\tau))`$. Indeed if $`u=\mathbb E_\mu F\gt0`$, fit the probability $`\mu F/u`$, then subtract the unary reference logs on support and add $`\log u`$. This costs at most $`\tau u`$ in integrated error. For zero mass use exponential $`\tau`$. Allowing $`2\tau(u+1)`$ gives strict slack. Each finite score still works on a neighborhood of the array and product law. Compactness follows from bounded signed arrays with closed minor constraints and compact simplices. A finite subcover gives a common score bound $`L_0`$. The additive allowance integrates once over conditioning records, including null records.

Take a box containing the unclipped features except for probability $`\gamma`$, enlarge by one and use a fixed fine grid. Shift the grid by a uniform period and freeze a shift placing at most $`\gamma`$ reference probability inside narrow boundary strips by averaging. For each separator record choose one fit per shifted grid cell. Uniform continuity of the clipped table gives integrated error at most $`3\tau(u+1)`$ throughout that cell. Use inward ramps with disjoint supports and polynomial approximations $`P_j`$ of the ramps. Off these strips and the box exception they approximate a one-hot vector. Substitute the product approximations $`\widehat z`$ of the unclipped core features, costing $`o(n)`$ arity with failure at most $`\gamma`$ at any fixed tolerance. For each separator record use

```math
 G=L_0+\sum_j (g_j-L_0)P_j(\widehat z)^2\le L_0.
```

Dependence on the entire separator record is allowed. All counts and degrees are fixed before taking $n$ large. Choose polynomial and product tolerances so the good-set score error to the selected fit is at most $`\tau`$. On the three exceptional sets the integrated error is at most $`3\gamma(B_0+e^{L_0})\le\tau`$ for small enough $`\gamma`$. Off those sets the integral is bounded by $`3e^\tau\tau(2+\tau)+(e^\tau-1)(1+\tau)`$. Together with telescoping the unnormalized sum error is below $`12\tau`$. Normalizing at most doubles it. Add the reference logs on their original scopes and suppress excluded pieces by finite penalties within the slack.

Only the separator positions and at most $a$ pairs of ends have linear cost. The remaining fixed-degree products have sublinear arity, since the maximum over all core lengths at most $n$ is sublinear by splitting off bounded lengths. Thus

```math
 \limsup_n a_D(n,\eta)/n\le (1+2a)/K.
```

Taking $K$ to infinity at unchanged $`\tau`$ closes the induction. No rank bound is used on the absolute table itself.

## Independent finite RBM implementation

Reblock into a new fixed number $K$ of binary blocks. Give each the whole-word norm reference, quantize the bounded normalized matrices, and telescope at error $`\epsilon/10`$. The bounded table on block types still has signed rank at most $D$ before magnitudes. Use compact fitting with $`\tau=\epsilon/50`$ and $`a=\max(1,a_D(K,\tau))`$. Smooth each block reference with uniform weight $`\lambda`$ so $`2K\lambda e^{L_0}\le\epsilon/10`$. The sum error before normalization is at most

```math
 \epsilon/10+2\tau(2+\epsilon/10)+2K\lambda e^{L_0}\le0.284\epsilon .
```

It bounds the normalized TV. The smoothed block log costs at most $`\lceil n/K\rceil\log 2+\log(1/\lambda)`$ in magnitude. Anchor every type at a fixed symbol and expand in differences from the anchor. More than $a$ differences kill every summand, and the remaining $`2^K`$ or fewer tables have magnitude at most $`2^K L_0`$. Split them and the block logs into $`O_{D,K,\epsilon}(n+1)`$ tables bounded by one on at most $`a\lceil n/K\rceil`$ bits each.

An approximate implementation suffices independently of the exact table result. For table $g$ on $h$ bits add one hidden unit per assignment $v$ with argument

```math
 \log(\exp(2+g(v))-1)-3n\,d_{\rm Ham}(x,v).
```

This is affine in the visible bits. At a word the matching unit gives $`2+g(x)`$ after softplus. All others together contribute at most $`2^h e^{3-3n}`$. Even summing every table this vanishes uniformly for fixed $K$. The interactions are bounded by $`3n`$ and the biases by $`3n^2+3`$, independent of $K$. Thus under common caps the limiting upper log width per bit is at most $`(\log2)a/K`$. Send $K$ to infinity last. Rounding at absolute mesh $`\epsilon/(16(n+1)(m+1))`$ costs at most $`\epsilon/16`$ in log score and hence a ratio within $`e^{\pm\epsilon/8}`$ after normalization. This fits the TV slack and has subexponential total description length.

## Comparison and checks

[Chen et al., Section III, equations (13)–(14)](https://arxiv.org/pdf/1701.04831#page=7) test exact factorization on a specified architecture. [Glasser et al., Section 4, Propositions 4 and 6](https://arxiv.org/pdf/1907.03741#page=7) compare exact tensor ranks. Here the target is a classical observed distribution at fixed TV with unrestricted RBM connectivity. The conclusion rules out an exponential width requirement under those assumptions. It does not settle polynomial width, efficient sampling or learning, wavefunction error, growing rank or vanishing tolerances. The archive and primary comparisons gave no direct resolution under these same guarantees. No priority assessment.

[Python](j20-check-quantum-output.py) tests 1,004 interval words including 654 singular cases with alternating shear gauges up to $`10^{40}`$, exact endpoint cancellation and rational reference masses. The four dense finite RBM controls on absolute signed differences have TV below 0.003, with genuine zero cells in the targets. They exercise only the final gates. [Lean](j20-check-quantum-output.lean) checks finite radial square completion and normalization arithmetic using only standard axioms. Run `python3.13 -B metrics/information-dec20b/j20-check-quantum-output.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean path. All three parent Python and Lean checks replayed. Product contraction, radial integration, compactness, arity induction and asymptotics remain hand proofs.
