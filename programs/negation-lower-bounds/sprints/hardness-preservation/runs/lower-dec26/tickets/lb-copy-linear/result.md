# Linear preprocessing must change many site functions as controls vary

**Candidate for [copies](../../../../../../OBLIGATIONS.md).** A linear number of positive gates cannot restore constant density if each gate selects only a bounded number of different site functions on average, even on a favorable family of sparse regional tests. A stronger exclusion allows cutting shared signals whose values can be secured by pinning a small number of sites high. **The unrestricted linear-gate question remains open.**

## Problem and unconditional cost

Fix $`0\lt\delta\lt1`$, $`b=\lfloor\log_2 h\rfloor`$ and $`t=\lfloor\delta h/b\rfloor`$. Use the [same three-slot matching sequence](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) and require

```math
F_h(P(x_1,\ldots,x_t))=\bigwedge_{i=1}^t F_b(x_i)
```

on all simultaneous $`3b`$-bit words. The single positive DAG $P$ supplies all $`3h`$ slots with constants, wires and binary AND and OR gates. Charge each gate once, allowing unrestricted depth, fan-out and sharing. No ordering or sparsity of high flags is promised.

Use the previously designated site bits $z$, one per logical grid point, with $`M=\Theta_\delta(h)`$ sites. All other input bits are the controls $u$. A **section** is the Boolean function of $z$ left at a signal after fixing $u$. Let $`d_g`$ count distinct nonconstant sections at gate $g$. A shared gate is counted once in the sum.

**Necessary for every implementation**, by [the gate charge](cuts.md#an-unconditional-charge-on-gate-sections) and [the sparse strengthening](sparse.md),

```math
\sum_g d_g=\Omega_\delta(h\log_2\log_2 b).
```

This still holds counting only sections on **one** realization of each of the path systems in (11), however the realizations are chosen. One can change just $`O(h(\log\log b)^4/\log b)=o(h)`$ controls per experiment from a common baseline. In particular, a DAG with at most $d$ nonconstant sections per gate there needs $`\Omega_\delta(h\log\log b/d)`$ ordinary gates. The factor $`\log\log b`$ is of order $`\log\log\log h`$ here.

## A stronger test with shared signals

[The combined criterion](joint.md) allows an arbitrary cut inside the DAG. Write $`J=\log_2\log_2 b`$, $`m=\lfloor hJ^3/\log_2 b\rfloor`$ and $`B=\lceil(\log_2 b)^2\rceil`$. Choose the same sparse experiments throughout.

* Let $q$ count a common binary positive circuit on the sites containing all nonconstant remaining slot sections with independent bits substituted for cut signals.
* Let $r$ bound the number of high sites needed to keep all actual cut values unchanged when other sites are lowered. Charge the union only once.
* Let $`e_B`$ count distinct remaining slot functions with more than $B$ nonconstant sections, regardless of how many times a function feeds a slot.

Then $`q/(hJ)+(r+e_B)/m=\Omega_\delta(1)`$. In particular it is impossible to have $`q=O(h)`$ and $`r+e_B=o(m)`$ together. [The version over all controls](cuts.md#removing-shared-signals-at-the-cost-of-positive-certificates) also gives a lower tail bound $`\Omega(h/\log B)`$ for a range of alternative counts with $`q=O(h)`$. These charges allow many signals depending on every site. The [comparison with earlier support tests](comparison.md) gives a strict example.

## What supplies the obstruction

1. [Record a comparison at each gate](ranks.md) in a joint computation of the sections on $z$. On a suitable rank assignment few input indices participate in comparisons between distinct sources of equal rank. At one threshold many sites remain independently free while every computed signal becomes constant or one unchanged site.
2. [List candidate locations](sections.md) for the resulting wires **before** choosing any experiments. The earlier physical partition and expansion of the logical grids force many disjoint regions with distant opposite choices. A slot may transmit different sites in different experiments.
3. Select one simultaneous experiment. Read actual cut values with all chosen names high. Pin the groups needed to keep those values. Each output with too many alternatives can now cost at most one further group by pinning both its names high. Apply [the unrestricted wire distance theorem](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md) to the groups still free. The arithmetic in [the sparse proof](sparse.md#proof) contradicts their distances.

## Why ordinary gate count remains open

[Control masks](masks.md) give $`2^{\Omega_\delta(h(\log\log b)^4/\log b)}`$ sections per signal for a linear number of outputs on every such family of realizations, using only linearly many gates. [The layered example](routing.md) instead has only constants and wires after fixing controls. It simultaneously routes distinct sites outside short preassigned lists, even after any common restriction retaining a fixed fraction of sites. Its lower bound on certificate cost plus the number of functions with many alternatives survives arbitrary positive redesign. The examples are maps to slots and supply no dense realization of the matching identity. [The joint test](joint.md#a-joint-adverse-test) excludes the combined example by choosing favorable settings and a cheap cut at the same time.

The next decision is whether the physical matching identity itself forces a favorable choice of controls and cut with both charges small. The size-only arguments here have no such implication. There is no change to the NOT budgets of HC or K3.

[Verification](verification.md) records seven Lean results, the tied-source and nested-cut enumeration and the simultaneous routing checks. These are author checks of supporting steps. Independent review of the rank restriction, the use of actual cut values in (13) and the geometric transfer is pending. [Source comparisons](comparison.md#external-comparisons) leave priority open.
