# Which rows must be used near a single joining price?

**Supervisor comparison for [transfer and faces](../../../../../OBLIGATIONS.md) · 1 January 2027.** A fixed linear combination of incidence indicators needs baseline-order many marked negative inequalities already on one family of directional tests. The tests only compare the jump of a halfspace Euler integral at the support level in an open neighborhood of one price. They can omit all information about other levels and directions. This is separate from the [test of common rows on planes](2027-01-01-common-rows.md).

Use the hull $`C=C_n`$ of binary singles and pair products in dimension $`D=n(n+1)/2`$. Fix **one** exact $`R=C+Q`$ for all signed real directions including ties. Use real lifts with $b$ positive and $a$ negative inequalities, free equations, and arbitrary fibers, possibly unbounded. Assume $`b\le n^A`$ for a fixed $A$. For a feasible sublist $I$ of marked negative indices, write $`P_I=W(B_I)`$ for the projection of their common tight face, $`T_I=R+(-P_I)`$ and $`\tau(I)`$ for the least face of $Q$ containing $P_I$. These images are compact by polyhedral projection and boundedness of the visible bodies.

At any prescribed edge take the joining objective $`w_0`$ of the [earlier visible-chain bound, section 1](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) as published at `818a7b2b4290e21e407b4fead4c8ea82230b19ee`. Put $`F_0=Q^{w_0}`$, the whole maximizing face. Let $`f=\sum_I c_I 1_{T_I}`$ be any finite sum with fixed nonzero real coefficients, combining identical indices. Require only that for every $u$ in some open neighborhood of $`w_0`$,

```math
 \int_{\{u\cdot z\ge h_C(u)\}} f\,d\chi_c -
 \int_{\{u\cdot z\ge h_C(u)+\epsilon\}} f\,d\chi_c=1
 \quad\text{for all sufficiently small }\epsilon>0.
```

Both the neighborhood and the positive tolerance at each direction may depend on the presentation. The condition follows from $`f=1_C`$. The bounded Euler presentation supplies one example. No Euler formula for unbounded fibers is invoked.

Let $K_0$ be the union of the indices on terms with $`P_I\subseteq F_0`$. Then

```math
 |K_0|\ge \log_2 N(F_0)
 \ge \tfrac12 n^2\log_2 n-O_A(n^2\log_2\log_2 n)
 = (1/2-o(1))D\log_2 D
```

as a lower estimate, with $N$ counting nonempty faces. Only inequalities actually named by these terms are counted. All omitted rows may still constrain feasibility.

## Why the local tests suffice

Adapt the [cap calculation of TRANSLATE](../tickets/cv-translate/faces.md) at `4cd5ea88940c5e9e8bdcb0ad9bb1d9fee6222593`. Every nonempty cap of a term is compact convex, hence integrates to one. Its top exceeds the target top by $`h_Q(u)-\min_{p\in P_I}u\cdot p\ge0`$. The contribution to the jump is exactly $c_I$ when $`P_I\subseteq Q^u`$ and zero otherwise, by finiteness. Every nonempty face $G$ of $F_0$ equals $`Q^u`$ for such a nearby price. Add to $`w_0`$ a sufficiently small positive multiple of any price exposing $G$ on $F_0$. Strictly losing vertices stay below the maximum. This uses a neighborhood in the **full** price space.

Thus $`\sum_{\tau(I)\subseteq G}c_I=1`$ for every such $G$. The alternating sum over nonempty faces of $G$ is one by decomposing the compact convex face into relative interiors. Subtracting proper faces in increasing dimension gives $`\sum_{\tau(I)=G}c_I=(-1)^{\dim G}`$. Each group needs its own sublist in $K_0$. There are at most $`2^{|K_0|}`$ sublists. The earlier visible-chain estimate provides the second inequality. Its different traces require different subfaces of $F_0$. This part needs only that earlier counting claim, without any assumption bounding hidden rank.

There is also a rank consequence. In the inverse image $`B_0`$ of $F_0$ all the selected tight faces still equal their original faces. If the linear parts of the rows of $K_0$ restricted to $`\mathrm{dir}(B_0)`$ have rank $r$, one can fix each nonempty tight face there using at most $r$ of its own indices. Choose a basis of the equations on that space and use a point of the face for consistency. Therefore

```math
 N(F_0)\le\sum_{i=0}^r\binom{|K_0|}{i}.
```

This forces $`r=\Omega(D)`$ for polynomial $a$, using $`(1+a)^r`$ as an upper bound. If $`a=O(D\log D)`$ it forces $`r=\Omega(D\log D)`$, since $`r\log_2(\mathrm e a/r)=o(D\log D)`$ for $`r=o(D\log D)`$ and $`1\le r\le a`$. These are ranks on the preimage face, including visible directions.

## Scope and adverse tests

The same pair can use the same indices on different edge neighborhoods. No addition across edges is justified. On a cube $`Q=[0,1]^d`$ with $C=Q$ and $R=2Q$, use the direct descriptions and the signed sum over the nonempty faces of $Q$. For a direction fixing just the first bit the maximizing face has $`3^{d-1}`$ nonempty subfaces, while just $`1+2(d-1)`$ negative rows occur in their terms. This is compatible with $4d$ total inequalities. A point negative factor on that control removes this charge.

The jump identity uses fixed coefficients. An arbitrary Boolean rule on membership bits or agreement at isolated interior samples does not supply the calculation. See the [different facet-exit argument](../tickets/cv-translate/anchors.md). No information about the cost of obtaining a support value is assumed or deduced. The proof is a hand deduction conditional on the earlier visible-chain estimate. [The independent rank review](../tickets/cv-check-rank/review.md) checks two other conclusions and supplies no verdict on this comparison. No priority or improvement in the unrestricted order is claimed.
