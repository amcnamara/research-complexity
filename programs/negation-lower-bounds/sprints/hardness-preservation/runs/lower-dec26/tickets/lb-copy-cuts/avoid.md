# Avoiding a sparse list of pairs before the cut test

The [second example](cells.md) makes the uniform certificate charge large by testing specific pairs together. A solution to the matching identity also has to handle path systems that avoid a prescribed set of pairs. Here is a sufficient condition for the proof to go through with this change. It excludes both examples and a class of shared computations.

## Choice of tests

Fix any undirected graph $E$ on the $M$ sites with

```math
|E|=O_\delta(hD_0^6).
\qquad (14)
```

Keep only systems in [the sparse experiment](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md) in which the two endpoints of **each individual path** are nonadjacent in $E$. Other pairs of sites in the system may be adjacent in $E$. A path may even traverse forbidden edges. Choose one realization of each retained system, giving $`U_E`$. Use the same $`m,B,D_0,J`$ and the same sufficiently large fixed $`C_0`$ as there.

For an arbitrary cut let $`q_E,e_E`$ be the original $`q,e_B`$ restricted to $`U_E`$, with all independent cut bits, all sites and all physical slots as before. Let $`r_E`$ be the [satisfied-pair cost](pairs.md) maximized only over retained systems and arbitrary nonendpoint settings.

**Necessary for the full physical identity.** For every such choice with $`q_E=o(hJ)`$,

```math
m-r_E-e_E\le O_\delta(m/J).
\qquad (15)
```

This strengthens the earlier test by changing its domain. A choice on this smaller family does not qualify as a realization of **all** the systems in (13) of the parent.

## Walk estimate

We verify the one additional condition needed in [the proof of (8)](pairs.md#proof). Apply the common rank restriction to the computation counted in $`q_E`$ and form candidate locations only over the retained controls and all independent cut bits. With $`p=2^{2+\lceil8q_E/M\rceil}=D_0^{o(1)}`$, at least $`t/(4p)`$ copies have at least $`n/(4p)`$ eligible sites each, where $`n=M/t=\Theta(b)`$. This uses the [same eligibility loss](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sections.md#retain-a-common-set-of-candidate-locations). The argument works even if some sites have no candidate locations.

At least $`t/(8p)`$ such copies have at most $`8p|E|/t=O_\delta(pnD_0^6)`$ internal forbidden pairs. Indeed fewer than $`t/(8p)`$ copies can exceed that threshold when $`|E|\gt0`$, and none when it vanishes. Retain these good copies. No degree hypothesis is needed.

In each, perform [the same sequence of walks](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sections.md#find-distant-pairs-before-specifying-the-controls). At a step after deleting at most $`\alpha n/(1024p)`$ previously visited sites, the pruned graph has $`N\ge7n/8`$ vertices. Its symmetric transition matrix $W$ has mean-zero norm at most the original $`\rho\lt1`$. For $`k=\lceil C_0J\rceil`$,

```math
(W^k)_{ij}\le 1/N+\rho^k,\qquad \rho^k\le D_0^{-8}.
```

For the first bound center the two coordinate vectors at their mean and use their Euclidean norms at most one. From a uniform start the probability of a forbidden endpoint pair is at most

```math
\frac{2|E_{\mathrm{copy}}|}{N}\big(1/N+\rho^k\big)
=O_\delta\!\left(\frac{pD_0^6}{n}+\frac{p}{D_0^2}\right)
=o(1/p^2).
\qquad (16)
```

Here $`E_{\mathrm{copy}}`$ counts edges in the whole copy, including those subsequently pruned. The last step uses $`p^3=D_0^{o(1)}`$ and $`n=\Theta(2^{D_0})`$.

Before this exclusion, [the physical partition estimate (4)](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sections.md#find-distant-pairs-before-specifying-the-controls) gives probability at least $`1/(128p^2)`$ of eligible endpoints and at most $`1/(384p^2)`$ of an eligible close pair. Coincidence costs at most $`1/N+\rho^k=o(1/p^2)`$. Hence a distinct distant allowed pair exists at every step. Erasing loops preserves its endpoints. Deleting all visited sites, each successful walk costs at most $`k+1`$ sites. The retained copies supply $`\Omega_\delta(h/(p^2J))\gg m`$ disjoint paths. This also proves nonemptiness of the allowed systems independently of the identity by using empty location lists and zero section cost.

Select $m$ of the paths, take the already prescribed word for that system and apply the pin and distance argument of (8). There is no need to avoid edges of $E$ between different groups. This proves (15) under the same prior rank and geometric premises.

## Shared CNFs and DNFs under controls

For one realization and cut, suppose that at each stage in topological order, with ordinary controls and earlier cut bits fixed, the signal can be expressed on the sites as a positive DNF or CNF of width at most $`w_j`$. The forms and their terms may depend on these fixed values. Require for the CNFs that every pair of different sites in any one clause belongs to **one fixed** $E$ as in (14), across the choices used. It suffices to check this on the retained control words and all earlier bit settings. One may also include arbitrary pure conjunctions and disjunctions at width one. Neither the number of terms nor the sharing of signals needs a bound.

If $`\sum_j w_j=o(m)`$ then $`r_E=o(m)`$. Indeed, proceed in order, carrying earlier actual values by the pins already made. For a surviving CNF clause after constant simplification no two remaining mates can occur, by the definition of the retained systems. The [orientation argument](pairs.md#what-the-change-buys) makes this signal constant at cost at most $`w_j`$ groups. The same cost works for DNF by setting a surviving term high. Induct on the cut order. Thus $`q_E=o(hJ)`$ together with $`e_E=o(m)`$ is impossible for this class of implementations of the identity.

For the cell construction cut the $a$ aggregates and the extra conjunction feeding $`Y_0`$. In (11) each row is a CNF of width at most four once the controls are fixed. The extra conjunction has the same property. Take all six pairs in each cell as $E$. Its size is $`6m`$. Then $`r_E\le 4(a+1)=o(m)`$, and $`q_E=e_E=0`$ since only an independent OR bit and one fixed tag feed each displayed output. This violates (15). The witnessing subfamily for (9) used a forbidden pair in **every** path, so the two conclusions are consistent.

More simply, one may fix all flags high in the $`o(t)`$ whole copies hosting those cells. The full matching identity would still have to hold on the remaining copies. The cell map becomes constant high. The pair argument also works when the possible clauses are spread through **every** copy. It counts pairs inside clauses, even when a single aggregate depends on all sites. Arbitrary linear positive DAGs need not come equipped with cut stages or sparse clause representations of this kind. That is the next missing implication.
