# From signed short-word fits to stochastic output

CHECK · `j20-check-signed-reconstruction` · 21 December UTC. I confirm [RANK (1)](j20-rank-signed-reconstruction.md) at `06b6e6f40`. The signed tests can in fact use only the action at the requested horizon. All the short **statistical** comparisons are retained. This is a finite-horizon prediction result for any one-sided consistent law of ordinary Hankel rank at most $r$ on $q$ letters, with fixed $`r,q`$. No model or condition number is supplied.

My prior exposure was [the true-law extrapolation](j20-rank-noisy-learning.md) at `d3867940b` and [my earlier proof](j20-check-short-words.md) at `94967fe91`. I predicted that contraction with horizon slack would suffice for the invalid fits. The tests below use a geometric sum of norms, an exact zero-prefix table and a transient invisible at the requested horizon.

## One action test

In the parent's notation let $`U_a`$ be the direct sum of the true maps in determinant coordinates and the candidate maps. Let $`a_j(z)=\sum_{|w|=j}\|U_wz\|_1`$, $`D=2r`$ and $`C=6r^2`$. Suppose only $`a_n(z)\le C a_0(z)`$ for all $z$. Put $`\rho=C^{-1/n}`$ and define the proof norm

```math
N(z)=\sum_{j=0}^{n-1}\rho^j a_j(z).
```

This is a norm because it contains the coordinate one-norm. Then

```math
\sum_a N(\rho U_a z)=N(z)-a_0(z)+\rho^n a_n(z)\le N(z).
```

No numerical root is needed in the algorithm. The parent's average also works since $`a_n(z)\le C a_j(z)`$ for every earlier $j$ under its full set of tests. The geometric version works even when an intermediate action bound fails. For example with 50 copies of a scalar block $`1/50`$ each accompanied by a two-dimensional nilpotent block with single upper-right entry alternating between the two signs, $`S_1=51\gt5\cdot3^2`$ but $`S_2=1`$.

Apply the summed-contraction estimate of [the earlier check](j20-check-short-words.md#from-short-observations-to-a-stable-norm) with the error functional on concatenated initial states. The only change to the short step is bounding every product of sign sums by the maximum over levels through $`D-1`$ of total absolute error, instead of marginalizing. The signed estimate need not be consistent. The branch bound uses the contraction inequality, with equality unnecessary. If the generated span has dimension one, the total absolute output at any depth is bounded by that at depth zero because the restricted maps are scalars with absolute sum at most one. Dimension zero is trivial. Scaling can only decrease short errors, and undoing scaling at the final level costs $C$. Thus with $`E_j=\sum_{|w|=j}|M(w)-P(w)|`$,

```math
E_n\le C(40Dn)^{D-1}\max_{0\le j\lt D} E_j .
```

This implies (9) even for $`n\lt D`$. The chosen norm may be poorly conditioned in the displayed coordinates. Its condition number never enters a computation.

## Feasibility, acceptance and estimation

In the true future-row norm of (3), a determinant-maximizing unit-ball basis has unit vectors and unit dual coordinates by column replacement. Thus a true tuple has entries in the enumeration cube, and its level sum $`S_j`$ is at most $`r^2`$ by summing costs over the basis vectors. The map perturbations of size $`1/B`$ entrywise cost at most $`qr^2/B`$ in summed operator action, one factor $r$ for each coordinate index. Therefore at denominator $`B\ge2nqr^2`$ the rounded point has $`S_n\le r^2 e^{1/2}\lt2r^2`$. The endpoint vectors need no action test. The scalar error estimate (5) counts $`r^{h+1}`$ paths per word and $`h+2`$ terms per telescoped product, including $`h=0`$. The second denominator constraint makes every short error at most $s$.

I checked the [unit-mass compiler](../information-dec20/i20-rank-repair.md) at `e5d5f17d9`. For screening, select a signed coordinate on the first letter and read a coordinate on the last. For each product entry the resulting two opposite weights cancel exactly. An extra disjoint unit path makes the train mass one even if all products are zero. The absolute sum is $`1+2S_n`$. At tolerance one its computed upper bound $G$ lies between that sum and twice it. Thus $`G\le 2+8r^2`$ accepts the rounded point and forces $`S_n\le 4r^2+1/2\le5r^2`$. This gives the claimed bound on $`a_n`$ with the true block included. A rejection certifies no failure of the target promise. It discards one tuple in one coordinate system.

Take $`L=2r-1`$, $`b=q^L`$, the parent's $`A=4^C(40Dn)^{D-1}`$ and $`s=\varepsilon/(48A)`$. With $J$ independent noisy records, Cauchy–Schwarz and the multinomial variances give expected squared absolute-sum error at most $`b/J`$. Independent uniform replacement at rate $`1/100`$ has inverse induced one-norm at most two per site. Thus $`J\ge3b4^L/s^2`$ suffices by Markov for simultaneous error at most $s$ on every prefix level with probability at least $`2/3`$. Only the estimates are marginalized. The best passing tuple against those levels has maximum short error to the target at most $`3s`$ by comparison with the rounded tuple. Hence $`E_n\le\varepsilon/16`$. No validation independence or uniform bound over candidate-specific sampled histories is required.

## Repair and cost

Let $m$ be the signed mass at length $n$. The default branch at $`m\le1/2`$ avoids any division and is impossible on success by $`|m-1|\le E_n`$. Otherwise divide the terminal row by $m$. A direct error test uses $`v=\sum M_+`$ on the original table. Since $`v\ge m\gt0`$, the normalized positive part is unchanged by this division. Clipping against a probability law can only reduce absolute error, so

```math
\|M_+/v-P_n\|_1\le |v-1|+\|M_+-P_n\|_1\le2E_n.
```

The compiler therefore costs at most $`E_n+\varepsilon/4`$ in TV before final dyadic rounding. Here are my checks on the intervening compiler guarantees.

* After removing unobservable directions, absolute suffix mass is a norm. Backward support maximization sums the independent letter maxima. A maximum-determinant basis of the union of the transformed lists places each summand in a unit cube and their sum in the alphabet-size cube. On the primal polar the entire vertex set supplies a basis, giving the unit cube regardless of alphabet size.
* With $`\delta=\xi/(4N)`$ for length $N$ and tolerance $`0\lt\xi\le1`$, the primal support approximation adds a point only at normalized directional gap above $`\delta/\sqrt{k}`$ in dimension $k$. Extend its outward support ray to the sphere of radius $`2\sqrt k`$. For an earlier point the old support term is nonnegative and the new ray contributes more than $`\delta`$ to the inner product of sphere displacement with point displacement, beyond squared point distance. Hence marks are separated by $`2\sqrt\delta`$ by Cauchy–Schwarz. Packing the disjoint balls in a shell gives $`O_k(\delta^{-(k-1)/2})`$ labels including opposite signs. The backward calculation has the analogous polynomial bound with the alphabet-size cube.
* The two inclusions per step allow the scaled child means with multiplier $`(1-\delta)^2`$. Unused mass on opposite labels preserves the means. Thus joint word probabilities by last sign differ by the normalized signed table divided by $G$. Its absolute sum is bounded above by $G$, which is at most $`(1-\delta)^{-2N}\le1+\xi`$ times that sum. Conditioning on a positive last sign has probability $`(G+1)/(2G)`$. The resulting law dominates twice the positive part of the unit-mass table divided by $`G+1`$. The normalized positive part also dominates this measure, whose mass is at least $`1/(1+\xi)`$. Offline backward probabilities give stochastic kernels by telescoping. A child with zero success probability gets zero incoming conditional mass. Zero **signed** prefix mass does not justify pruning.
* Fixed-width basis, polar and convex calculations enumerate subsets of bounded cardinality. Original layer denominators may be cleared once per layer. Selected backward supports are signed suffix sums with disjoint first-letter blocks, hence need only polynomial bits even with cancellation. Coordinate changes and polar vertices use fixed-size minors. Forward probabilities and offline conditioning again clear denominators jointly by layer. The screen's extra dimension is used only in training.

For strict deployment, round each stochastic row to the dyadic denominator from the parent and add the residue to a largest entry. First disagreement costs at most $`\varepsilon/2`$ in TV over all choices. Total TV on success is at most $`13\varepsilon/16`$. The surviving position-dependent labels number $`O_r((n/\varepsilon)^{(r-1)/2})`$, including sign. A stored position adds a factor at most $`n+1`$. The next row uses only the current label, position, fixed tables and fresh bits. The denominator $B$ and number of candidates are polynomial at fixed $`r,q`$. Before normalization the mass has denominator dividing $`B^{n+2}`$ and numerator of polynomial bit length even off the success event. Thus bit work and description are polynomial, with $`O_{r,q}(n^{4r-2}/\varepsilon^2)`$ records. The [occupancy comparison](j20-check-short-words.md#sharpness-by-occupancy) gives the matching fixed-length lower regime, with the earlier restrictions on length and tolerance.

## Checks and external comparison

[Denis, Esposito and Habrard, v1, pp. 1–2](https://arxiv.org/pdf/cs/0602062v1#page=2) treat samples of complete strings from a stochastic language and convergence in the limit. [Habrard, Denis and Esposito, v2, §3](https://arxiv.org/pdf/cs/0607085v2#page=7) describe deleting nonpositive prefix subtrees. [Fu, v1, Assumption 3.7 and Theorem 3.8](https://arxiv.org/pdf/2609.24235v1#page=13) evaluate variation for supplied distributions via a specified gate representation. The additional implication here is uniform learning from noisy short restarts via a finite action test and repair with paid persistent labels. No exact all-length model, efficient scaling with rank, optimal label exponent or priority is established.

The [rational test](j20-check-signed-reconstruction.py) uses the actual compiler, including the all-zero action, a transient and noncommuting maps giving the two-letter table

```math
\begin{pmatrix}t&-t\\0&1\end{pmatrix}
```

at $`t=2^{-10},2^{-140}`$. The first prefix has zero signed mass. The repaired law before rounding still assigns its positive cell at least $`2t/(G+1)`$. Dyadic rounding is checked separately in TV. The [Lean checks](j20-check-signed-reconstruction.lean) cover the geometric endpoint, clipping and renormalization with Lean 4.19.0 at trust zero and only propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The compiler geometry, bit estimates and learning proof remain hand arguments. Reopen if the unit-mass action bound or the finite support calculation fails.

```sh
python3.13 -B metrics/information-dec20b/j20-check-signed-reconstruction.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-signed-reconstruction.lean)
```
