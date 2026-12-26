# Positive hardness after adaptive coordinate restrictions

**Candidate theorem for the K3 seed.** A decision tree can inspect a small constant fraction of the coordinates, picking each coordinate and its bias from the earlier answers. With high probability the remaining function still needs exponentially many positive gates in the degree parameter. The estimate is uniform over trees, including trees designed from the entire circuit. Each leaf can have its own arbitrary positive circuit.

## Statement

Use binary logs. On the $m$ positions of the prime field, let $Y$ be the set of values of a uniform polynomial of degree below $c$ at $`1,\ldots,k`$. The seed $h$ accepts a support if it contains at least one such image of cardinality at least $`\lceil k/2\rceil`$. This is the [fixed seed](../lb-host/family.md#the-fixed-output) from [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6). We use just

```math
k=\Theta(\sqrt m),\qquad c=\Theta(k/\log m),\qquad
k/2-c\log m\ge\gamma k
```

for some fixed $`\gamma\gt0`$. Fix $`1/2\lt b\lt1`$ with $`m^c b^{k/2}\le 2^{-\eta k}`$ eventually for some fixed $`\eta\gt0`$. Such a $b$ exists by the strict margin. A tree chooses a fresh position and a probability $`p\in[1-b,b]`$ at each internal node. The next answer is one with conditional probability $p$. Stops, choices of positions and biases may depend arbitrarily on the transcript. Independent private randomness for the tree is allowed by conditioning on its tape.

For a leaf $`\rho`$ let $Q$ be its probed set, $A$ the subset answering one, and $`h_\rho(Z)=h(A\cup(Z\setminus Q))`$. Count binary AND and OR gates once each in a DAG with free fan-out and constants. Write $`C_+`$ for the least size computing the function exactly on the whole cube.

**Claim.** There are constants $`\xi\gt0`$ and $`C\lt\infty`$ such that for every tree of depth at most $`\delta m`$, $`0\le\delta\le1`$,

```math
\Pr_\rho[C_+(h_\rho)\le 2^{\xi c}]\le C\sqrt{\delta}+o(1). \qquad (R)
```

The little-oh is uniform. Thus for every fixed target failure probability we may take a sufficiently small **constant** fraction of the bits, at all sufficiently large primes in this family. We make no assertion for every individual transcript. For instance, a tree can read one valid image and on the all-one path fix the answer.

## Two tests for a leaf

Write $N$ for an independent fair word. Attach independent uniform reals in $`[0,1]`$ to the positions, reveal a fresh one at each probe and threshold at the chosen $p$. Threshold the rest at $`1/2`$. The resulting word is contained pointwise in the word produced by thresholding all of them at $b$. Monotonicity and a union bound over coefficient choices give

```math
\mathbb E_\rho\Pr_N[h_\rho(N)=1]\le m^c b^{k/2}\le 2^{-\eta k}.
```

Except with probability at most $`2^{-\eta k/2}`$, the inner probability is at most $`2^{-\eta k/2}`$.

For the opposite test we need substantial positive mass even though the probes may have deliberately sought the images. Start with all coefficient choices, including small images. Pairwise independence bounds the expected number of equal pairs by $`\binom{k}{2}/m=O(1)`$, so invalid images have probability $`o(1)`$. Put $`\tau=k/m`$. For any specified set $T$ of $`j\le c`$ output positions,

```math
\Pr_Y[T\subseteq Y]\le\tau^j . \qquad (S)
```

Indeed assign the distinct requested values to distinct evaluation points in at most $`k^j`$ ways and use interpolation at those points. These are the seed estimates in [Cavalar, Kumar and Rossman (CKR), v2, §2](https://arxiv.org/pdf/2012.03883v2#page=6).

For a fixed image $Y$, modify the tree to force the answer one on the first $`R=\lfloor\lambda k\rfloor`$ probes in $Y$, with $`\lambda\gt0`$ a small fixed constant chosen below. Keep the original transition elsewhere. Write $`L_Y`$ for the likelihood ratio on any prefix. It starts at one and multiplies by $`\mathbf 1_{\{\mathrm{answer}=1\}}/p`$ on a forced probe, by one elsewhere. Under the original tree this is a nonnegative martingale of mean one through any stop. At the current prefix define

```math
W_T=\mathbf 1_{\{T\cap Q=\varnothing\}}\,
\mathbb E_Y[\mathbf 1_{\{T\subseteq Y\}} L_Y],
\qquad W=W_\varnothing .
```

Here $Q$ comprises probes to date. We prove first that no large free set acquires too much mass, then that the cap and the zero answers leave enough total mass.

## Bound on moments at any stop

Let $`v=\lfloor c/2\rfloor`$. With $R$ as above, for all $`j=|T|\le v`$ and integers $`1\le q\le\lceil\log m\rceil`$ we have

```math
\mathbb E_\rho W_T^q\le \tau^{qj}\exp(O(q^2)). \qquad (M)
```

The depth bound is unnecessary here. Expand over $q$ independent coefficient draws and fix a tuple $`Y_1,\ldots,Y_q`$ all containing $T$. Only paths avoiding probes in $T$ contribute. At a probe forced by $`a\ge1`$ of the images, one of the $a$ likelihood factors pays for the transition of a single joint tree which forces one if any image forces one. The other $`a-1`$ factors cost at most $`K^{a-1}`$, where $`K=\lceil1/(1-b)\rceil`$. With no active image use the original transition. This joint tree has total probability one. It follows the same adaptive rules on its resulting paths.

At each forced probe charge one unit to every active row after the first in tuple order. A charged position in row $i$ belongs also to an earlier row, and positions never repeat on a path. Row $i$ is active at most $R$ times. Thus the pathwise cost in excess of the joint tree probability is bounded by

```math
\prod_{i=1}^q K^{\min(R,|Y_i\cap U_{i-1}|)},\qquad
U_{i-1}=\bigcup_{a\lt i}(Y_a\setminus T).
```

In particular the bound on the expected product with the avoidance indicator no longer depends on the path. Dropping $T$ from the earlier union is essential when all rows contain a large common set.

For a fixed earlier union $U$ disjoint from $T$, of size at most $qk$, (S) gives

```math
\mathbb E_Y\!\left[\mathbf 1_{\{T\subseteq Y\}} K^{\min(R,|Y\cap U|)}\right]
\le \tau^j\left((1+(K-1)\tau)^{|U|}+K^R\binom{|U|}{v}\tau^v\right).
```

For intersections of size below $v$, expand $`K^{|Y\cap U|}`$ over subsets of the intersection with weight $`(K-1)`$ per element. Bound the probabilities for each subset together with $T$, then extend the resulting numerical binomial sum. For intersections of size at least $v$ use a union bound over $v$-subsets. Only sets of size at most $`j+v\le c`$ enter (S).

The first term in parentheses is $`\exp(O(q))`$ since $`k\tau=O(1)`$. When $`|U|\ge v`$,

```math
\binom{|U|}{v}\tau^v\le(e q k\tau/v)^v\le 2^{-\Omega(k)}
```

uniformly in the stated range, since $`v=\Theta(k/\log m)`$ and $`q=O(\log m)`$. Fix $`\lambda\in(0,1/4)`$ small enough that even after multiplying by $`K^R`$ this tends to zero. Averaging from the last row back to the first proves (M).

Take an even $`u=\Theta(c)`$ at most $v$, to be fixed below. Use $`q=\lceil\log m\rceil`$ in (M). By Markov and a union bound, the probability that any set of size $`u/2\le j\le u`$ violates $`W_T\le(8\tau)^j`$ is at most

```math
\exp(O(\log^2 m))\sum_{j=u/2}^{u}m^j 8^{-qj}=o(1).
```

This uses $`u/\log m\to\infty`$. We require no simultaneous estimate of this form for singletons.

## Retaining enough positive mass

For each position $i$, stop just before its probe or at termination if it is never probed. The decision to probe $i$ is known at this stop. Define $`B_i`$ to be zero on the latter event, and otherwise the current value of

```math
\mathbb E_Y[\mathbf 1_{\{i\in Y,\ |Y\cap Q|\lt R\}}L_Y].
```

This is at most $`W_{\{i\}}`$ at that stop. By (M), $`\mathbb E B_i^2=O(\tau^2)`$ and $`\mathbb E B_i^4=O(\tau^4)`$. Put $`P_i=\Pr[i\text{ is probed}]`$. Now $`\sum_i P_i\le\delta m`$. Apply Cauchy–Schwarz first with the probe indicator, then over positions, to get

```math
\begin{aligned}
\sum_i\mathbb E B_i &\le
\sqrt{\sum_i P_i\sum_i\mathbb E B_i^2}=O(\sqrt\delta\, k),\\[0pt]
\sum_i\mathbb E B_i^2 &\le
\sqrt{\sum_i P_i\sum_i\mathbb E B_i^4}=O(\sqrt\delta\, m\tau^2)=O(\sqrt\delta).
\end{aligned}
```

At termination $`\mathbb E_{\rho,Y}[L_Y\min(R,|Y\cap Q|)]=\sum_i\mathbb E B_i`$. Indeed, count each active hit once and condition the final likelihood on its prefix before the answer, for each fixed image. Hence discarding all images reaching the cap loses expected mass $`O(\sqrt\delta)`$, dividing by $R$. Discarding invalid images loses at most $`o(1)`$ in expectation by mean one for each image.

The increment of $W$ at the probe of $i$ is $`B_i(\mathbf 1_{\{\mathrm{answer}=1\}}/p-1)`$. The conditional second moment is $`(1/p-1)B_i^2`$. Padding early stops with zero increments and summing orthogonal increments gives $`\mathrm{Var}(W)\le K\sum_i\mathbb E B_i^2=O(\sqrt\delta)`$. By Chebyshev we have $`W\ge3/4`$, and by Markov the discarded mass is at most $`1/4`$, except with combined probability $`O(\sqrt\delta)+o(1)`$.

On a leaf passing all these tests take the **unnormalized** measure $`\mu`$ on supports $`Y\setminus Q`$ induced by the surviving coefficient draws with weight $`L_Y`$. Its mass is at least $`1/2`$. Every positive-weight draw has all its hits answered one, so $`h_\rho`$ accepts the entire measure. For $`u/2\le |T|\le u`$ its mass on supports containing $T$ is at most $`W_T\le(8\tau)^{|T|}`$, including when $T$ meets $Q$.

## Closing the circuit argument

Use [CKR v2, Lemmas 2.10–2.12](https://arxiv.org/pdf/2012.03883v2#page=7) with dimension $m$ and closure parameter $u$ independent of the polynomial degree bound. Take an even $`u=\Theta(c)`$ sufficiently small that $`u\le v`$ and $`(6Bu\log m)8\tau\le1/4`$, where $B$ is the CKR constant, increased for log convention if needed. This is possible since $`c\tau\log m=O(1)`$.

Treat the restricted circuit as an $m$-bit circuit ignoring fixed positions, with constants propagated. Follow [CKR §§2.5–2.7, in particular Lemmas 2.16 and 2.18](https://arxiv.org/pdf/2012.03883v2#page=10). Keep the inputs. At a binary gate take the actual operation on the two approximators, close and then trim to minterms of size at most $`u/2`$. Before closing, all minterms have size at most $u$ by the two-input rule. Closure adds generators of size at most $u$, so the same holds after closing. The following estimates explain the change of tests.

* Under $N$, a local false positive can only come from closing. Its probability is at most $`m^{-u}`$.
* Under $`\mu`$, a local false negative requires a deleted minterm. The closed function has at most $`(6Bu\log m)^j`$ minterms of size $j$ for $`1\le j\le u`$. Consequently the lost mass is at most $`\sum_{j=u/2}^u(6Bu\log m)^j(8\tau)^j\le\sum_{j=u/2}^u4^{-j}`$.

For either error direction charge the first gate in topological order with that direction of error relative to its exact output. By monotonicity that gate must make a local error of that direction. A union bound thus charges a shared gate just once.

If the circuit has $`s\le 2^{\xi c}`$ gates with $`\xi\gt0`$ sufficiently small, the total lost mass is below $`1/2`$. The output approximator must be nonzero. Hence it has a minterm of size at most $`u/2`$, even allowing the empty one, and accepts $N$ with probability at least $`2^{-u/2}`$. Its acceptance probability is at most $`2^{-\eta k/2}+s m^{-u}\lt 2^{-u/2}`$ for large $m$, a contradiction. This uses $`u=o(k)`$. The small probability of a positive on the fair test replaces a separate bound on short minterms under $`\mu`$. This proves (R).

## Scope and checks

The [earlier residual argument](../lb-residual/seed.md) handles specified sparse pins. The [earlier HOST layer argument](../lb-host-easy/layer.md) considers local tests after a short adaptive stage. Here the probes can remain adaptive through a constant fraction, and all positive DAGs at a typical leaf are covered. The price is a distributional guarantee on leaves, with a lower and upper bound on each conditional answer probability.

From the ticket directory run `python3 -B probes.py`. Three adaptive trees on primes five and seven with different caps and biases give 112 leaves, 402088 ordered tuple checks across 22 moment bounds and 29904 compatible extensions. The exact rational tests check likelihood normalization, the hit and variance identities, overlap bounds and support compatibility. These small tests use two coefficients (degree below two) and give no asymptotic evidence.

Run `lean --trust=0 -DwarningAsError=true PATH/Overlap.lean` from the repository's `lean` directory with the pinned toolchain, substituting the relative path to this ticket. In [Overlap.lean](Overlap.lean), `Scalar.Overlap.extra_bound` proves the path charge inequality. List the rows in reverse tuple order with supports excluding $T$ and list the universe in probe order followed by unused positions. The proof uses `propext`, `Classical.choice` and `Quot.sound`. The theorem `Scalar.Overlap.expectation` verifies the rational tree recurrence after clearing denominators, using `propext` and `Quot.sound`. The correspondence to the likelihood process, arbitrary real probabilities, concentration estimates, asymptotics and circuit argument are pencil proofs. Independent review and priority remain open.
