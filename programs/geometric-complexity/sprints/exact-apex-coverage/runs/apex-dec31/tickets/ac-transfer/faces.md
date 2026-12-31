# The extra label costs at least one maximum per cross coordinate

**Separate author refinement.** The [published comparison](../../../../TRANSFER.md) uses a single exposed face. Under its output-summand premise we obtain

```math
                         L(k)+k\le S(k+1).
```

This strengthens only the gate accounting. It is distinct from the opening review question. See the [audit](audit.md) for the model, controls, premises and direction of the remaining gap.

## Successive minimum faces

Use the notation $`D+2T`$ of the audit for the output on $`k+1`$ labels. Keep all coordinates until the end. For $`i=1,\ldots,k`$ restrict every current wire to its minimum face for coordinate $`zx_i`$. This is the restriction rule from the audit with exposing direction the negative coordinate vector. Take each step on the preceding faces, without assuming an intersection of independently exposed faces of $T$. Write $`D_i,T_i`$ for the successive faces after $i$ steps, starting with $`D_0=D`$ and $`T_0=T`$. The output after step $i$ is $`D_i+2T_i`$ by additivity of faces.

Just before step $i$, the $`zx_i`$ coordinate of $`D_{i-1}`$ ranges over $`[0,1]`$. All cross coordinates are nonnegative, and earlier minima are simultaneously zero. Both the zero word and the word having ones exactly at $z$ and $`x_i`$ attain those earlier minima. Thus the output still has positive width in this coordinate. No degeneracy of $`T_{i-1}`$ can cancel it.

In the current graph consider the **first wire of positive width in that coordinate**. Inputs are points. Minkowski addition adds widths. At a hull of two zero-width children a positive width is possible only if their constant coordinates differ. Their minimum scores in this coordinate therefore differ, so this physical maximum becomes a reference to one child for every user. All tied maxima keep their two restricted inputs. An earlier reference stays a reference. There is no copying, even if both inputs of a later gate refer to the same wire. Hence at least one **different** physical maximum disappears at each step.

After $k$ steps, projection onto the $z$ and payload coordinates maps $`D_k`$ to $K$ because the remaining words have $`zx_i=0`$ for every $i$. Projection commutes with the two graph operations and only renames or zeros inputs. The projected output contains $K$ as a Minkowski summand. The [wall argument](audit.md#one-fixed-face-suffices) now gives coverage with at most $`S(k+1)-k`$ gates. The residual projection of $`T_k`$ may differ from the one in the single-face proof. The deleted gates were strict on successive restrictions. The argument places no limit on how many walls the **same remaining** maximum can serve.

## Why the order matters

Even for two independent cross coordinates, the triangle with points $`(0,0),(1,0),(0,1)`$ can be presented by first taking the hull of the last two points, then taking the hull with the origin. Minimizing the sum ties the two inner points. Minimizing the first coordinate alone deletes the inner maximum. Minimizing the second then deletes the outer one. This checks why the count uses successive faces, without assuming a separate comparison for every coordinate in one exposure.

## Formal coverage

[FaceSteps.lean](FaceSteps.lean) proves the loss of physical maxima from the range laws. A natural index denotes one original wire, with unused indices padded by point inputs. Start with a list of the physical maximum indices, each once. For the current coordinate give each wire its minimum and maximum on its current polytope. These are natural numbers, since taking faces of the original wires keeps vertices with nonnegative integer coordinates. The local rules in `Fits` follow from point inputs, interval addition, interval hull and substitution of an earlier reference. The residual interval from $`2T_{i-1}`$ in `flag_cost` has nonnegative integral endpoints as well. Its minimum equals the minimum of the current output since the base interval starts at zero.

The proof shows that equality of child minima at all live maxima would leave **every** wire constant in this coordinate. Filtering the list by equal minima therefore strictly reduces its length. Induction gives the stated cumulative loss without any disjoint-subgraph premise. The face rules, the realization of $`[0,1]`$ in the successive correlation faces, projection and the passage to coverage are proved here by hand. The Lean file does not formalize an external compiler or the parity premise.

From the repository root, using the pinned Lean 4.19.0 toolchain,

```sh
(cd lean && "$HOME/.elan/bin/lean" ../programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-transfer/FaceSteps.lean)
```

All three declarations `constant_if_all_tied`, `lose_one` and `flag_cost` report only `propext` and `Quot.sound` under `#print axioms`.

## Source and verification record

The [audit](audit.md#attribution) identifies the face lemma and the scalar multiplicity rule. The face lemma in Grochow, Mulmuley and Qiao gives nonincrease for one restriction. Their comparison rule also permits deleting a unary reference. Here the extra count comes from exhibiting $k$ consecutive **proper** restrictions despite the arbitrary added summand. This is a deduction relative to the sprint brief. Historical priority remains open.

On 31 December 2026 the published program search for “apex coverage” located the [assigned brief](../../../../SPRINT.md). Public semantic queries used “max-plus tropical circuits faces Newton polytope” and “tropical polynomial roots multiplicities integer slopes”. Offline title queries included “max-plus circuits” and “tropical roots”. The citation checks covered [the full face result](https://arxiv.org/abs/1605.02815), its [ICALP record](https://doi.org/10.4230/LIPIcs.ICALP.2016.34), [the scalar reference](https://doi.org/10.1137/14096637X) and [V3](https://arxiv.org/abs/2612.21167), including its arXiv DOI. The local academic graph reported S2AG CS through 10 November 2026, arXiv metadata through 29 December, Crossref links from July and a 30 December OpenAlex supplement for V3. The ICALP DOI did not resolve there and reference coverage was incomplete. The theorem numbers in the audit refer to the linked full versions. No claim of exhaustive search, proof audit of V3 or exclusion of an earlier refinement follows.

All results are symbolic. The only executable mathematics here is the Lean accounting in this file's companion and the [height check](heights.md). Both work from the stated local laws. The geometric implications remain author arguments. A separate check of the refinement would need to test that the residual faces are taken successively and that no bypassed gate is charged again.
