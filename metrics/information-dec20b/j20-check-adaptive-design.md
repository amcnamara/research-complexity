# Independent path-rank test for private uniformity

CHECK · `j20-check-adaptive-design` · 20 December 2026 · start `0d1e6c4d2`. **Confirmed** [COINS](j20-coins-adaptive-design.md) `247fe24f4` (1)–(9). I previously checked [fixed menus](j20-check-private-design.md) `634725cef` and [raw perturbations](j20-check-private-hull.md) `3856efce9`. Before opening the new proof I identified risks from conditioning on the new reply, a change in first-exit mass under translation, and using a projection of all possible replies.

With one fresh iid observation per user, each channel is binary and locally private at parameter one given the public tape and history. The referee chooses the channel before that observation. A public tape independent of the data and computation are free. For at most $m$ distinct channels **on each realized path**, TV from uniform on $k$ cells at most $`0.01`$ versus at least $`0.10`$ with success at least $`2/3`$ costs

```math
 \Theta\left(k^2/\log^3(1+\min(k,m))\right)
```

users uniformly over $`m\ge1`$. The lower bound uses only a path span cap $`r=\min(k,m+1)`$ including the constant vector. The upper at `634725cef` uses preselected kernels, so remains available under this cap on distinct kernels.

## One reference at each interpolation time

Fix the tape and omit zero branches. Privacy ensures every remaining reply at a reachable node is possible on every input. Use the matching raw priors of `634725cef` through degree $`L=O(\log k)`$, $`L\ge2`$, on $`\{0\}\cup[1,B]`$, $`B=A L^2`$. Both have mean one and the near and far positive masses are respectively at least $`1-\eta`$ and at most $`\eta`$, with $`\eta=10^{-3}`$. Independently add noise $H$ of product density $f$ with one-site density proportional to $`[(h-\eta)(2\eta-h)]^M`$ on the interior interval, $`M=100r`$. Normalize the entire raw vector after adding noise. Bounded noise alone suffices for the previous concentration argument, giving the two promises with probability tending to one uniformly. If successful the joint transcript laws including the tape have TV at least $`1/3-o(1)`$.

Draw the common raw vector $U$ with independent entries from the linear interpolation of the two priors at time $t$. The law of a leaf is a polynomial in $t$ of degree at most $k$. Differentiating its expectation replaces one marginal by the signed difference of the priors and leaves the others at time $t$. Keep the removed entry $`U_i`$ as a dummy reference. Thus it suffices to bound the sum over leaves and indices of the absolute differences after integrating the replacement variable and noise, **for the same fixed** $`U\in[0,B]^k`$. Integrating the bound in the common raw law, time and tape bounds twice endpoint TV. Separate coordinate hybrids with unrelated exteriors would lose this advantage.

## A conditional norm proof of (3)

Let $`s=\nabla\log f`$, $`D=-\nabla^2\log f`$ on the noise cube. Record innovations in order, starting with the constant unit vector. Each new direction is the normalized residual of the next bit-one row outside the current span. Condition on the prefix just before adding it. The old projection $P$ and the direction $v$ are fixed there. The prefix likelihood has zero derivative along every direction orthogonal to the old span, because both the preceding numerators and the common denominator use that span. At the initial empty prefix this holds also with $`P=0`$.

Let conditional norms in this paragraph be over the noise given the prefix. For any fixed unit vector $w$ orthogonal to the old span, integrating the directional derivative of the conditional density times $`(w^\top s)^3`$ gives

```math
 \mathbb E(w^\top s)^4=3\mathbb E[(w^\top s)^2 w^\top Dw],\qquad  \|(w^\top s)^2\|_2\le3\|w^\top Dw\|_2 .
```

The derivative is of the whole product. Face terms vanish by the exponent $M$, since the prefix likelihood and its derivatives are bounded at fixed tree and $k$. Applying this after the new reply could differentiate the new likelihood.

Put $`K=\max_j\|s_j^2\|_2`$, $`F=\|\|Ps\|^2\|_2`$, $`W=16M/\eta^2`$. The diagonal curvature satisfies $`D_{jj}\le W+2s_j^2/M`$ by separating the two reciprocal boundary distances, one of which is at most $`2/\eta`$ in reciprocal units. Hence for **any** fixed unit vector $z$ the norm $`\|z^\top Dz\|_2`$ is at most $`W+2K/M`$. Splitting each coordinate into old span and residual, the squared sum inequality and the tangent estimate give

```math
 K\le 2F+6W+12K/M,\qquad K\le 3F+7W .
```

The second inequality uses $`M\ge100`$. Thus the conditional quadratic mean of the increment $`(v^\top s)^2+v^\top Dv`$ is at most $`8W+24F/M`$.

Pad to $r$ innovation slots by zero increments. For a fixed slot the triggering prefixes are disjoint as events in the tree. Define $`R(P,h)^2=\|Ps\|^2+\mathrm{tr}(PD)`$ and $`F_*=\|R(P_*,H)^2\|_2`$ in the full reference experiment, where $`P_*`$ is the terminal projection. The norm across triggering prefixes of their conditional $F$ is at most $`F_*`$ by nested projections. Minkowski over slots gives

```math
 F_*\le8rW+24rF_*/M,\qquad F_*\le11rW.
```

All norms are finite before absorption by the noise exponent. This proves the required fourth moment $`O(r^4)`$ without a union bound on branches.

## Accounting at the first exceptional direction

Fix replacements $`u_i\in[-2B,2B]`$. At each node a possible answer has probability $`(a+u_iq)/(S+u_i)`$, where $`q\gt0`$ is its channel probability at input $i$, $`S\ge k\eta`$ includes all noise but omits $`U_i`$, and $`a\ge Sq/e`$. Thus even negative real replacements give legitimate tree probabilities for large $k$. These are auxiliary experiments.

Write $`t_i(P)=\|Pe_i\|`$, $`\theta=10^{-3}`$, $`\alpha=\theta/4`$. If $`Bt_i(P)R(P,h)\le\theta`$ then for $`\Delta=(u_i-U_i)Pe_i`$ the absolute score pairing and curvature norm of the displacement are each at most $`3\theta`$. The latter puts every coordinate strictly within half its boundary distance along the segment. Consequently the Hessian magnitude as a quadratic form changes by at most factor four in either direction. The log density changes by at most $`3\theta+18\theta^2`$. For any projection $Q$ the projected score changes in norm by at most $`12\theta\sqrt{\mathrm{tr}(QD(h))}`$, by integrating the Hessian on the segment and testing each unit direction in $Q$. The trace square root changes by at most factor two. Hence the density ratio stays between one half and two, and $`R(Q,h+\Delta)`$ lies between one quarter and four times $`R(Q,h)`$. This applies to the newly proposed projection even when the shift uses the old one.

At the first innovation with new projection $Q$ satisfying $`t_i(Q)\ge\lambda`$ or $`Bt_i(Q)R(Q,h)\gt\alpha`$, charge type I if the leverage test holds and type II otherwise. The previous projection $P$ passes both tests. Integrate the stopped prefix probability under replacement at $h$ by translating to $`h'=h+\Delta`$ using **this old projection**. The shifted reference likelihood equals the original perturbed likelihood on that prefix, by equality of all earlier linear forms. For the initial empty prefix both are one. Translation is constant for this node and index and stays within the cube. Dropping all old nonexit constraints in the image costs no probability factor, while replacing its density by the reference costs at most two.

Count type I indices at a reference innovation using $`\sum_i t_i(Q)^2\le r`$. For type II use the retained conditions $`t_i(Q)\lt\lambda`$ and $`Bt_i(Q)R(Q,h')\gt\alpha/4`$. The respective counts are at most

```math
 r/\lambda^2,\qquad (4B/\alpha)^4 R(Q,h')^4\lambda^2 r .
```

Sum over at most $r$ innovation slots per path. Monotonicity and (3) bound the aggregate replacement probabilities by $`2r^2/\lambda^2`$ and $`O(B^4\lambda^2r^6)`$. This allows overlapping translated histories. These bounds apply at any common real argument on the complex circle below.

## Two circle estimates

**Low terminal leverage.** For each leaf and index with $`t_i(P_*)\lt\lambda`$ use $`v=P_*e_i`$. Integrate over the common image $`Bt_i(P_*)R(P_*,h')\le\theta`$ inside the cube. Its inverse $`h'-(u-U_i)v`$ is valid for all $`0\le u\le B`$. Conversely any original point with the product at most $`\alpha`$ maps inside. All discarded points must have triggered type II since terminal leverage is low. Summing the two priors costs $`O(B^4\lambda^2r^6)`$ by the preceding bound. On the common image the likelihood is fixed at the reference point.

I checked the density remainder by a polynomial extension. Write $`T=t_i(P_*)R(P_*,h')`$. If zero the displacement is zero. Otherwise extend $`f(h'-zv)`$ by its interior polynomial on the complex circle of radius $`1/(4T)`$. For each linear factor use $`|1+w|\le\exp(\Re w+|w|^2/2)`$. Thus the ratio of the modulus to $`f(h')`$ is at most

```math
 \exp\left(|z||v^\top s|+\tfrac12|z|^2 v^\top Dv\right)
 \le \exp(1/4+1/32)\lt2.
```

The real translations agree with this polynomial. Since $`4BT\le4\theta`$, Cauchy estimates and a geometric sum bound the remainder after degree two by $`C f(h')(BT)^3`$. Those first three terms cancel by moment matching in $`u-U_i`$. Summing under the common reference law uses $`\sum_{t_i\lt\lambda}t_i^3\le\lambda r`$ and $`\mathbb E R^3=O(r^3)`$, giving $`O(B^3\lambda r^4)`$ as in (8).

**High terminal leverage.** Use the entire leaf on $`|z|=2B`$. This event depends on its rows and the tape alone. There is no pole. For $`u=\Re z`$ the ratio of the modulus of a child probability to its real value at $u$ is bounded by

```math
 \sqrt{1+(\Im z)^2 q^2/(a+uq)^2}\le\exp(C B^2/k^2).
```

Multiply down the path. Apply Cauchy's formula with an angular **average** of the modulus and cancel through $L$. The raw moment differences are bounded by $`B^j`$, so the surviving geometric sum costs $`2^{-L}`$. Sum over high leaves at each angle before integrating angles. Every high leaf has some exit, possibly an earlier type II. Thus (9) is bounded by

```math
 2^{-L}\exp(CNB^2/k^2)
 \left(2r^2/\lambda^2+C B^4\lambda^2r^6\right).
```

Taking separate maxima over angles for each leaf could lose the common tree needed in this summation.

Take $`\lambda=\varepsilon/(B^3r^4)`$ for small fixed $`\varepsilon`$. The two low costs are $`O(\varepsilon+\varepsilon^2)`$. For $`N\le c k^2/L^3`$ with sufficiently small $c$ the high cost is at most $`C_\varepsilon L^{12} r^{10} e^{-c'L}`$. Setting $`L=\lceil D_0\log(1+r)\rceil`$ with fixed large $`D_0`$ makes both contributions together below $`1/4`$ uniformly, including bounded $r$. This contradicts separation after averaging the tape. The constants in the noise concentration used only the fixed support interval, so growing $M$ causes no change there.

## Scope and checks

[Acharya et al., Theorem III.10 and Algorithm 3](https://arxiv.org/pdf/2101.07981v1#page=18) give a one-bit private linear sample bound for exact identity at fixed gap. Their random subset separation does not give the corresponding positive near radius. This review establishes that a path limit on the number of kernels suffices for the tolerant lower bound even where all potential channels together span the whole alphabet. It makes no claim about repeated access to one user or novelty.

[Python](j20-check-adaptive-design.py) uses a tree of dyadic contrasts. Its union has dimension 16 including constants, each path dimension five. On rescaled local controls there are 832 cases without an exit, 64 leverage and 640 score exits, and 6,656 complex density probes. The controls check translations and moduli at finite points. [Lean](j20-check-adaptive-design.lean) checks the conditional and slot absorptions, scalar modulus identity and cubic cost inequality. Run `python3.13 -B metrics/information-dec20b/j20-check-adaptive-design.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Only standard axioms occur. Parent controls replayed. Integration by parts, conditioning, circle comparisons and the general result are hand proofs.
