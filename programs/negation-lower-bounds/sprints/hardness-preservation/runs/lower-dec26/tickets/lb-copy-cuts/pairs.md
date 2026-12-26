# Allowing either orientation of a satisfied pair

The [one-site obstruction](probes.md) uses a cost assessed on the whole site cube. The geometric proof has another option. It can pay just for groups lost while making the actual cut vector constant. This stronger test also has a [linear counterexample](cells.md).

## A smaller cost that still works for the matching identity

Use the same paths, choice of a representative word per path system and notation as in [the probe test](probes.md#same-experiment-and-costs). Keep this assignment of words even when different systems use the same word. Keep the original $q$ and $`e_B`$ over all those controls and **all independent cut bits**. Define $`r_{\pm}`$ as follows.

1. Take any one system, its prescribed $u$ and **any** assignment to all sites other than its endpoints. These sites stay fixed. Each of the $m$ endpoint pairs is a group.
2. Choose as few groups as possible to fix to $`01,10`$ or $`11`$, individually, so that **all actual cut signals are constant together** on the full cube of all remaining endpoints, including the rejecting inputs. The vector can depend on this choice.
3. Maximize this minimum over the choices in step 1.

Fixing all groups works. Also $`r_{\pm}\le r`$. At the top of the endpoint cube, take an original positive certificate. Fix both members of each touched group high. The other sites needed by that certificate stay high already. The option to pin low as well as high can make the new cost much smaller.

**Claim for an implementation of the full matching identity.** On any sequence with $`q=o(hJ)`$,

```math
m-r_{\pm}-e_B\le O_\delta(m/J).
\qquad (8)
```

In particular [the joint lower bound (13)](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/joint.md) continues to hold with $`r_{\pm}`$ in place of $r$. Otherwise on a subsequence both nonnegative terms there would tend to zero, contradicting (8).

### Proof

Use exactly the [rank restriction](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/ranks.md), [candidate location argument](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sections.md#retain-a-common-set-of-candidate-locations) and [sparse walk estimate](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md#proof) of the joint bound. We recall the needed uniformity. The restriction on the common computation of all remaining slot sections retains at least $`M/p`$ sites with $`p=2^{2+\lceil 8q/M\rceil}=D_0^{o(1)}`$. Simultaneously for every $`u\in U`$ and independent cut vector, each slot becomes a constant or an individual site. Omit the $`e_B`$ exceptional functions and mark all possible free wire origins of the rest before choosing a system. The loss of eligible sites is at most $`3h/B+O(Bh^{5/8})=o(M/p)`$. The walk argument gives $`\Omega_\delta(h/(p^2 J))\gg m`$ disjoint paths of the permitted lengths with eligible endpoints whose opposite candidate locations are at distance $`\Omega(D_0)`$. Choose $m$ and take their prescribed word.

Keep all existing site pins and set any remaining nonendpoints low. Use step 2. It is legal to choose the orientations **after** the paths and these other pins. Each paid group satisfies its factor permanently. The new cut vector is one of those used when counting sections and marking locations. On the free cube with this vector held independent, topological substitution recovers all actual outputs. Each omitted function is now constant or reads one site, so fix both members of any further group it reads high. This cannot undo constancy of the actual cut. At least $`m-r_{\pm}-e_B`$ groups remain.

If $n$ groups remain and $`n\gt0`$, their entire cube still computes exactly the conjunction of their disjunctions. Every surviving occurrence lies among the earlier candidates. The [wire distance bound](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md) gives

```math
D_0\le O_\delta\!\left((h/n)\log_2^2(2+h/n)\right).
```

If $`n\ge hJ^2/D_0`$ the logarithm is $`O(J)`$, whence $`n=O_\delta(hJ^2/D_0)`$. Below that threshold the same conclusion is automatic. This proves (8). These geometric inputs have the same proof status as in [the prior joint test](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/joint.md). The counterexamples here use no geometric lower bound.

## What the change buys

After fixing ordinary controls, each actual cut signal in a topological ordering may be a conjunction or disjunction of arbitrarily many sites with constants, once earlier cut values have been fixed. Each such stage costs at most one further group. A nonconstant conjunction has a still free factor that can be set low with its mate high. A nonconstant disjunction can be set high. Earlier cut values stay fixed on every subcube. In this way $`o(m)`$ stages permit $`r_{\pm}=o(m)`$, even if no small certificate exists at the all-high word.

More generally at a stage of width $w$, the following two forms each cost at most $w$ further groups.

* A nonconstant positive DNF with term size at most $w$. Force one surviving term high.
* A nonconstant positive CNF with clause size at most $w$ having a surviving clause containing no two mates among the remaining groups. Falsify the clause by setting its sites low and their mates high. Constants in it have already been simplified away.

This gives a sufficient condition by summing the costs along the chosen restrictions. The mate condition is substantial. For the AND of the $m$ requested pair disjunctions itself, every legal pin leaves exactly the product on the remaining cube. Making that one signal constant costs all $m$ groups.

### Comparison with the earlier examples

* In [the combined mask and routing map](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/joint.md#a-joint-adverse-test), choose the unused selector guards low with their alternatives high in every experiment. Cut the bounded number of aggregate OR masks. These already have $`r=O(1)`$. The remaining sections are constant or one fixed site per slot, giving $`q=e_B=0`$. Both tests exclude this map.
* For (2) of [the one-site construction](probes.md), cut the $a$ conjunctions $`H_l`$. The remaining outputs are $`v_l\land z_j`$ and constants, again with $`q=e_B=0`$ for independent cut bits. The original cost cannot be small by (7), but $`r_{\pm}\le a`$ on **every** realization by the one-group argument. Equation (8) therefore excludes this map even if one ignores its explicit incorrect answer.
* The [next example](cells.md) couples the clauses to whole pairs. It passes even the smaller cost test on every realization, so the improvement does not suffice for a size-only proof.
