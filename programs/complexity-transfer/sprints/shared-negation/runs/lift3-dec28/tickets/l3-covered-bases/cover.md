# Covering genuine individual terms

Use [the fixed matrix and scan](matrix.md). Choose the whole menu **after** seeing the matrix but before seeing the mask. Allow free selection after seeing the mask. We first test a rule for transferring requests across cuts. It does not assume polynomial cost for solving the individual projected systems.

## Pool all available directions

At an exact live cut let $S$ be the span of the actually enabled prefix and $V$ the $m$-dimensional equation space. A choice specifies a linear map $Q$ from $V$ and a subspace $E$ of extra directions in its codomain. A request $v$ has an individual preimage if

```math
 Qv\in QS+E
 \quad\Longleftrightarrow\quad
 v\in S+Q^{-1}E .                                                \qquad (4)
```

An example is the first $w$ rows of the change of equations with the corresponding rows of an auxiliary list in [the prefix construction](../l3-joined-weights/supplier.md#the-true-sets-for-the-analysis) at `bef9da7ab8d39e91a80e31a690f671b8fd67a8e5`. Allow different choices to cooperate even on a single request. Give the method all requests in $`S+\mathcal D`$, where

```math
 \mathcal D=\sum_Q Q^{-1}\left(\sum_{E\text{ at }Q} E\right).       \qquad (5)
```

In particular one pays the kernel dimension just once per map in the elementary estimate

```math
 \dim\mathcal D\le\sum_Q
 \left(m-\mathrm{rank}(Q)+
       \dim\left(\mathrm{im}(Q)\cap\sum_E E\right)\right).          \qquad (6)
```

**Contractions.** Allow any fixed part of the common units and permanent zero-bottom columns to be contracted, even all of them. At the cut $`p_j`$ also allow contraction of any fixed earlier available columns with zero projection to $`V_j`$. For such a space $A$ compute (4)–(6) in $`V/A`$, replacing $m$ by $`m-\dim A`$. Pull the direction spaces back to $V$. The added $A$ is killed by projection to $`V_j`$, so the quotient bound still controls the projected dimension. This works with different contractions per choice. If one contracts a mask-dependent subspace of $S$ **after a fixed map** by quotienting its image, (4) is unchanged. An entirely new map computed from the mask would have to belong to the menu for the argument to apply.

## The individual request rule

Require the first enabled position in the next group to have its individual column available at the cut if used with coefficient one in a successful expression. Only **one** expression is required. The method can know which terms it wants after the mask is specified. Neither unused names nor all possible requests at the cut are required to have preimages.

This tests the following feature of [the inclusion step (7)](../l3-joined-weights/supplier.md#changing-the-auxiliary-columns-in-a-single-step).

* On the exact layer the prefix counts are forced. From the cut until the first enabled position only skips are possible. If the new coefficient is one, the update uses a separate old preimage for the projected newly included column. This is required even when the sum requested at the old prefix is in its real image with no auxiliaries.
* Later additions of real vectors and changes of auxiliary coordinates cannot introduce a nonzero real bit if it is zero in every summand. Bitwise ORs and majorities also cannot produce a one from all zeros. Thus in a proof by genuine old fibers, if every real solution must use that position, some successful include step must use it.
* One may change lists or take arbitrary linear combinations of previous requests across the intervening skips, provided each individually needed request is still justified by the cut data and real prefix. This preserves membership in $`S+\mathcal D`$. A fresh computation between the cut and the include step that imports a direction from outside that space can escape. For instance a list containing just the next column always makes **that** request available if freshly initialized there. A bound at isolated steps without a transfer condition would be insufficient.

## One simultaneous counterexample

For each group $j$ allow an unrelated menu at the fixed physical cut $`p_j`$ and each exact count (3). Let $`\mathcal D_j`$ be the sum of (5) there over the $g$ layers, lifted in case of contraction. Suppose

```math
 \dim\mathrm{pr}_{V_j}\mathcal D_j\lt d\qquad(1\le j\le g).        \qquad (7)
```

Choose a nonzero functional $`x_j`$ on each $`V_j`$ vanishing on the indicated projection, and extend by zero elsewhere. Choose the earlier hyperplane bases and later positions in [the construction](matrix.md#three-parts-of-a-single-example) using precisely these normals. All choices work together. Every earlier enabled column at $`p_j`$ lies in the kernel of the extended $`x_j`$, independently of the choices in other groups and the top coordinates. Thus $`x_j`$ kills $`S+\mathcal D_j`$ there.

Every one of $`a_{j i_j},b_{j i_j},c_{j i_j}`$ has value one under $`x_j`$. The first enabled one therefore fails (4) for every choice, even allowing (5). On positives its coefficient is forced in **every** solution. On negatives the same deficiency is present and cannot by itself indicate which answer is required. All signs use the same counts. The two necessary terms on a positive contribute $`f_j`$ together at the bottom, which has value zero under $`x_j`$. The obstruction concerns the separate terms.

There are $g$ independent missing directions at successive cuts of the same mask. They really change. As soon as group $j$ is processed, the selected $a$ and the earlier hyperplane span $`V_j`$ after removing the units. Thus $`x_j`$ can no longer annihilate the real prefix. For the stronger version with all later directions missing already at each earlier cut, add the spaces from those earlier cuts in (7) for block $j$, requiring any free contractions there to have zero projection to $`V_j`$. Then at $`p_i`$ all $`g-i+1`$ remaining normals annihilate the available space. Their bottom supports are disjoint.

Already failure of the dimension requirement for a cover at **one** cut and one layer suffices for a counterexample, by choosing that one normal and using arbitrary hyperplanes in the other groups. A universal cover needs projected dimension $d$ on each $`V_j`$ at its cut, on each exact layer. This does not justify summing lower bounds on the same directions across cuts.

## Number of whole trials

A map ever meeting the supplier's real-prefix rank bound $`\mathrm{rank}(Q B_{T\cap[p_j]})\ge w_j-b`$ must have $`m-\mathrm{rank}(Q)\le 4g+b`$ by (3). Delete incapable choices in advance when testing that guarantee. After precontracting $c$ independent columns, both dimension and required rank fall by $c$. If deleting $`c'`$ columns of rank $c$ in contracting the prefix, the difference $`c'-c\le2g-1`$ on these tests can be added to the bound. One may equivalently impose a small supported kernel for the real coefficients. A map ignoring nearly all equations can satisfy (4) cheaply without this restriction.

For $`u=\lceil\log_2(2M+2)\rceil`$, the supplier uses $`b=7g+\lceil\sqrt{20u}\rceil`$ and $`16u+1`$ lists of $`b+6`$ auxiliary directions. Thus a trial contributes $`O((\log M)^2)`$ in (6) per cut and layer. For fixed $`0\lt\epsilon\lt1`$, even $`M^{1-\epsilon}`$ trials summed over $g$ layers and $g$ preceding cuts give $`o(d)`$ since $`d=\Theta(M/g)`$. The same conclusion holds with $`M^{o(1)}`$ dimension per trial per cut, or $`M^{o(1)}2^{O(g)}`$ for $`g=o(\ell)`$ or a sufficiently small linear multiplier depending on $`\epsilon`$ and the exponential constant. The maps and lists may all change with cut and count. The weaker single-cut, single-layer necessity alone gives

```math
 \#\text{trials}\ge\Omega\left(\frac{M}{g(\log M)^2}\right) .       \qquad (8)
```

This excludes a power saving by reducing just the trial count through the individual request rule. The fixed scan can be permuted inside each group. Changing the scan to mix the earlier and later groups arbitrarily, supplying only joint sums or using unverified collision flags is outside this argument. Neither (6) nor (8) lower-bounds the physical gate count when different trials can share circuits.
