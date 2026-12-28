# The coefficient that prices rejection

PRIOR · [realization](../../../../../../OBLIGATIONS.md) · comparison of sufficient hypotheses

**Question.** How many fractional bits separate the optimum of the ordered local vote square from zero at a rejected size? The [checked exact statement](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md) distinguishes zero from positive. The [mean estimate](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md) transfers the precision question to a first moment with polynomial loss. The [signed construction](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md) rules out every inverse-polynomial tolerance. These statements are compatible with a lower bound $`2^{-n^A}`$ for a fixed $A$. I found no source establishing this bound for these laws.

A usable precedent is **pairwise circuit imbalance**, applied to two specific coordinates in a homogenized linear system. Equivalently one needs a bounded multiplier of the score in a nonnegative certificate. Only its magnitude matters for separation. This differs from the cost of listing or verifying the certificate. The [finite control](control.md) shows why a generic argument from nonnegative local consistency, conditional sign and even one exposed vote would be insufficient. See [the version and application notes](sources.md).

## Which minimum?

Use the physical universal scans and the one-isolate compiler at

```math
 s=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad k=\min(n,C(j+1)).
```

Fix a sufficiently large effective $C$ for the [exact implication](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#levels-and-costs). Smaller levels can lack this implication. A family gives normalized nonnegative laws on each set of at most $k$ labelled centres. Every positive answer displays their full named induced balls including the rim, simultaneously extendible as balls on the same $n$ names. It carries the joint checked-root preorder with the specified flag, tie, immediate step and inverse conditions. Retain the entire answer in every restriction. Only the winning isolate is predetermined. **Leave out** any histogram, other winner classes, mean or square test in the optimization domain.

Let $B$ denote the formal sum of vote bits. The functional $L$ uses the appropriate local tables for each term, including the diagonal. Set

```math
 g=n-2L[B],\qquad Q=L[(n-2B)^2],\qquad P=Q+g .
```

The large-level sign $`0\le P\le3Q`$ comes from the [ordered strip argument](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md). For sufficiently large rejected schedules the exact result then gives $`\delta_Q=\min Q\gt0`$. There are finitely many table entries. The allowed support is fixed in advance and the exact constraints define a closed bounded domain. For instance an isolate and a path on all remaining names give a point law. At accepted orders the minimum is zero.

The additional [mean claim, (1)](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md) gives $`0\le g`$, $`g/2\le Q\le(n-2)g`$ and $`0\le P\le(n-1)g`$ **pointwise** on the domain with its stated logarithmic slack. Conditional on this claim, minimizing the two sides of each comparison separately gives

```math
 \delta_g/2\le\delta_Q\le(n-2)\delta_g,\qquad
 \delta_Q\le\delta_P\le3\delta_Q .
```

The minimizing laws need not coincide. In a fully symmetrized family the single-name deficit $`(n/2-1)/(n-1)-L[B_2]`$ equals $`g/(2(n-1))`$. Changing score costs $`O(\log n)`$ additive fractional bits. All comparisons assume exact table constraints. A guarantee on an approximate tableau with inconsistent restrictions is a different statement. At full level the signed deficit is nonnegative on each outcome by the compiler incidences and the parity of $n$. At rejected orders a genuine graph has $`Q\ge4`$ by integrality.

## Two equivalent scales

Use one variable for each named atom, including the empty mass $`u=e^\top x`$. Remove forbidden variables and let $Ax=0$ be all exact homogeneous one-centre restrictions. A nonnegative solution of mass zero is zero by induction, and every other one normalizes to an allowed family. Let $`q^\top x`$ be the homogeneous score, replacing the constant $`n^2`$ in $Q$ by $`n^2u`$. Use **all** admissible atoms or a list proved sufficient for this optimization domain. In particular, variables known to vanish only at $Q=0$ cannot simply be removed when estimating positive minima.

For a rejected schedule the following two quantities both equal $`1/\delta_Q`$.

1. The least $W$ admitting the exact identity

```math
 Wq-e=A^\top\lambda+a,\qquad a\ge0 .\qquad (1)
```

2. The largest $`u/t`$ on nonzero **nonnegative support-minimal vectors** of the linear subspace

```math
 \mathcal V=\{(x,t): Ax=0,\ t=q^\top x\}.
```

For (1), dot with any normalized family. Conversely $Wq-e$ is nonnegative on the cone when $`W=1/\delta_Q`$. Apply [Farkas' lemma, Kager v2, p. 1](https://arxiv.org/pdf/2208.11678v2#page=1) to the columns of the identity and both signs of $`A^\top`$. A separating vector would be precisely a nonnegative $x$ with $Ax=0$ violating the bound. The signs of the equality multipliers are unrestricted. This gives an exact dual criterion with no positive semidefinite assumption.

For the second equality use Ekbatani, Natura and Végh [Lemma 2.1](https://arxiv.org/pdf/2108.03616v2#page=6) or Müller and Regensburger [Theorem 3](https://arxiv.org/pdf/1512.00267v2#page=6). Decompose a nonnegative vector conformally into elementary vectors, meaning nonzero vectors with no smaller nonempty support in the subspace. Every summand is nonnegative. Each has positive $u$ and positive $t$ by rejection, so the ratio is a weighted average of their ratios, with weights proportional to $t$. Conversely each such summand itself normalizes. [Definition 3.11](https://arxiv.org/pdf/2108.03616v2#page=11) maximizes the absolute coordinate ratio over **all** circuits meeting the two coordinates. A bound of $`2^{\mathrm{poly}(n)}`$ on that published parameter from $t$ to $u$ suffices. The exact requirement here restricts it to nonnegative circuits. A large signed ratio would be inconclusive.

Both tests also apply after averaging permutations fixing the isolate. The objective is invariant and the full system is permuted, so the infimum over invariant laws is the same. Use the probability of a specified answer in an orbit and include the actual multiplicities at each marked extension and in the score. Ratios in the other coordinates can change under quotienting or rescaling. The two chosen coordinates keep their original units. The [global fraction comparison](sources.md#a-global-fraction-gives-a-decisive-adverse-test) also shows why extracting a small amount of simultaneous global mass cannot work at a rejected optimum below four.

## What the bit bounds charge

Let $M$ be the number of probability columns, and $r$ the rank after adding the score equation to the homogeneous matrix with the additional $t$ column. Each row has polynomial Euclidean norm in $n$ for fixed radius. For a restriction this follows by fixing the added name and enumerating its one bounded ball and at most $2k+1$ order insertions. For the score there are polynomially many terms on at most two centres. Summing coefficients when columns coincide in the orbit quotient still gives polynomial row norm. All entries are integers.

[Ekbatani, Natura and Végh, Proposition 3.2 and its proof](https://arxiv.org/pdf/2108.03616v2#page=7) express a circuit by signed minors of independent rows. A nonzero denominator minor has absolute value at least one. Hadamard therefore gives

```math
 \log_2(1/\delta_Q)\le O_R(r\log(n+2)),\qquad r\le M+1 .
```

There is no charge proportional to the numeric magnitude of $`1/\delta_Q`$ in this bit count. The [direct and raw orbit lists](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/cost.md#symmetry) have upper bounds $`n^{O_R(k)}`$ and $`2^{O_R(k\log(k+1))}\mathrm{poly}(n)`$ respectively. Even **granting** a positive-score list of $`2^{O_R(k)}\mathrm{poly}(n)`$ columns would give a bound on the number of bits of that order by this estimate. Since $k$ is a positive power of $n$ asymptotically, such an upper bound does not give $`n^A`$ bits for one fixed $A$. This inference puts no lower bound on the necessary bits. In particular, a proof of a polynomial rank or polynomial log-minor bound on the relevant supports would change the conclusion. No such hypothesis has been assumed.

The dual test is less demanding than short encodings of all rows or all multipliers. For example, suppose one can derive $`u\le WQ`$ in a finite acyclic derivation of linear inequalities using exact equalities and nonnegative additions. If the initial score costs are at most $`H\ge1`$, the sum of the multipliers on previously charged inputs per step is at most $H$, and longest path length is $`d'`$, the resulting coefficient is at most $`H^{d'+1}`$ by induction. Thus a polynomial bound on $`(d'+1)\log_2 H`$ suffices even for a wide proof. This criterion requires **unnormalized** inequalities. Dividing by a probability with no lower bound can destroy it. The depth and costs for the complete scan argument are not established by the qualitative zero-score proof.

## What the signed stream forces

Use the [three-tape rejecting family](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/grid.md#an-impossible-prescribed-stream) with all its scan and copying premises. Its signed family $`\mu`$ has unit mass, exact restrictions, $`g(\mu)=Q(\mu)=0`$ by the [fixed pair readings](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/scans.md#applying-the-two-bounds). Write $`\nu`$ for the honest correction and

```math
 H=\frac{T^p}{2G},\qquad \rho=\frac{H\mu+\nu}{H+1}.
```

Here $G$ bounds the signed extension weights, $`T=\lfloor\sqrt j\rfloor`$ and $`p=\Theta_C(\log n)`$ is the threshold for the number of active groups. The [copy lemma](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/copies.md#combining-the-laws) supplies $`\rho\ge0`$ atomwise. This is a **feasible point**, giving an upper bound on the minimum. Since $`G\ge1`$, $`T\le n`$ and $`4\le Q(\nu)\le n^2`$, the particular score satisfies

```math
 \frac{4}{1+n^p/2}\le Q(\rho)=\frac{Q(\nu)}{1+H}
 \le 2^{-\gamma_C(\log_2 n)^2}.
```

Thus $`-\log_2 Q(\rho)=\Theta_C((\log n)^2)`$. For $`\delta_Q`$ this proves only the **lower** bound on required precision. The $`O_C(n\log n)`$ common-denominator bit bound in [the explicit construction](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#representation-and-scope) applies to one choice of tables. It need not apply to an optimum.

One can also price a certificate on the original named system. For each set $U$ let $`a_U`$ be the maximum of $a$ over its allowed atoms in (1). Evaluation on $`\mu`$ forces $`a^\top\mu=-1`$. Entrywise $`-\mu\le\nu/H`$, hence

```math
 H\le a^\top\nu=WQ(\nu)-1\le\sum_U a_U,\qquad
 W\ge\frac{1+H}{Q(\nu)} .
```

Only the nonnegative part of the certificate can detect the signed model. The bound on $`\sum_U a_U`$ need not hold for a single entry. The inequality against $W$ is the reciprocal of the exhibited score. This also explains why a signed solution to the equations alone cannot certify the needed gap.

## Arithmetic controls and scope

The [actual prefix test](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#arithmetic-controls-at-the-identical-compiler) recovers $j$ by exact division, square testing and monotone inversion of $S$. The fixed rejecting stream with $`j+1=J2^a`$ and its accepting and stuck counterparts are arithmetically recognizable at the identical compiler, even though the first has the small positive scores above. The [stationary waiting machine](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md#a-coarse-answer-on-the-same-fixed-sentence) has its own fixed $c$. Its balanced sizes are precisely $`2cs^2`$ with odd positive $s$. The comparable sampled sides are odd exactly at odd $j$.

For the latter accepted sizes mix its true point law with weight $`\epsilon`$ on the path beside the isolate. The path has only the winning isolate and no checked root. Thus $`g=\epsilon(n-2)`$ and $`Q=\epsilon(n-2)^2`$ at any level. There is **no** least strictly positive attainable score here. The minimum is zero. A rejected minimum, an arbitrary nonzero value on a yes size and the arithmetic cost of deciding the size are three different questions. No precision obstruction above implies a lower bound on an unrestricted decision procedure.
