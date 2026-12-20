# Two fixed rational instruments, three products at each cut

MIX · `j20-mix-rotation` · start `d8c2c2df8` · 20 December 2026. Hand proof with partial formal and exact finite checks. Independent review and priority open.

## One terminal sign

For each $n$ emit $n$ signs $`X_1,\ldots,X_n`$ followed by a final sign $Y$. Write

```math
 u=(3+4i)/5,\qquad z=u^2=(-7+24i)/25,\qquad Z(x)=z^{\sum_j x_j}.
```

The law $`P_n`$ has fair independent $X$ and

```math
 P_n(Y=y\mid X=x)=\tfrac12(1+y\,\mathrm{Re}\, Z(x)/2). \qquad (1)
```

It has full support. The following three statements hold on **this one law**, with exactly the same output alphabet, chronology and whole-word TV.

* There is an exact real quantum generator with dimension two and two fixed rational instruments, one repeated on the first $n$ steps and one used at the last step.
* The matrix of joint probabilities at **every bipartition** of the $`n+1`$ signs has nonnegative rank at most three. At a split with at least two input signs on the side opposite $Y$ and at least one input sign beside $Y$, its ordinary and nonnegative ranks both equal three. Here “input signs” just denotes the first $n$ generated signs.
* For any positive integer width budget $`W=W(n)`$ satisfying $`W^2=o(\log n)`$,

```math
 \lim_{n\to\infty}\inf_Q\mathrm{TV}(P_n,Q)=\frac1{2\pi}. \qquad (2)
```

The infimum is over classical generators of at most $W$ states. At each step the current state and fresh private randomness jointly determine the emitted sign and the next state. Initialization can be mixed. Transitions can vary arbitrarily with time and horizon and have arbitrary precision. There is no constraint on the prefix distribution under $Q$. Both models have a free external schedule. All persistent control otherwise counts, with no rereading, side data or persistent external seed. In particular any fixed accuracy strictly better than $`1/(2\pi)`$ eventually defeats every fixed classical width. We do not claim a sharp growth rate for the width needed below that error.

### Prior exposure and scope

The supervisor proposed opposite rational rotations and a noisy terminal measurement. I knew [the growing-precision construction](j20-mix-phase.md) at `32fcf4094` and the [endpoint method](j20-check-stream.md) at `e457f65db`. The first checkpoint predicted a constant TV obstruction from more distinct phases per segment than endpoint pairs. The adverse cases were approximate tracking by time-dependent transitions and exact tracking at a finite period.

The earlier [rotation experiment](../information-dec20/i20-rank-classical.md) at `ba5551d68` obtains a large classical bit lower bound by fine midpoint angles and repeated terminal tests. Here two fixed matrices suffice for the rotations. We get the limiting TV already for one final measurement and a single block of binary signs. The direct argument compares the observable counts of the competitor with its endpoint-conditioned laws. It uses no promise about how the observed sign frequencies are generated.

[Monràs and Winter, v1, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) relates exact positive realization to the existence of a pointed polyhedral cone invariant under the defining dynamics, with boundary conditions. That test for a single time-invariant realization does not compare horizon-dependent approximants at fixed TV.

## Exact quantum law and classical cuts

Start with $`e_1`$ in a real plane. For each sign $a$ use two identical Kraus operators $`R_a/2`$ for that outcome, with

```math
 R_a=\frac15\begin{pmatrix}3&-4a\\4a&3\end{pmatrix}.
```

These four operators together have Gram sum $I$. Each sign has probability $`1/2`$ at every state, and the normalized update is the rotation $`R_a`$. The final vector corresponds to $`u^{\sum_j x_j}`$ in complex notation. For $`Y=+1`$ use three copies of $`e_1e_1^\top/2`$ and one of $`e_1e_2^\top/2`$. For $`Y=-1`$ interchange the multiplicities. This is complete and resets to $`e_1`$. The plus probability is three quarters of the squared first component plus one quarter of the squared second component, yielding (1). No outcome multiplicity is kept. All nonzero entries have denominator dividing ten. The schedule changes the instrument at the terminal step without requiring a stored counter.

For any bipartition put $Y$ on the right. Write $`L,R`$ for the sums of signs on the two sides excluding $Y$. Associate the unit vectors $`a,b`$ with $`z^L`$ and $`y z^{-R}`$ respectively. Then $`a\cdot b=y\,\mathrm{Re}\,Z(x)`$. With $`v_1,v_2,v_3`$ equally spaced unit vectors around the circle,

```math
 1+\tfrac12 a\cdot b =\tfrac13\sum_{i=1}^3(1+a\cdot v_i)(1+b\cdot v_i) . \qquad (3)
```

Their mean is zero and their mean outer product is $`I/2`$. Each factor is nonnegative. Multiply by $`2^{-(n+1)}`$ to get the probability matrix. This permits exact real factors, without requiring rational entries in the split decomposition.

No positive power of $z$ is one. If $`z^k=1`$ then $`t=z+z^{-1}=-14/25`$ would solve a monic integer polynomial $`C_k(t)-2=0`$, since $`C_0=2`$, $`C_1=t`$ and $`C_{j+1}=tC_j-C_{j-1}`$ give $`C_j=z^j+z^{-j}`$. A rational root would be integral. In the claimed lower-rank cases there are therefore at least three distinct points on the left circle, and on the right two distinct nonantipodal points with their negatives. Three different points on a circle are affinely independent. The two feature matrices with a constant and two coordinates have full column rank. Their product with the invertible diagonal coupling in (3) has rank three.

## Contraction with unknown, possibly biased emissions

Fix $Q$. Divide the first $n$ positions into $`B=\lfloor n/b\rfloor`$ successive segments of length $`b=W^2`$ and a remainder. In segment $j$ record the starting and ending states. For each positive endpoint pair let $`p_{j,e}`$ be the conditional distribution of the number $`k\in\{0,\ldots,b\}`$ of plus signs there. Let $`k_{j,e}`$ be a most probable count with ties broken deterministically. Set

```math
 d_{j,e}=1-p_{j,e}(k_{j,e}),\qquad \mathcal L_j=\{k_{j,e}:e\text{ is a possible endpoint pair}\}.
```

There are at most $`W^2=b`$ entries in each list. The lists are fixed from $Q$ before the word is tested. Let $H$ be the observable event that at least $`B\delta/2`$ segments have counts **outside** their list, where $`\delta=2^{-b}`$. Under $`P_n`$ the segments are independent and each count list misses at least one possible count, hence at least one word of probability $`\delta`$. By Chebyshev,

```math
 P_n(H^c)\le 4/(B\delta^2)=o(1). \qquad (4)
```

Now condition under $Q$ on all boundary states, the remainder signs and $Y$. Given these data the interior segments are independent with count laws $`p_{j,e_j}`$. This follows by multiplying the transition probabilities and summing out the interior states separately in each segment. Conditioning on shared endpoints and the final sign introduces no additional dependence inside these segments. There is no independence assumption about the endpoint pairs.

Write $G$ for the event $`\sum_j d_{j,e_j}\ge B\delta/4`$ on these data. On $`G^c`$ the conditional expected number of misses is at most $`B\delta/4`$ since a modal count is on the list. Independence and Chebyshev imply

```math
 Q(H\cap G^c)\le 16/(B\delta^2)=o(1). \qquad (5)
```

Thus paths that could fake the final correlation by making the intervening counts almost deterministic lose the observable test $H$. It is important to keep (5) as an intersection. No small unconditional bound on $`Q(G^c)`$ is needed.

### Many uncertain counts enforce angular uniformity

For any fixed positive harmonic $`\ell`$ and distinct counts $`k,k'`$,

```math
 1-\mathrm{Re}\, z^{2\ell(k-k')}\ \ge\ 25^{-2\ell b}=:\rho_\ell .
```

Indeed the difference is positive by the nonperiodicity just proved, and its denominator divides $`25^{2\ell b}`$. For the count law $p$ in one conditioned segment let $`d=1-\max p`$. A two-copy expansion gives

```math
 \left|\sum_k p(k) z^{\ell(2k-b)}\right|^2 \le 1-\rho_\ell\left(1-\sum_k p(k)^2\right) \le 1-\rho_\ell d.
```

The remainder contributes a fixed unit factor. Conditional independence gives on $G$

```math
 \left|\mathbb E_Q[Z(X)^\ell\mid\text{boundary states, remainder and }Y]\right| \le \exp(-\rho_\ell B\delta/8)=o(1). \qquad (6)
```

For fixed $`\ell`$, $`\log(B\delta\rho_\ell)=\log n-O(\log(2b)+b(1+\ell))\to\infty`$ since $`b=o(\log n)`$. Bounds (4) and (5) use the same growth premise. All estimates are uniform in $Q$ and in the conditioning data indicated in (6).

## The observable TV test is sharp

Under fair signs $`\mathbb E Z^\ell=(\mathrm{Re}\,z^\ell)^n\to0`$ for each positive $`\ell`$, since no power is $1$ or $`-1`$. In both this limit and (6), negative harmonics follow by conjugation. Thus the phase converges to uniform circular measure, uniformly in the parameters of (6). For clarity, a continuous circle function can be uniformly approximated by a finite trigonometric polynomial by convolving with the Fejér kernel. Its unit integral and tail bound outside a fixed arc follow by the same geometric sum as in [the grid construction](j20-mix-exact-cuts.md#a-sum-of-two-grid-labels), using integration in place of a grid average. First fix the approximation and then send $n$ to infinity. For an open semicircle use upper and lower continuous approximants differing only near the two endpoints. This proves convergence for either of the two semicircles needed below.

Use the observable event $`A=\{Y\,\mathrm{Re}\,Z(X)\gt0\}`$. There are no ties since $z$ has infinite order. By (1) and (4),

```math
 P_n(A\cap H)=\tfrac12+\tfrac14\mathbb E_{P_n}|\mathrm{Re}\, Z(X)|-o(1) \longrightarrow\tfrac12+\frac1{2\pi}.
```

By (6), conditional on any of the indicated data in $G$, the probability of $A$ is at most $`1/2+o(1)`$ uniformly, whichever sign $Y$ is fixed. Therefore

```math
 Q(A\cap H)\le Q(A\cap G)+Q(H\cap G^c)\le\tfrac12+o(1).
```

The test $`A\cap H`$ can depend on $Q$ as allowed by TV, and uses only the emitted word. The hidden event $G$ occurs only inside the proof. This gives the lower bound in (2). A one-state generator emitting all signs independently and fairly has TV exactly $`\mathbb E_{P_n}|\mathrm{Re}\,Z(X)|/4`$, giving the reverse bound.

## Composition and a control

A reordering of the first $n$ signs preserves (1). Simultaneous sign reversal there conjugates the phase and preserves the law. Concatenating two sign strings before one measurement multiplies their phases, as implemented by composing the rotations. Changing $z$ to a root of unity of fixed order $h$ permits an exact classical generator with at most $h$ states by tracking the signed sum modulo $h$. Distinct counts can then have identical phase and (6) fails. This is the same finite-residue mechanism as [the periodic cosine control](j20-rank-collision.md) at `d8c2c2df8`, where the observed law instead tilts the sign string directly. Exact cut rank at most three comes from the same two coordinates plus a constant in both regimes.

For $h$ independent copies in series, the two-dimensional quantum generator reuses the same memory by its terminal reset. Each prefix cut crosses at most one copy and costs at most three products. An arbitrary partition has nonnegative rank at most $`3^h`$ by multiplying the factorizations. At a fixed $h$ all these bounds are independent of $n$.

For any $`c\in(0,1/(2\pi))`$ and sufficiently large $n$ under the width condition, every classical one-copy fit has TV at least $c$. The same holds for a copy conditional on earlier words of positive simulator probability, because the incoming state may have any distribution. By Cauchy on the difference and sum of square roots, the affinity $`\sum_x\sqrt{P(x)Q(x)}`$ is at most $`\sqrt{1-c^2}`$. Factoring the last conditional probabilities in the whole affinity sum and repeating bounds the full affinity by $`(1-c^2)^{h/2}`$. Zero common prefixes contribute nothing. Since overlap is at most affinity, the full TV is at least

```math
 1-(1-c^2)^{h/2}.
```

This reuses [the conditional amplification argument](../information-dec20/i20-rank-classical.md#whole-words-and-growth). Choosing a sufficiently large **fixed** number of copies gives the separation at any prescribed fixed TV below one, still with the same two rational instruments and periodic switching schedule supplied by time. The number of copies can depend on the tolerance. This does not assert a larger optimal one-copy error than (2).

## Checks and limits

* [Exact arithmetic](j20-mix-rotation.py), run with `python3.13 -B metrics/information-dec20b/j20-mix-rotation.py`, checks 43,688 cells of all bipartitions for lengths through seven first signs, including (1) and the triangle products in $`\mathbb Q(\sqrt3)`$. It checks 1,800 conditional Fourier bounds from biased, time-varying rational kernels of widths one to four. A finite-period phase shows collisions. The fair generator's TV is computed as a rational number before display, giving approximately $`0.1594424`$ for $`n=1024`$ versus $`0.1591549`$ in the limit.
* [Lean](j20-mix-rotation.lean) checks the triangle expansion, the double-sum contraction from a real-part gap, and the integer list deficit. All three pass with standard axioms at trust level zero. The nonperiodicity, endpoint independence, probability estimates, limiting argument and resource claims remain handwritten.
* This construction requires a terminal readout selected by the external clock. It does not decide the corresponding time-homogeneous infinite-process problem or charge the cost of providing the horizon.
