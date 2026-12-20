# How much do separate fits on collective levels cost?

Coordinator note for the [general representation theorem](../../PROGRAM.md#general-representation-theorem). This is a restricted comparison to test, with a sharp example of its limitation. The new argument is handwritten and awaits independent review. It uses the [level-set bound](j20-collective.md) and [checked quadratic count obstruction](j20-check-level.md).

## A comparison for one target and one statistic

Fix a finite cube, a target $P$ and a partition into the nonempty levels $`F_t`$ of a statistic $T$. Use the closure of visible pairwise Gibbs laws on the complete graph. Mixtures have a single hidden label. Let $`K_\epsilon(P)`$ be the least number of components for total variation at most $`\epsilon`$, where $`0\le\epsilon\lt1`$.

A restricted component on $`F_t`$ has masses proportional to $`\exp Q(x)`$ there for some quadratic $Q$, and zero elsewhere. Take closure **after** restricting. This definition gives free access to the level for a local fit. To price that access define

* $`g_t(\delta)`$ as the worst, over restricted components on $`F_t`$, of their minimum unrestricted component count at error $`\delta`$.
* $`b_\epsilon`$ as the least common bound on the number of restricted components **per level** needed to fit the full law at error $`\epsilon`$. The fit chooses the mass of every level. It uses up to that many components for its conditional law on each level of positive fitted mass.

The latter is a measure of what remains to be explained given the level, with no cost for enforcing that level. In particular, write $`p_t=P(F_t)`$, $`P_t=P(\cdot\mid F_t)`$ when defined, and $`\mathcal C_t(b)`$ for mixtures of at most $b$ restricted components. The precise error test for $b$ is

```math
\min_{\lambda\in\Delta,\ R_t\in\mathcal C_t(b)}
\frac12\sum_t\sum_{x\in F_t}\left|p_tP_t(x)-\lambda_t R_t(x)\right|\le\epsilon .
```

Here $`\Delta`$ is the probability simplex and a zero target mass contributes zero on the target side. Fixing $`\lambda_t=p_t`$ can change the optimization. Positive approximation on the whole word need not preserve individual level masses.

For $`\epsilon+\delta\lt1`$,

```math
 b_\epsilon\le K_\epsilon(P),\qquad
 K_{\epsilon+\delta}(P)\le b_\epsilon\sum_t g_t(\delta).
 \qquad (1)
```

Indeed, condition an unrestricted mixture on any level of positive proposal mass. Reweight its components by their probabilities of the level and omit those of zero mass. Conditioning a limit with positive mass commutes with the limit. This gives a feasible choice in the displayed test with the original global error. Conversely take a minimizing fit and replace each restricted component by its unrestricted approximation, retaining its weight. Convexity of TV charges at most $`\delta`$ additional error. Compactness gives attainment, and point masses ensure finite costs.

**Consequence.** For polynomially many levels each admitting polynomial exact implementation in closure, the residual criterion gives polynomial cost if and only if the full model does, at the same tolerance. For $`\sum_t g_t(0)=\exp(o(n))`$, the normalized log costs differ by $`o(1)`$. In particular a level defined by affine equations costs one per restricted component by a squared penalty. A disjoint partition of a level into $a$ such pieces costs at most $a$, using the conditional masses of the pieces.

**Allowing rare levels.** Take levels of total target mass at least $`1-\eta`$. Delete the other levels of a feasible restricted fit and renormalize. This loses at most $`\eta`$ overlap, since overlap on the retained levels only increases when their fitted masses are scaled up. For $`\epsilon+\eta+\delta\lt1`$ the upper bound in (1) therefore holds with the sum over retained levels alone at this enlarged error.

## Why a general theorem needs more information

Let $T$ indicate that the number of all-one pairs equals $`\lfloor n/4\rfloor`$ among $n$ pairs. Compare the uniform law on all words and the uniform law on that central level. Both have $`b_0=1`$, the identical partition and at most one bit of summary entropy. One has one unrestricted component. The other requires exponentially many at every fixed tolerance below one. Both use the same constant background on each occupied level.

The example can even match the **exact entropy** of the summary. If the uniform probability of the central event is $p$, keep the two conditional distributions uniform and reverse the two level masses. Then $`H(T)`$ is unchanged. Here $`p=O(n^{-1/2})`$ by the binomial mass formula, so the reversed law is within $p$ TV of the uniform central law. For every fixed tolerance below one the triangle inequality and the same checked lower bound still force exponential cost eventually. Both targets are positive.

Thus entropy, level geometry and residual component count alone do not determine the answer when difficult levels are allowed. A general criterion must account for **which** levels carry mass and how one unrestricted component can serve several of them. Ask whether bounds on the attainable vectors of level masses and the associated conditional laws give a checkable obstruction to sharing. An exact description that requires enumerating the original mixtures would leave the computational question open.

The [learning example](j20-check-learning.md) tests the algorithmic interpretation. The [matched laws](j20-check-matched.md) separately test what is observable. The comparison (1) supplies no algorithm for computing the optimum, learning the partition or drawing from an arbitrary fitted component.
