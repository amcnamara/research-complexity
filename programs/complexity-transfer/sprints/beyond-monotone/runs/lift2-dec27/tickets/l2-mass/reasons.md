# Allowing other explanations for a rejection

A cheap AND can have exponentially many nonzero Walsh coefficients on rows. It can also fail because just one of its inputs fails. The following version of [the signed argument](spectrum.md) permits such replacements. It imposes no fixed set of physical intermediate wires, tree shape or linear form bound on the reasons.

Use the same law, $`\beta,\tau`$ as in [the spectrum proof](spectrum.md) at `fa6cfe6d425c27441b0f6c54be0c6e6d922f7906`. Fix any set $W$ of row frequencies containing zero. Let $p$ be the probability, over the support and demands, that the following finite derivation exists. A line is a Boolean function $f$ on the global raw address vector with **Fourier support contained in** $W$. It asserts that $`f=0`$.

* An initial assertion may be any consequence of the column's incidence equations at a set of at most $`v/4`$ vertices. That is, the function vanishes on every assignment meeting those equations.
* From $`f=0`$ and $`g=0`$ one may infer $`h=0`$ if $`h\le f\lor g`$ pointwise on all address assignments. This is exactly semantic implication of the conclusion by those premises. One premise suffices when the other is the zero function.
* Finish with the assertion that the constant one vanishes.

All choices of functions, steps and reuse may depend on the sampled column. Only $W$ is fixed in advance. Then

```math
p\le |W+W+W|\,\exp(-\tau\beta v/4)
\le |W|^3\,\exp(-\tau\beta v/4). \qquad (1)
```

Thus even an unlimited number of different derivations cannot achieve the target mass with a polynomial-in-$`N`$ frequency set unless $`\log N=\Omega(v)`$. This is a statement about the supplied vocabulary of characters, not an assertion that a particular circuit size bounds it.

## Proof

Suppose no frequency in $`W+W+W`$ equals an active cut whose two shores each contain at least $`v/4`$ vertices. Use the signed functional of the spectrum proof with its threshold changed to **strictly less than half**. A cut with equal sides gets value zero. On any list whose pairwise sums avoid the indicated cuts, every cut difference has a representative of size strictly less than a quarter. In a class modulo the active cut space the symmetric difference of two such representatives has size less than half, so its sign is their product. Hence the local Gram formula and null implication hold unchanged.

For an initial assertion from a set $S$, let $I$ be the indicator of satisfying its equations. For each $`a\in W`$ and $`T\subseteq S`$,

```math
\mathcal L(\chi_{a+\delta_D(T)})
=(-1)^{\sum_{w\in T}r_w}\mathcal L(\chi_a).
```

If $a$ is outside the cut space both sides vanish. Otherwise its small representative has size less than a quarter and changing it by $T$ keeps the size strictly below half. Expanding the product of the local factors $`(1+(-1)^{r_w}\chi_{\delta_D(\{w\})})/2`$ gives $`\mathcal L(fI)=\mathcal L(f)`$. Since $`fI=0`$, the functional vanishes on the initial line.

Now suppose $`\mathcal L(f)=0`$ on a Boolean line. For **each** $`a\in W+W`$ separately, use the Gram argument on $`W\cup\{a\}`$. All pairwise differences there belong to $`W+W+W`$, using $`0\in W`$. From $`f^2=f`$ conclude $`\mathcal L(f\chi_a)=0`$. By linearity this holds with $`\chi_a`$ replaced by any function supported in $`W+W`$. In particular it holds for a product of two line functions. The semantic inference obeys the Boolean identity

```math
h=hf+hg-hfg .
```

The three terms have zero functional by the preceding observation for the two premises. This inductively contradicts $`\mathcal L(1)=1`$. Every possible derivation therefore requires one of the fixed triple sums to contain at least $`\beta v/4`$ active edges and no inactive edge. Apply the containment estimate once per sum, proving (1). The distinction between a single extra frequency at a time and all pairwise sums at once saves a fourth factor.

## Use for monotone tests

When a test accepts all rows and rejects a given column, one derivation takes the actual row function at each zero wire. A zero port is justified at one vertex. A zero AND uses one zero child, a zero OR uses both. The output function is identically one. The two-operand estimate in the spectrum proof is stronger for this fixed choice.

Alternatively, along a zero trace carry any stronger assertion that also implies the gate vanishes. At a chain of ANDs one may simply carry a single failed input until a merge calls for another assertion. Allowing arbitrary valid implications can avoid high Fourier cost at a particular gate. The bound here still applies to the union of the frequencies of **all** such reasons actually used, even if they differ from column to column and at different uses of a shared gate. If a menu of reasons per gate has polynomially bounded total Fourier support, it is subject to (1). There is no proof that every small monotone test admits such a menu.
