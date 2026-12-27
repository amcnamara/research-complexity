# A finite test equivalent to the uniform square-root estimate

SYNTH · candidate reduction for [family](../../../../../../OBLIGATIONS.md). Here the mixed count convention matters. Use [the specified split and price](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#threshold-for-a-common-regional-side) including permission for **separate pure raw clauses** within the price. This note concerns the uniform question over the specified strip of weights. It gives an equivalent finite inequality with no prescribed lengths, asymptotic ranges or plants. It also identifies what more is needed to turn a violation into a failure at the smaller list threshold.

## Finite inputs

Take any finite number of bits in any finite partition, and let $Z$ be the independent law of bias $`\sigma\in[1/32,1/16]`$. There are $`j\ge1`$ clauses, each a regional predicate and a signed disjunction outside that region, joined by OR. A full choice $v$ of sides determines the set $`C_v`$ on which all its chosen sides hold. Let $Q$ be **any** law supported on the passing inputs, let $`D=D_{\mathrm{KL}}(Q\Vert Z)`$ and put
```math
 H=\min_\lambda\mathbb E_Q[-\log_2 z(X)],\qquad
 z(x)=\sum_{v:x\in C_v}\lambda_v. \qquad (27)
```
The minimum ranges over probability distributions on full choices. Uniform choices give $`H\le j`$. A minimizer exists by compactness with lower semicontinuity and has $`z(x)\gt0`$ throughout the support. This is graph entropy for the [compatibility graph](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/compatibility.md#one-entry-and-one-independent-set) by the [vertex-packing formula, Csiszár, Körner, Lovász, Marton and Simonyi, Lemma 8](https://www.renyi.hu/~simonyi/csklms.pdf#page=11). The arguments below use (27) directly. At an optimum, perturbing toward a point mass at each $v$ gives
```math
 \sum_{x\in C_v\cap\mathrm{supp}(Q)} Q(x)/z(x)\le1 . \qquad (28)
```
Indeed the right derivative of the objective times $`\ln 2`$ is one minus this sum.

**Equivalence.** A constant in the uniform $`O_A(\sqrt{NL})`$ upper bound of the ticket exists if and only if the following inequality holds for an absolute constant $K$ over the finite inputs above.
```math
 H^2\le K j D . \qquad (29)
```
For necessity it is enough to assume the uniform statement for a single $`A\ge1`$. For sufficiency (29) gives the result for every fixed $A$. The argument below does not establish (29).

## From finite inputs to lists

Assume (29). Work on the mixed clauses, for the moment with independent bits of bias $`\sigma=p/m`$. Take any remaining set of mixed passers of product probability at least $`2^{-D_0}`$, where $`D_0=\lceil(4A+12)L\rceil`$. Condition the product law on that set. Then $`D\le D_0`$ and $`H\le\sqrt{KND_0}`$. By Jensen some choice covers at least a $`2^{-H}`$ fraction of the remainder. Remove it and repeat. At most $`\lceil(D_0+1)2^{\sqrt{KND_0}}\rceil`$ choices leave less than $`2^{-D_0}`$ mass. Zero mixed clauses need one choice.

To apply [the report comparison (1)](law.md), note that on all $m$ positions the second moment of the product likelihood ratio of $`\beta`$ against $`\sigma`$ is
```math
 \left(1+\frac{(\beta-\sigma)^2}{\sigma(1-\sigma)}\right)^m=\exp(O(1)),
```
because $`|\beta-\sigma|=O(k/m)`$. Use Cauchy–Schwarz and then (1). This leaves $`o(n^{-A})`$ actual mass missed. Include all pure raw clauses in every entry, and require pure regional conditions on passers as usual. The original price applies to the term. The list is fixed before the winner draw and used only as a proof object.

## From finite obstructions to the assigned winner law

Fix one finite template with $`D\gt0`$ and $`H\gt0`$. For $`D\ge j/32`$, (29) follows from $`H\le j`$ with constant 32. If $`D=0`$ the product passes surely. In each clause its two failures are independent, so at least one side always passes and $`H=0`$. Thus suppose $`0\lt D\lt j/32`$.

**A fixed block.** Choose $`0\lt\epsilon\le\min(D,H)/32`$, and let $a$ be a sufficiently large **fixed** integer. Take $a$ independent copies of $Q$. Retain words in its support satisfying
```math
 \left|\sum_{i=1}^a \log_2(Q(x_i)/Z(x_i))-aD\right|\le a\epsilon,
 \qquad
 \sum_{i=1}^a -\log_2 z(x_i)\ge a(H-\epsilon).
```
Call this set $T$. By the weak law it has $`Q^a`$-mass at least $`1/2`$. Also take $`1/a\le\epsilon`$. For every word of choices $`v_1,\ldots,v_a`$,
```math
 Z^a(T)\ge 2^{-a(D+2\epsilon)},\qquad
 Z^a\!\left(T\cap\prod_{i=1}^a C_{v_i}\right)
 \le 2^{-a(D+H-2\epsilon)} . \qquad (30)
```
For the upper estimate the likelihood test costs $`2^{-a(D-\epsilon)}`$. On the retained words $`\prod_i z(x_i)\le2^{-a(H-\epsilon)}`$. Divide by this product and sum the product weights in (28).

**Price and region count.** At each sufficiently large length choose an allowed integer $p$ with $`p/m=\sigma+o(1)`$. Make
```math
 r=a\left\lfloor L/(8Da)\right\rfloor,\qquad N=rj
```
copies in $`r/a`$ independent-coordinate blocks, each with its own guard $T$. Then $`L\le N\le L\ell^{3/2}`$ eventually. Map each template region into a different large prescribed region, using the same region assignment across copies but distinct positions. For this fixed template the number of regions needed is constant and the number of positions per region is $`O(L)`$. There are enough regions of size $`\Theta(L^2/\ell^2)`$ by averaging and the cap on individual sizes. All local truth tables are fixed finite objects. Even in the [scalar residue implementation](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) one can assign powers of two to the local positions of a copy and list the accepted sums, since the fixed table eventually fits the modulus. Each guard can be implemented by pure signed clauses forbidding its nonmembers one word at a time. This may be very large as a function of the template. It is **constant in the length**, charged in full per block, giving total price $`m^{O(1)}`$ with position names, tables and the prescribed partition included. Guards add no mixed clauses.

**Lower density uses a different direction of comparison.** Randomly inject within the chosen regions. Except on mass $`2^{-\omega(L)}`$ of winners, each of these regions has proportion of ones within $`1/\ell`$ of $`p/m`$ by the [regional estimate](cuts.md). On any such winner, every prescribed word on the copied positions has probability between $`2^{-o(L)}`$ and $`2^{o(L)}`$ times its reference probability, uniformly. In fact there are only $`O(L)`$ positions in all, and after any history each next conditional bit probability has relative error $`o(1)`$ for either value. Average (30) and fix injections giving term density at least
```math
 (1-2^{-\omega(L)})2^{-r(D+2\epsilon)-o(L)}\ge n^{-A}.
```

**Upper coverage at the same injections.** For an arbitrary identifier take its entire implication set on the weight slice. In each copy the mixed indices in it have true raw parts, and all other mixed indices must have true predicates. In every covered passing word all guards hold. Thus this entry is bounded by one full choice per copy in (30). This includes any effect of the pure clauses on implication. For a list of $M$ such entries, the product reference probability of the union of these necessary tests is at most $`M2^{-r(D+H-2\epsilon)}`$.

All observed positions together now have size $`O(L)`$. Use the [small-set version of (17)](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#price-of-moving-to-the-planted-law) with multiplier $`2^{o(L)}`$ and exceptional mass $`2^{-\omega(L)}`$ for this union, with the $`o(1)`$ change in bias absorbed. The square root in (1) would unnecessarily weaken this part. Divide by the density bound to get
```math
 \log_2 M(F)\ge r(H-4\epsilon)-o(L),\qquad
 \liminf_{n\to\infty}\frac{\log_2 M(F)}{\sqrt{NL}}
 \ge \frac{H}{4\sqrt{jD}} . \qquad (31)
```
Therefore the assumed uniform constant implies a constant in (29). This proves the equivalence. It is enough to use sequences with the stated limiting bias for this direction. If only one fixed bias sequence is of interest, necessity tests only its attainable limits.

## A finite optimization without any choice of accepting law

Another equivalent version of (29) is the following test, useful for searching for a separating example. For every nonnegative vector $`u(x)`$ on the finite passing set with $`\sum_{x\in C_v}u(x)\le1`$ for each choice $v$, require for $`0\lt s\lt1`$
```math
 \log_2 \sum_x Z(x)^{1-s}u(x)^s
 \le K'\frac{j s^2}{1-s}. \qquad (32)
```
Omit the zero vector. To prove this, the entropy variational formula gives the left side as the maximum over laws $Q$ on the support of $u$ of
```math
 s\sum_x Q(x)\log_2(u(x)/Q(x))-(1-s)D.
```
Indeed the deficit from the maximum is the relative entropy from the normalized summands. For every feasible $u$, Jensen and $`\sum_x u(x)z(x)\le1`$ bound the first average by $H$. Equality for a given $Q$ is obtained at $`u(x)=Q(x)/z(x)`$ on its support by (28), zero elsewhere. Thus maximizing also over $u$ gives the supremum of $`sH-(1-s)D`$. Completing the square gives $`K'=K/4`$ from (29). Conversely divide by $s$ and optimize over $`s/(1-s)\gt0`$ to recover (29) with $`K=4K'`$.

## What this says about the smaller threshold

If (29) holds, the desired $`N=o((c\nu)^2/L)`$ implication follows immediately. If the implication fails there cannot be a uniform constant in (29). A divergent ratio in (31) would require a **sequence** of finite templates. With each template fixed and length freely tending to infinity, (31) only gives order $L$, which is $`o(c\nu)`$. To witness failure at the smaller threshold by this particular construction one would need the estimates and price above at growing template sizes with $`j/D=o((c\nu/L)^2)`$ while $`H/D=\Omega(c\nu/L)`$. The freedom to take length arbitrarily large for each fixed template does not itself ensure these simultaneous scales.
