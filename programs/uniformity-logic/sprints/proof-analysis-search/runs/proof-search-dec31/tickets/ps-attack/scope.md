# What an auxiliary collision forces

**The implication fails for visible labels.** Take the two admissible pairs $(0,c)$ and $(1,c)$. Their auxiliary values agree. The identity observation sees two different pairs. Hiding the label leaves only $c$ in each case, so every deterministic observation of that view agrees.

## Exact scope

Let $X$ be the finite set of admissible pairs $x=(s,a)$. Write $p(x)=a$. Fix the view before comparing any two points. Agreement means equality for **every** allowed deterministic observation, pointwise with zero error. There is no randomness or resource bound.

| Allowed observations | Exact condition for agreement on $x,y$ |
|---|---|
| All observations of the visible pair | $x=y$, including the label |
| All observations of the auxiliary value alone | $p(x)=p(y)$ |
| All observations invariant under a specified renaming group $G$ on $X$ | Some $g\in G$ satisfies $gx=y$ |

For either of the first two rows, equal views force agreement by substitution. Conversely, the identity on the view is an allowed observation. For any restricted family, one collision tests agreement only on that pair. To infer agreement from **every** auxiliary collision, each member of the family must be constant on each fiber of $p$. That condition also suffices.

## What renaming invariance adds

The last row requires $q(gz)=q(z)$ for every allowed renaming $g$ and every $z\in X$. This forces agreement within each orbit. Conversely, the observation sending a point to its orbit is invariant and separates distinct orbits. This converse uses the availability of **all** invariant observations. A smaller family may agree on more pairs.

If renamings preserve $p$, each orbit lies in a fiber. Thus every auxiliary collision forces invariant agreement exactly when each nonempty fiber is a single orbit. Without preservation, the same-orbit test still holds, but an orbit can meet more than one fiber.

For example, give labels $0,1,2$ the same auxiliary value $c$. Allow only the identity and the swap of $0$ and $1$ fixing $2$. Invariance forces agreement on the first two pairs. The third forms its own orbit despite the common value. Merely allowing a change of names imposes no invariance requirement on an unrestricted observation.

## Evidence and limit

This separates the observation models in the [symmetry obligation](../../../../../../OBLIGATIONS.md). The missing premise for an auxiliary-only argument with visible labels is constancy on the relevant fiber, or agreement on the particular pair if only that collision is used. The audit ends at observation equality. It establishes no computational limitation.

[VisibleLabels.lean](VisibleLabels.lean) at `a5ec4ae6291ea6cbdbf993bb25f21d7969cb56a4` proves the view and orbit criteria, the fiber equivalence and the fixed-point control. The two-point instance is formalized. The three-label example above applies the general lemmas by hand. The argument uses only equality and equivalence classes. It imports no literature claim and makes no priority claim. This is an author check.

Replay from the repository root with the pinned Lean 4.19.0 toolchain.

```sh
cd lean
PATH="$HOME/.elan/bin:$PATH" lean ../programs/uniformity-logic/sprints/proof-analysis-search/runs/proof-search-dec31/tickets/ps-attack/VisibleLabels.lean
```

`#print axioms` reports none for `agreeThrough_iff`, `full_iff`, `hidden_iff`, `two_labels` and `two_point_control`. It reports `propext` and `Quot.sound` for `invariant_iff`, `fibers_iff` and `fixed_label`.
