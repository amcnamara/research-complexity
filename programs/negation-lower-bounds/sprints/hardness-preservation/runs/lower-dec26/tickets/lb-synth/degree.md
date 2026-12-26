# Dependence on size and on the excluded polynomial

The [published endpoint used in the comparison](bound.md) hides the dependence on the polynomial degree. This note extracts a bound simultaneous in the NOT count and size **from the finite ingredients of its proof**. The Lean check reaches the integer form of (2), including the choice of a variable block length in the published packing. This is a deduction from Artsemyeu's construction. Priority for the deduction is open.

**Result.** There are absolute constants $`c\ge1`$ and $`\ell_0\ge64`$. Take a graph on $v$ vertices with $`N=\binom v2`$ independent edges. Set

```math
p=\lfloor\log v\rfloor,\qquad
u=\left\lfloor\frac{p}{5(2+\lceil\log p\rceil)}\right\rfloor,\qquad
\ell=\min\left(2^u,\left\lfloor\frac{N}{13824\cdot 2^q}\right\rfloor\right).
```

For $`p\ge1`$ and $`\ell\ge\ell_0`$, every free-constant circuit of size $s$ with at most $q$ NOTs for either half threshold satisfies

```math
\log(s+1)\gt\lfloor\ell/c\rfloor-6\log N-43 . \qquad (2)
```

The same holds for any output projecting to this graph problem by variables and constants, in particular K3 with $`v=w`$ and $`N=Q`$. It even holds at pointwise success $`2/3`$ with the size and NOT budgets imposed on each outcome, as in [the model audit](bound.md#exact-import-and-its-loss). The constants are existential and are independent of the size, circuit, budget and graph order.

At the [selected budget](bound.md) $`q=B(n)-h(n)`$ we have $`2^{h(n)}=\Theta(\log\log n)`$, $`2^{t(n)}=\Theta(\log n)`$ and $`N=\Theta(n)`$. Since $`u=\Theta(\log N/\log\log N)`$, the cap $`2^u`$ exceeds every fixed power of $`\log n`$ eventually. Thus $`\ell=\Theta(\log n\log\log n)`$, giving **size at least** $`n^{\Omega(\log\log n)}`$ on both targets. The exponent grows even though a different redesign is allowed at each length. At $`q=B(n)-O(1)`$ this calculation only has $`\ell=O(\log n)`$, so (2) cannot exclude all polynomials there.

## What is used from the formal source

All file references are to [CF at the audited revision](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean). We use its existing packing theorem as a black box. No change to its panels, incidence rules or mixed-clique analysis is assumed.

1. [`matchingSeed_hard` and `certificate`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L122-L178) give one seed on each sufficiently large $`\ell`$ with **no** zero-NOT test of size at most $`2^{\lfloor\ell/c\rfloor}`$. Use its linear part budget $`\ell+1`$ and alphabet bound three, as in `clique_negations`. Monotonicity and the lower bound force rejection of zero. The selected matching hosts are nonuniform.
2. For $`k=\lceil\log\ell\rceil`$ the [position count and density](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/CliqueMatchings.lean#L122-L169) in CF give $`S=(4k)^k`$ positions, $`E=2^k\le2\ell`$ colors and $J$ matchings with $`S^2\le4\ell J`$. Edge injectivity gives $`J\ell\le S^2`$. Our cap ensures $`5\log S=5k(2+\log k)\le p`$, hence $`S^5\le v`$. Also $`S\gt\ell\ge64`$.
3. Apply [`control_bounds` and `group_count`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/CliqueMatchings.lean#L295-L331) at part exponent one. The conditions in step 2 give $`12S\le v`$ and a positive group count $a$ with $`v\le24aS`$ and

```math
3aS+J(3(\ell+1)+2E+1)\le2\lfloor v/4\rfloor\le\lfloor v/2\rfloor.
```

4. The remaining target-size check is $`2\ell+(\ell+1)+2E+1\le7\ell+2\le\lfloor v/2\rfloor`$ by $`S^5\le v`$. Thus [`packs_clique`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/CliquePacking.lean#L337-L351) with CF's endpoints, colors and certificate gives an exact OR projection with $`b=a^2J`$ independent copies. Consequently

```math
N\le v^2\le576a^2S^2\le2304\ell b .
```

This argument uses finite inequalities. Substituting a growing block multiplier into the eventual statement `CliqueMatchings.parameters` would require an additional uniformity argument.

## Vote cost and strict boundary

A free-constant target circuit becomes a charged circuit for HC of size at most $`s'=s+4`$ after translation and restriction. Put

```math
R=1024(N+1)2^q,\qquad V=R(s'+q+1)+40(R+1)^3+6 .
```

By [`not_bound_of_packed`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L179-L205), if $`V\le2^{\lfloor\ell/c\rfloor}`$ then $`b\le6(2^q-1)`$. This would give

```math
N\le2304\ell b\lt13824\ell\,2^q\le N ,
```

so the vote cost strictly exceeds the seed threshold. Since $`2^q\le N`$, $`R\le2048N^2`$, $`R+1\le4096N^2`$ and $`s'+q+1\le6N(s+1)`$. Hence $`V\lt2^{43}N^6(s+1)`$, proving (2).

## An explicit choice of the loss constant

For **charged** size at most $`N^A`$ put $`d=c(A+7)`$. Take $`N\ge2^{44}`$ and suppose

```math
\ell_0\le d(r(N)+1)\le 2^u .
```

This holds eventually for each fixed natural $A$. Apply steps 1–4 at the prescribed block length $`d(r(N)+1)`$. For $`2^q\le N`$, the vote cost at size $`N^A`$ is at most $`N^{A+7}\le2^{(A+7)(r(N)+1)}`$. The vote argument rules out every integer

```math
q\le\left\lfloor\log\frac{N}{13824\,c(A+7)(r(N)+1)}\right\rfloor .
```

Since $`r(N)+1\le2^{t(N)+1}`$, this includes $`q\le B(N)-D_A-1`$ with

```math
D_A=\lceil\log(13824\,c(A+7))\rceil .
```

Free constants and K3 padding are covered by $`A=a+1`$ for ambient degree $a$ as in [the size comparison](bound.md#restricting-the-fixed-output). This explicit $`O(\log(A+2))`$ loss is sufficient. We do not claim it is necessary. The unknown seed constant and onset still prevent a numerical guarantee at any small instance.

## Verification boundary

[Degree.lean](Degree.lean) uses the same CF toolchain as [Transfer.lean](bound.md#verification-and-replay). The linked replay includes both modules. This standalone module uses Lean's `import all` to apply private lemmas of the exact CF revision. Newer internal names may differ.

* `capFits` and `covered` check that the variable block length fits, use CF's actual projection and prove the block count. They invoke the existing geometric lemmas.
* `finite` checks the strict vote implication. `uniform` applies it to CF's matching seed and both half roundings, with one constant and onset in $`\ell`$ before quantification over $v$, $q$, size and the finite coin distribution.
* `estimate` and `sizeEquation` prove the integer form of (2) for **any** sufficiently large $`\ell\le2^u`$ satisfying $`13824\ell\,2^q\le N`$. The premise charges at most $`s+4`$ gates for each outcome of the HC circuit. The conclusion is $`2^{\lfloor\ell/c\rfloor}\lt 2^{43}N^6(s+1)`$.
* `cost` and `block` check the uniform polynomial estimate and block power for the charged model. The eight printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.

Substitution of the minimum in the statement, passage to logarithms, the explicit formula for $`D_A`$ and the asymptotic consequences are hand arguments. See [the projection check](bound.md#verification-and-replay) for the extent of K3 coverage. There is no linked independent review of this deduction.

`python3 -B scales.py` from this directory checks 4,620 vote estimates, 453 degree cutoffs including the first integer outside each cutoff, and 78 scale choices with block length at least 64. The test uses hypothetical values of $c$. It supplies no seed lower bound.
