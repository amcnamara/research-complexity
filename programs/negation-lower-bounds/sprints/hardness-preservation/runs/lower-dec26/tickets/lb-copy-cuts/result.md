# Linear gate count alone cannot force a cheap cut

**Candidate obstruction for [copies](../../../../../../OBLIGATIONS.md).** The [simultaneous test (13)](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/joint.md) admits a linear-size positive map to the actual physical slots for **every** admissible realization and cut. This rules out the proposed size-only implication. It leaves the existence of a linear-size implementation of the **full matching identity** open.

## Exact question

Use the [same graphs](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots), $`b=\lfloor\log_2 h\rfloor`$, $`t=\lfloor\delta h/b\rfloor`$ and fixed $`0\lt\delta\lt1`$. A solution must have

```math
F_h(P(x_1,\ldots,x_t))=\bigwedge_{i=1}^t F_b(x_i)
```

on the simultaneous product of the $t$ full $`3b`$-bit cubes. The map $P$ is one nonuniform binary AND and OR DAG to $`3h`$ slots with unrestricted depth, free wires, constants and fan-out. Each shared gate costs one.

Use $`D_0=\log_2 b`$, $`J=\log_2 D_0`$, $`m=\lfloor hJ^3/D_0\rfloor`$ and $`B=\lceil D_0^2\rceil`$. In [the sparse family](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md) choose one realization per system of $m$ short disjoint logical paths. Each word of the other flags must give the logical product of endpoint disjunctions on **all** designated site bits. A section is a function of the sites after fixing these other flags and, after a cut, every independent replacement bit. The joint test requires

```math
\frac{q}{hJ}+\frac{r+e_B}{m}=\Omega_\delta(1).
```

Here $q$ counts a common circuit producing all nonconstant remaining slot sections. The original $r$ pays for high sites certifying all actual cut values against lowering. The count $`e_B`$ charges distinct remaining slot functions with more than $B$ nonconstant sections. To exclude linear size this way, it would suffice to find **one** realization and cut per linear DAG making both terms small.

## What fails and what survives

1. **The original question.** [One-site probes, (2)–(7)](probes.md) give a linear map satisfying $`\liminf (r+e_B)/m\ge1`$ under every realization, positive redesign of the map and cut. For each ordinary control word, hold the actual cut values read with all sites high. Lowering individual sites still reads every control column outside a single shared certificate. Too few sections cannot encode all the control words. Lowering a tag gives an explicit mismatch with the desired identity.
2. **Sharper cost.** [Satisfied-pair pins, (8)](pairs.md) charge only the number of pairs that must be fixed in satisfying orientations to freeze the cut. This excludes the first example. [Four-site cells, (9)](cells.md) pass even this test on every realization. They agree with the logical product on the entire active endpoint cube with the other sites low for each of $`2^m`$ path systems. Raising one unused site breaks the full identity.
3. **Sharper choice of tests.** [Avoiding sparse endpoint pairs, (15)](avoid.md) excludes the fixed cells. It also excludes shared CNFs when the pairs inside clauses are sparse, the sum of widths is small and the remaining circuit is cheap. [Guarded paths, (17)](guards.md) give one linear map passing even this refinement for every permitted exclusion. The ordinary controls it uses are concentrated in a vanishing fraction of the copies.

The [prior combined mask and routing example](pairs.md#comparison-with-the-earlier-examples) already fails the original joint test. The new examples still fail the full matching requirement. [Keeping an arbitrary positive fraction of whole copies](comparison.md#a-restriction-across-copies) provides a further test against concentration. The next question is whether one can always find a cheap restriction and cut after that choice for a map satisfying the identity. No lower budget for K3 or native HC changes.

[Five Lean results and exhaustive truth tables](verification.md) cover finite steps. A [fixed-wiring check](guards.md#finite-routing-check) tests the path construction. [Review and source notes](comparison.md#source-and-review-distinctions) distinguish the reviewed parent rank lemma from the new hand proofs. Independent review of the new results and literature priority remain open.
