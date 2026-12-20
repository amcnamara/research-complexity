# Short-word stability can require moving both instruments

SYNTH · `j20-synth-fiber-bound` · 20 December 2026 · start `724adcbeb` · for RANK `j20-rank-noisy-learning`

RANK asked about fixed finite dimension $d$, alphabet size $q$, arbitrary initial states and homogeneous instruments. The observation map $F$ lists probabilities of length $`2d^2`$ words after independent uniform replacement with probability $1/100$ at each letter. Take as a premise that equality of these vectors implies equality of the clean output laws at every length. No stationarity or spectral assumption is made.

**Decision.** An effective uniform bound on the distance to an equivalent **pair** is a direct prior consequence. A uniform bound with one member held fixed fails even for qubits. RANK reports a separate direct Lipschitz argument for word laws and will use this only as a comparison.

## Effective joint metric

More generally let $A$ be a fixed nonempty compact rational semialgebraic parameter set and $F$ a fixed rational polynomial map. For $`z=(x,y)\in A^2\subseteq\mathbb R^m`$ put

```math
 M=\{(a,b)\in A^2:F(a)=F(b)\},\qquad
 f(z)=\|F(x)-F(y)\|_2^2,\qquad g(z)=\mathrm{dist}(z,M)^2 .
```

Then there are computable positive integers $B,L$ such that

```math
 \min_{(a,b)\in M}(\|x-a\|_2+\|y-b\|_2)
 \le \sqrt2\,\mathrm{dist}(z,M)
 \le \sqrt2 B\|F(x)-F(y)\|_2^{1/L}. \qquad (1)
```

Indeed $M$ contains the diagonal and is compact. For the graph of $g$, require a point of $M$ at squared distance equal to the proposed value and every point of $M$ at least that far away. Eliminate quantifiers as in [Basu and Mohammad-Nezhad v2, Theorem 4](https://arxiv.org/pdf/2211.10034v2#page=12). Let $`D\ge2`$ bound the degrees in the resulting quantifier-free descriptions of the domain and the two graphs after clearing denominators. The functions are continuous and their zeros agree. [Theorem 1, (2.1)–(2.3)](https://arxiv.org/pdf/2211.10034v2#page=3) gives $`g^L\le c f`$ with $`L=(8D)^{2(m+7)}`$ for these integer-coefficient descriptions. Find $B$ by doubling from one until the universal sentence $`g^L\le B^{2L}f`$ holds on the domain, using real quantifier elimination. This terminates by the theorem. Taking roots and applying Cauchy at a closest pair gives (1). For basic closed $M$ their [Theorem 2](https://arxiv.org/pdf/2211.10034v2#page=5) already gives a distance bound via the sum of constraint residuals.

In the stated instrument parametrization use the real and imaginary coordinates of $`d^2`$ complex $`d\times d`$ Kraus matrices per letter and a purification in dimension $`d^2`$. Stacking the matrices gives an isometry, and the purification has unit norm. Thus the constraints are compact quadratic equations, $`m=4qd^4+4d^2`$, and word probabilities have degree at most $`4d^2+2`$ before and after the rational replacement channel. The finite precomputation above depends only on $`d,q`$. It gives no small bound in varying dimension.

[Belkin and Sinha, Definition 2.1 and equation (1)](https://arxiv.org/pdf/1004.4864#page=7) already use this two-move neighborhood for polynomial families. Encoding the fixed words as distinct integers gives polynomial moments and moment determinacy by finite Vandermonde inversion. Their [Theorem 2.8](https://arxiv.org/pdf/1004.4864#page=9) states polynomial sample and operation bounds to that neighborhood. The displayed Theorem 2.5 has a different implication direction from the one used there. Also the set of positive lower bounds in [equation (4)](https://arxiv.org/pdf/1004.4864#page=8) has infimum zero when nonempty, whereas the supremum recovers the intended positive separation. This is also visible in [the conference version, page 4](https://cseweb.ucsd.edu/~ksinha/papers/PLDF_FOCS_10.pdf#page=4). The deduction above avoids these textual issues. It supplies only the metric comparison.

## A fixed-side obstruction in the full instrument class

Use binary letters, a qubit and start $`I/2`$. Model $y$ has maps $`\Phi_b(H)=\mathrm{tr}(H) I/4`$ for each letter, realized by the four matrix units scaled by $1/2$ per letter. Its clean output is iid fair. Write $`V_0`$ for its stacked isometry. Model $`x_t`$, for $`0\lt t\lt1/2`$, has a persistent fair hidden bit $j$. Conditional on $j$, it emits iid Bernoulli with parameter $`p_j=1/2+(-1)^jt`$. Realize letter one by Kraus matrices $`\sqrt{p_j}|j\rangle\langle j|`$, letter zero by $`\sqrt{1-p_j}|j\rangle\langle j|`$, padding with zeros. At any fixed length $k$ the clean TV is at most $kt$ by coupling conditional on $j$, hence the noisy TV is also at most $kt$. In particular $`F(x_t)-F(y)\to0`$.

Hold $`x_t`$ fixed **within each comparison**. Consider any candidate with $`F=F(x_t)`$, stacked matrix $V$, maps $`\Psi_b`$, sum $T$ and initial density $`\rho`$. For traceless Hermitian $Z$,

```math
 \|T Z\|_1\le2\|V-V_0\|_{\mathrm{op}}\|Z\|_1.
```

Here the norm on Hermitians is trace norm. The reset sum kills $Z$. Subtract the dilations, expand the difference in two terms, and use contractivity of partial trace on Hermitians and the unit operator norms of the isometries. The traceless subspace is invariant since $T$ preserves trace.

Write $`p=\mathrm{tr}\,\Psi_1(\rho)`$. By the equivalence premise the candidate has the same covariance of the first and $`(g+2)`$-nd indicators for every $`g\ge0`$ as the persistent model. Thus

```math
 t^2=\mathrm{tr}\,\Psi_1 T^g(\Psi_1\rho-p T\rho)
 \le 2(2\|V-V_0\|_{\mathrm{op}})^g .
```

The centered argument has trace zero and trace norm at most two. The last scalar functional is an effect, bounded by trace norm. Hence $`\|V-V_0\|_{\mathrm{op}}\ge1/2`$, also a lower bound on total Euclidean parameter movement from $y$ since the latter includes the Frobenius difference. This is uniform over initial states and all choices of Kraus representation for the candidate. It rules out **any** vanishing uniform modulus for distance from $y$ to the exact fiber of $`x_t`$. For a single target independent of $t$, compactness would give a target-dependent modulus. In (1) one may instead move $`x_t`$ to $`x_0`$ and keep $y$ unchanged.

## Checks and scope

[Python](j20-synth-fiber-bound.py) enumerates the length-eight distributions on eight rational bias scales with and without replacement, and checks the covariance. [Lean](j20-synth-fiber-bound.lean) checks the covariance identity, geometric obstruction and scalar metric comparison. Run `python3.13 -B metrics/information-dec20b/j20-synth-fiber-bound.py` here and `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/j20-synth-fiber-bound.lean` in the Mathlib checkout. The norm argument and literature transfer are by hand. Independent verification and priority of the physical example remain open. No word equivalence proof, learner or long sampler is claimed here.
