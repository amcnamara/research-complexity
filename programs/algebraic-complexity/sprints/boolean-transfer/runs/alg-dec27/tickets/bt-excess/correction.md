# Recovering the transversal polynomial by marking only excess occurrences

**CONTEXT · formal.** Let $P$ be the output of a division-free arithmetic DAG with $s$ binary gates, $N$ variables, field constants and arbitrary reuse. Count additions, subtractions and multiplications. The main case is $`\mathbb F_2`$. Write $`R_1,\ldots,R_d`$ for disjoint table slots and $`\deg P\le d+h`$ for the total degree of the output **after cancellation**, with $`h\ge0`$. There is no degree restriction at internal gates. A transversal monomial uses one variable per slot, each to the first power, and no other variables. Write $`\Pi_R`$ for projection onto these monomials, and $L$ for the linear map replacing each monomial by the product of its distinct variables.

**Claim.** Under the fixed-graph circuit premise EXT-UP below there is a polynomial $Q$ of degree at most $d+h$ with

```math
 \Pi_R Q=\Pi_R L(P),\qquad
 C(Q)\le (N+s+2)^{o(h)}
 \qquad (h\to\infty).
 \qquad (1)
```

Here $C$ denotes minimum exact DAG size. In fact $Q$ is correct on **all supports of size at least** $d$. The exponent is uniform in $N,s,d$. The construction of $Q$ needs no agreement hypothesis and no slot masks. Recovery of the actual transversal polynomial costs at most another factor $`2^d(d+1)^2`$ up to an additive $`2^d`$ gates. Thus the requested cost $`(N+s+2^d)^{o(h)}`$ holds for $N\ge1$, also on the at-most-one domain. Empty slots give zero transversal part. Below assume nonempty slots, $1\le d\le N$. The case of zero slots just extracts the constant coefficient.

## The support calculation

The supervisor suggested a Hasse expansion about $x$ with the following correction. We give signs for general fields, with subtraction equal to addition for the binary application.

```math
 B_j(x)=x(1-x)^j+(1-x)(-x)^j,\qquad
 D_\alpha P(x)=[z^\alpha]P(x+z).
```

In particular $`B_0=1`$ and $`B_1=0`$. For $j\ge1$ the polynomial $`B_j`$ is divisible by $x$ and has degree at most $j$ by cancellation of the two leading terms. For $m\ge1$,

```math
 \sum_{j=0}^m\binom mj x^{m-j} B_j(x)
 =x\big(x+(1-x)\big)^m+(1-x)\big(x-x\big)^m=x .
 \qquad (2)
```

For $m=0$ the sum is one. Hence the untruncated sum of $`D_\alpha P(x)\prod_i B_{\alpha_i}(x_i)`$ over all multiindices is $L(P)$, by testing monomials. Hasse coefficients keep binomial multiplicities in the base field without division by factorials.

Set

```math
 Q(x)=\sum_{t=0}^{2h} Q_t(x),\qquad
 Q_t(x)=\sum_{|\alpha|=t} D_\alpha P(x)\prod_i B_{\alpha_i}(x_i).
 \qquad (3)
```

For a source monomial $`x^\beta`$ each nonzero term has support **exactly** $`\{i:\beta_i\gt0\}`$ in each of its monomials. Indeed an unmarked identifier keeps its original power and a marked identifier retains a factor $`x_i`$. No term increases the total degree. This applies even when the truncation omits most of the expansion.

If the support has size $a\ge d$, all its indices of multiplicity one must be unmarked because $`B_1=0`$. The total multiplicity of all nonsingletons is bounded by

```math
 \sum_{\beta_i\ge2}\beta_i
 \le 2\sum_{\beta_i\ge2}(\beta_i-1)
 =2(|\beta|-a)\le2h .
 \qquad (4)
```

Thus (3) is the full expansion on those supports. Smaller supports cannot contribute to a transversal. This proves the polynomial assertions for $Q$. It also explains why we can move the supervisor's proposed masks to the very end.

The cutoff in (4) really can be attained. With $d=h$ take a monomial $`\prod_{i=1}^h x_i^2`$ with one identifier in each slot. In (3) only marking both occurrences at all $h$ identifiers supplies the transversal coefficient. In contrast, $`x_1^2`$ with $d=2,h=0$ survives as a nontransversal term in $Q$. Taking the degree $d$ alone need not work, even if $P$ agrees with a set-multilinear target on the cube. For example use $`P=x_1x_2+x_1^2-x_1`$ with two singleton slots.

## Agreement and the final gate count

Let $f$ be any transversal polynomial agreeing with $P$ at Boolean assignments having at most one selected entry per slot and zero outside the slots. For each transversal $T$, inclusion-exclusion over **all subsets** gives

```math
 [x_T]L(P)=\sum_{S\subseteq T}(-1)^{d-|S|}P({\bf1}_S)=[x_T]f .
 \qquad (5)
```

This is [Goldman, Lemma 4.1 and Theorem 4.2](https://zenodo.org/records/24754647). It applies in particular on the full cube. Agreement on exact-one points alone does not justify (5). With two singleton slots the constant one and $`x_1x_2`$ agree there but have different transversal coefficients.

For $`J\subseteq[d]`$, set to zero all variables outside the slots indexed by $J$. Sum the resulting restrictions of $Q$ with signs $`(-1)^{d-|J|}`$. Only monomials hitting every slot remain. Their part of degree $d$ is exactly $f$. Gatewise coefficient vectors through degree $d$ under the scaling $`x\mapsto u x`$ cost at most $`(d+1)^2`$ gates per original gate by truncated convolution. Thus over the binary field

```math
 C(f)\le 2^d\big((d+1)^2 C(Q)+1\big).
 \qquad (6)
```

One can instead use Goldman's Lemma 6.1 with factor $`2\cdot 3^d`$. This step deals with monomials using many distinct identifiers in a single slot. The correction alone does not identify which slots are occupied.

## Reduction to two multilinear factors in flag variables

This is an adaptation of the position flags suggested by SYNTH for **total** degree, relayed through the supervisor. The change for **excess** is to label only the marked Taylor positions and evaluate their multiplicities by two choices of weight. No position is allocated for an unmarked occurrence. In particular the large parameter $d$ does not enter the exponent here.

For $t=0$ take $Q_0=P$. For each $`1\le t\le2h`$ introduce flags $`y_{ji}^+,y_{ji}^-`$ for $`1\le j\le t`$, $`1\le i\le N`$. Evaluate the original DAG on upper triangular matrices indexed by $`0,\ldots,t`$, using scalars times the identity for constants and

```math
 x_i I+\sum_{j=1}^t (y^+_{ji}+y^-_{ji}) E_{j-1,j}
```

for $`x_i`$. Keep the original order of the input positions at every multiplication. Let $A$ be entry $`(0,t)`$ of the output. Every monomial of $A$ uses exactly one flag per position. This follows from a path through intermediate matrix indices, or by induction on subintervals at the gates. Thus $A$ is homogeneous and multilinear in flags. It can be zero.

Form the second polynomial

```math
 F=\prod_{i=1}^N\left[
 x_i\prod_{j=1}^t(1+(1-x_i)y^+_{ji})
 +(1-x_i)\prod_{j=1}^t(1-x_i y^-_{ji})
 \right],\qquad B=[F]_{\text{flag degree }t}.
```

Each flag occurs once in the displayed formula for $F$. After homogeneous extraction $B$ is a multilinear **DAG** in the flags. The coefficient variables $x$ are used freely. Computing $A$ and $B$ costs $`O((N+s+1)(t+1)^3)`$ gates by matrix multiplication and truncated convolution.

Match the monomials of degree $t$ of $A$ and $B$ and sum the products of their coefficients in $K[x]$. For an ordered list of identifiers in the positions of $A$, suppose identifier $i$ occurs $j$ times. If $j\gt0$, only all-plus or all-minus at these occurrences can match $F$. Their combined weight is $`B_j(x_i)`$. For an unused identifier the constant coefficient of its factor is one. These choices are independent across identifiers. In particular a singleton cancels, and a long run pays one weight even when split across many processing groups.

The matrices need not commute for this calculation. After suppressing the signs and identifying all flags of a given identifier with $`z_i`$, using one copy per position, the matrices become $`x_i I+z_i U`$ for the same unit shift $U$. They now commute. The sum of coefficients of all ordered words with counts $`\alpha`$ in the unsigned expansion is therefore $`D_\alpha P(x)`$, since $`U^t`$ has entry one at $`(0,t)`$ and lower powers have entry zero. For clarity, use a **single** flag $`y_{ji}`$ in this unsigned expansion and then replace it by $`y^+_{ji}+y^-_{ji}`$. Directly identifying two signed flags would give zero in characteristic two. This proves that the matching sum is (3), including when different words cancel only after commutation. The output-degree hypothesis is used in (4), never to bound the degree of a gate or of a noncommutative expansion.

## Charging the matching sum

Take the canonical multilinear representative of $AB$ **in flags alone**. Its homogeneous part of flag degree $t$ consists exactly of the matches, because two supports of size $t$ have union size $t$ if and only if they are equal. Substitute one for every flag after taking that part. Equivalently substitute a common indeterminate for the flags in the representative and extract its coefficient of degree $t$, at a cost factor of $`(t+1)^2`$. The first extraction defining $B$ prevents strict subsets from also giving unions of size $t$. In characteristic two one may even use $F$ directly. For any strict subset, at least one position has a free tag in $A$ whose two equal contributions cancel. This shortcut fails in odd characteristic already for a single shift, since the empty subset contributes twice.

Use the [multilinear-DAG extension of the marked product bound](https://github.com/amcnamara/research-complexity/blob/eee1f1a19408dcef5b491e0586e311188670bed7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/upper.md#how-much-read-once-syntax-does-the-upper-bound-need). Here is why it applies to a specified set of flags. Mark only flag inputs in the mixed derivatives of the two factors. At an unmarked coefficient leaf use the original value, and at that leaf with nonempty marks give zero. The identity on pairs of monomials is bilinear over $K[x]$. Path weights and the table entries are circuits in $x$ and flags, of the same costs as in that proof. At the contraction step substitute those entries into a **formal polynomial identity over the field**. There is no assumption of a graph theorem over a ring or of free computation of coefficients.

**EXT-UP · EXTERNAL-PREPRINT.** The premise used by that bound is the graph case of [Zhou, arXiv:2611.38525v3, Theorem 6.32, Definitions 2.16 and 3.26](https://arxiv.org/pdf/2611.38525v3#page=128). At fixed graph order $r$ and maximum degree $D$, the limsup of log size divided by edge label bit width is at most $`O(Dr/\sqrt{\log r})`$ for the independent-table graph polynomial over the field. One takes the width limit separately for each fixed graph. The cited product proof uses finitely many formats for any one choice of $r$.

For $h\le N$ the matching cost at $t$ is therefore $`(N+s+2)^{o(t)}`$ as $t$ grows, since the preparatory sizes are polynomial in this base and $`t\le2h`$. For fixed $t$ a polynomial bound follows by direct flag subset enumeration. Taking the maximum over $`t\le2h`$ and summing gives (1). If $h\gt N$ bypass the marks and compute $L(P)$ by ordinary multilinear interpolation at all $`2^N`$ cube points, in $`O((s+N+1)2^N)`$ gates. This too is $`(N+s+2)^{o(h)}`$ uniformly, since $`N/\log(N+2)=o(h)`$ when $N\le h$. For $h=0$ take $Q=P$.

The discussion is exact throughout. The formula case of Goldman's Theorem 5.1 has a different resource requirement. This argument makes unrestricted use of shared gates.

## Reproduction

[Truncation.lean](Truncation.lean) proves the monomial identity (2) with the product over all identifiers and the truncation (4), over any commutative ring. Instantiate it in the polynomial ring to keep formal equality. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The formalization does not cover the representation or size arguments.

Run `python3 -B correction.py` in this directory. [The script](correction.py) tests 1,836 marked layers and 75 complete prefixes per field for characteristics two, three and five. It checks 14 layers per field against the explicit two-tag flag product, including a commutator and degree cancellation at the output, and tests a power of 128, equal operands, a single-slot support of size four and the strict-subset shortcut. These checks are finite controls.
