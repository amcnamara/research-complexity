# The formula threshold and an obstruction to approximating each gate

[Signed lower bound](kernel.md) · [Fixed and adaptive masks](masks.md) · [Gate events](gates.md)

## Sharp scale of uniformity for polynomial formulas

Allow the projection order $K$ to vary with $N$ temporarily. For any fixed positive erasure fraction and average rejection bounded below by a positive constant, the formula lower bound grows as $`2^{\Omega(K)}`$ by (3)–(5). Therefore a polynomial formula needs $`K=O(\log N)`$. Conversely, for **every** fixed $`0\lt\eta\lt1/2`$ and $`0\lt c\lt1-H_2(\eta)`$ there is a constant $`\delta_0\gt0`$ such that, for every $`1\le K\le\delta_0 N`$ and sufficiently large $N$, an affine family and a binary monotone formula satisfy

```math
a_{\lfloor\eta N\rfloor}\le 2^{-cN},
\qquad L\le N\,2^{O(K+1)} .
\qquad (25)
```

Here $`a_h`$ allows the **best** mask after seeing the whole word, $L$ counts leaves, and the implicit constant may depend on $`\eta,c`$. In particular logarithmic uniformity suffices for a polynomial formula, with a fixed positive erasure fraction and exponentially small adaptive acceptance. In the linear regime this matches the order of the exponent for formulas and gives no polynomial circuit.

Choose $`H_2(\eta)+c\lt\lambda\lt1`$. Choose a sufficiently large integer $C$ with $`1-H_2(1/C)\gt\lambda`$ and $`1/C\lt\lambda-H_2(\eta)-c`$. Set $`\delta_0=1/C`$ and split into blocks of lengths between $CK$ and $2CK$, appending any remainder to the last block. On a block of length $n$ take a binary subspace of codimension $`\lfloor\lambda n\rfloor`$ projecting uniformly through order $K$. The [random matrix argument](masks.md#affine-examples-and-their-gate-costs) applies since $`K/n\le1/C`$. The product of the uniform laws has the required projections. The total codimension $r$ exceeds $`(H_2(\eta)+c)N`$ by the choice of $C$.

On each block use the disjunction over its subspace of the conjunction of the indicated rails. Conjoin the blocks. The number of leaves is at most $`N2^{2CK}`$. Because the blocks use disjoint positions, acceptance means a whole product word is offered. The union of radius $`\lfloor\eta N\rfloor`$ balls about the $`2^{N-r}`$ product words has relative size at most $`2^{-r+NH_2(\eta)}`$. This proves (25).

## Even a simple gate can require expensive errors

Consider the following proposed approximation step on the actual two-rail experiment. At each gate use a monotone DNF of width at most a small constant fraction of the positions. Seek small underestimation on the positive law, and extremely small overestimation on the starred law, with error paid once for each gate. The obstruction here concerns errors against the **true value of a gate**. It does not assume a bound on the number of terms in the approximant.

Fix $`0\lt\rho\lt1/2`$, $`0\le\eta\lt1`$ and $`C\gt1/(1-H_2(\rho))`$. Use the fully uniform law on singletons. Let $`r=\lceil C\log_2 N\rceil`$, $`m=\lfloor N/r\rfloor`$ and split off $m$ disjoint blocks of length $r$, ignoring extra positions. Let $G$ require at least $`s=\lceil\rho r\rceil`$ plus rails in every block. The predicate is a monotone circuit with $O(Nr)$ binary gates by tracking all prefix thresholds up to $s$. On singletons,

```math
\Pr[G=0]\le m\,2^{-r(1-H_2(\rho))}=o(1)
```

by the binomial bound since $`s-1\lt \rho r`$. Suppose a monotone DNF $D$ of width at most $ms/2$ positions has singleton probability $`\Pr[G=1,D=0]\le1/4`$. For the uniform mask of size $`h=\lfloor\eta N\rfloor`$, it must obey

```math
\Pr[D(Y)=1,G(Y)=0]
\ \ge\ \frac m4\,2^{-r}\frac{\binom{N-r}{h}}{\binom Nh}
\ =\ N^{-\left(C\log_2(2/(1-\eta))-1\right)+o(1)}
\qquad (26)
```

for large $N$. For independent stars of probability $`\eta`$ replace the ratio by $`(1-\eta)^r`$ with the same exponent.

Indeed at least half the uniform singletons satisfy both predicates. At each such word choose a satisfied term of $D$. In at least half the blocks it specifies fewer than $s$ plus positions, by its total width. For each block separately, start with a uniform word and replace just that block by fresh uniform bits before applying the independent mask. The resulting word always has the same target law. On the event just described for this block, with probability $`2^{-r}`$ the fresh block has plus signs exactly at its required plus positions. If also no mask position lands in this block, the term still holds and this block fails. Every other block still passes since all passed before starring. The resulting events indexed by the **unique failing block** are disjoint in the common target space. Sum their lower bounds. This gives (26). The asymptotic equality uses $`r=O(\log N)`$ in the without-replacement product.

As $`\rho`$ decreases and $C$ approaches its permitted lower limit, the exponent cost approaches $`\log_2(1/(1-\eta))`$. In particular, for fixed $`\eta\lt1/2`$ choose fixed $`\rho,C`$ with this cost below one. Even an $o(1/N)$ overestimation target at such a gate is impossible within the indicated linear width. This uses consistent tests on just the plus rails. The obstruction survives shared gates being counted once. It leaves open schemes controlling only the error of a local operation on already approximated children, or charging many gate errors jointly.
