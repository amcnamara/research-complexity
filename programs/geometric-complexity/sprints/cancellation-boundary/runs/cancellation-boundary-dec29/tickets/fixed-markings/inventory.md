# How much does access to the whole inventory cost?

In the [deletion comparison](circuit.md), dropping a slot removes its alternatives from that paired comparison too. Now retain the **whole** inventory in every comparison. Slots have names. Alternatives within a slot may be permuted, but a designation points to one alternative at each observed slot. Observe the isometry type of this entire structure separately for each set $S$ of visible pointers. A permutation on an unpointed slot can depend on $S$. If a single permutation of the entire inventory must work across comparisons and the visible sets cover the slots, there is no ambiguity. Each comparison already matches the whole underlying inventory and the other comparisons force its permutation to match all designations.

## A limit for any such inventory

Suppose $N$ disjoint slots have $`m_i`$ alternatives each. Comparisons are by a group action preserving the slots. Write $L$ for the number of fully designated orbits in a fiber of all the observations. For any observed $S$ we have

```math
L\le \prod_{i\notin S}m_i.
```

Indeed use the observed orbit to transport the visible designations to one fixed representative. Every full orbit in the fiber then has an extension of this representative. Count the possible invisible choices. This applies to one paired cover or to a joint inventory with one slot permutation across covers. For independently compared covers the per-cover assertion suffices whenever the claimed profiles are already distinct on one cover.

If all sets omitting $r$ slots are observed and $`M=\sum_i m_i`$, use the $r$ smallest slots and the arithmetic-geometric mean to get $`L\le(M/N)^r`$. In particular the combined single-deletion observations force $`M\ge NL`$. Exponentially many orbits with linear inventory require a linear number of omitted designations per view. Disjoint edge curves also cost at least one edge each, so for a quadratic-size mesh and $`N=\Theta(n^2)`$ the single-deletion ambiguity is bounded by a constant. For smaller lists the actual ratio $`M/N`$ matters.

## Exact answer in the paired circuit

Let $p$ be $11$ or $31$ and use the corresponding [construction](realization.md) at full circuit activity. First consider one transposition copy on the $`p^2`$ component. Put $`R=\mathbb Z/p^2`$, let $`c_1,\ldots,c_N`$ be the base circuit in $`W=E\oplus T`$, normalized relation $`\lambda_N=1`$, and define $`U=pT`$, a vector space over $`\mathbb F_p`$. Recall that $T$ is orthogonal to $W$, and every deletion is a basis of $W$. At each slot allow any finite inventory

```math
c_i+A_i,\qquad 0\in A_i\subseteq U,\qquad
H_i=\{h\in U:A_i+h=A_i\}.
```

These translation stabilizers are subspaces, including for irregular sets. Assume any combination of pointers is available. Define $`\sigma(a)=\sum_i\lambda_i a_i`$ for offsets $`a_i\in U`$. The weights here act by reduction modulo $p$.

**The full relation.** Write $D$ for the inverse to the first $`N-1`$ base columns on $W$, with a final zero appended to its output. The designated columns $`c_i+a_i`$ have unique normalized relation

```math
\lambda(a)=\lambda-D\sigma(a).
```

In fact $`D\sigma(a)`$ has all entries divisible by $p$, so multiplying those corrections by the offsets contributes zero. The first $`N-1`$ columns still form a basis by reduction, and all coefficients remain units. Distinct totals are equivalent to distinct relations.

**The full inventory action.** The induced group of slot-preserving ambient isometries on the alternatives consists precisely of translations by

```math
(h_i)_{i=1}^N\in\prod_i H_i,\qquad \sigma(h)=0.
```

For necessity, a map takes $`c_i`$ to $`c_i+h_i`$. It fixes each $`pc_i`$, hence fixes $pW$ pointwise. Its action on all alternatives at $i$ must be translation by $`h_i`$, and applying the map to the base relation forces the displayed equation. For sufficiency define a linear map $L$ on $W$ by $`Lc_i=h_i`$. The only relation is respected. Extend by zero on a complement. As in the deletion proof, $`I+L-L^*`$ is an isometry with the desired action since the image of $L$ lies in $`pT`$ and $`L^*W=0`$. This also proves sufficiency if all the fixed orthogonal controls are included.

**The remaining choices.** Let $`\mathcal P`$ be any family of visible sets covering all slots. Define

```math
B(\mathcal P)=\bigcap_{S\in\mathcal P}\ \sum_{i\notin S}H_i .
```

Every fiber of the observations contains **exactly** $`|B(\mathcal P)|`$ distinct normalized relations, also exactly this many fully designated inventory orbits. In particular all proper views leave the intersection of the individual $`H_i`$.

To prove it, compare designations $a$ and $b$, with difference $`x=b-a`$. Because the views cover all slots, equality of observations forces $`x_i\in H_i`$ for all $i$. A symmetry in the view on $S$ must have $`h_i=x_i`$ for $`i\in S`$. Equivalently the total $`\sigma(x)`$ must come from an allowed offset $`u=x-h`$ vanishing on $S$. These totals are precisely the sum of the omitted subspaces since each weight is a unit. Conversely if these conditions hold, set $`h=x-u`$ in each view. Every element of the intersection occurs as a total difference by taking any one such $u$ and adding it to $a$. With the same total, two choices in the fiber differ by an actual full symmetry. With different totals, the normalized relations already differ.

The per-view maps can be required to agree on the spans of all **visibly pointed** slots in common, even including their alternatives there. On these slots the translations are the same $`x_i`$ in every such view. Also the single unpaired subgroup identification from [the circuit](circuit.md) can be given in parallel. Use the ratio of the two relation coefficients in each slot. It is one modulo $p$, so differences in $U$ are unchanged and the permutation by $`x_i`$ works on all alternatives. Neither comparison imposes the same permutation on a slot when its pointer is hidden in the paired comparison.

## Sharpness, locality and the actual examples

* At one extreme set $`A_i=H`$ for every $i$, with $`H\le U`$ of dimension $d$. Each slot needs $`p^d`$ alternatives. The total has $`p^d`$ possibilities under **all** proper views. This attains the general redundancy bound. A translation at a missing slot can absorb the entire difference. For $`H=U`$ it attains the sparse Gram bound too. This is sharpness in the abstract paired model. The shared directions use nonlocal incidences and at growing $d$ the inventory itself is exponential. No bounded-cost geometric placement of such an inventory is asserted.
* Suppose in some fixed coordinates on $U$ that each coordinate can change under the $`H_i`$ of at most $b$ different slots. For each coordinate take a view pointing to every such slot. The omitted sum projects to zero there. Thus views of size at most $b$ suffice for rigidity. Equivalently the intersection vanishes if the annihilators of the omitted sums span the dual. This argument charges the actual incidence of the possible changes. A bound on a curve's length alone need not control its homology coordinates.
* For the installed circuit at $`w_j=1`$, a variable slot has period line generated by $`p(t_j-t_{j-1})`$, $`1\le j\lt k`$. These are a basis of $pT$ by partial sums, and all other slots have zero period. Hence **singleton** designations in the presence of the whole inventory suffice. Concretely in a view pointing at $`b_j`$, choose any one alternative at each other slot and read the normalized relation. Its $`b_j`$ coefficient is always $`w_j`$. This applies on the target of the additional-selector construction too, since those terms vanish there. The scaled case is obtained by multiplication by $121$ on every lift.

The distinction can also be seen without assuming translation stabilizers. Compare a source relation $`\mu`$ with fixed target columns $`y_i`$. If an additive map takes each source column to a target alternative and is required to take slots in $S$ to the designated ones, then $`\sum_i\mu_i y_i`$ lies in the sum of the differences from the designated columns outside $S$. It suffices that these sums of **difference spans** intersect trivially. This gives a rigidity test even for designs where an exact action classification is unavailable, provided additive generator comparisons are justified.

## Why the sheet labels can be forgotten

For the circuit in the two transposition copies one can ignore which of the four nonzero lifts was selected at each slot. Given a candidate normalized relation with the prescribed residues, ask if there is **one nonzero lift per slot** whose weighted sum is zero. In the scaled construction use their multiples by $121$. On reduction modulo $p$ in the circuit component, any splitting between the two copies gives a dependence on a nonempty proper sublist, impossible. In the single copy used, the signs must agree because the reduced relation is unique, has no zero coefficient and $p$ is odd. Thus the test holds exactly for the actual normalized relation. In particular no ambiguity comes from a choice of frames.

This also justifies the action classification for isometries that can reindex lifts. Apply the same argument to the images of a fixed copy of all the base columns. They have to use one copy with one sign. After normalization the induced map on that copy fixes $pW$ as before. All alternatives there then transform by translations. Even mapping just the individual cyclic subgroups in the paired module cannot add arbitrary unit scales. On the circuit part a self-pairing with unit numerator forces the scale squared to be one modulo $`p^2`$. For odd $p$ the only such units are the two signs. This claim concerns the named cyclic subgroups of **individual** lifts, without an assertion about a map preserving only the sum of the two transposition subgroups.

## Verification

[Inventory.lean](Inventory.lean) proves the equivalence by subtraction, exact image and local rigidity for a translation action given by an additive map. The circuit construction, identification of that action with the paired inventory action and incidence conditions are separate deductions.

[inventory.py](inventory.py) directly enumerates candidate images of a deletion basis and checks preservation of every option set, compares with the translation formula, and counts the surviving profiles in the fiber of the base designation by projecting the computed action. It tests the sign and copy argument by exhaustive reduction in both dimensions used. Counts refer to all views of the indicated size.

| Inventory | Settings | Induced translations | One pointer | Two pointers | All but one |
|---|---:|---:|---:|---:|---:|
| Shared line at four slots | 14641 | 1331 | 11 | 11 | 11 |
| One irregular slot among four | 3993 | 121 | 11 | 11 | 1 |
| Two lines each used twice among six | 14641 | 121 | 121 | 1 | 1 |
| Three distinct lines in a plane among six | 1331 | 11 | 121 | 1 | 1 |
| Original six-slot circuit | 121 | 1 | 1 | 1 | 1 |
