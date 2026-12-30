# A lift in which the dependency charge is exact

Use the ordinary independent fractional edge assignment, on the [whole price cone](contact.md). Write $z=(\lambda,X,s)$, where $`s_{i,e}`$ is the payment to the left end and $`X_e-s_{i,e}`$ to the right end. Let $\rho z$ keep the scale, weights and all selector totals. This linear map onto $U$ is surjective, since at fixed weights the endpoint differences of edges span all zero-sum changes at each selector. Let $Lz$ list the scale, homogeneous box slacks and both payments at every edge and selector. Then $`K=\rho\{z:Lz\ge0\}`$.

For any $z_0$ with all these entries positive use the following lift projecting to $y$.

```math
 \rho^*y+L^*\mu=0,\qquad \mu\ge0,\qquad (Lz_0)^\top\mu\le1 .           \qquad (24)
```

It has $O(D+tpq)$ inequalities. One can give every fiber an arbitrary free linear factor. Ignoring that factor it is bounded by positivity and surjectivity. The displayed equations give the affine hull. Indeed choose small positive coefficients, equal within each payment pair, so that $`L^*\mu`$ depends only on scale and weights, and solve for $y$. On $K$ support is zero and all contact directions occur. In fact every valid homogeneous comparison pulls back to a nonnegative combination of $L$ by polyhedral duality. Its negative, scaled down, belongs to the projection along with zero. The optimal face is constant on each relative interior since a nonpositive linear functional vanishing there vanishes throughout that face of $K$.

Consider a contact whose blocks are connected. The last inequality is never tight on a whole optimal preimage since zero is available. Among the nonnegativities, precisely the coordinates for payments forced to zero **leave** the tight set compared with the interior of $K$. All others must have coefficient zero at every optimizer by pairing with an assignment strictly splitting all internal edges at interior weights. Conversely, forcing a crossing payment to zero comes from a tight prefix cut. Its pullback is the sum of the payments entering that prefix on crossing edges. This gives a feasible scaled $\mu$ with positive entry at the indicated payment. This argument includes all ties, with no need to choose a special optimizer.

To evaluate (19) in [the coordinate count](coordinates.md), write the active normals as negatives of coordinate forms. On the translation space of (24) the identity $\langle u,y\rangle+\alpha^\top\mu=0$ holds precisely for $(u,\alpha)=(\rho z,Lz)$, by the annihilator of the equations. Here we omit the never active final inequality. Setting $u=0$ forces zero scale and weights, and requires zero net change at every endpoint. Restricting $\alpha$ to the tight set then forces zero variation across blocks. The map $L$ is injective. Hence $\nu$ is the sum over all blocks of their cycle ranks

```math
        \#\{\text{internal edges}\}-\#\{\text{labels}\}+1 .
```

Indeed signed edge changes with zero net change have dimension equal to the edge count minus the rank of the connected incidence matrix. This rank is the number of vertices minus one, by a spanning tree. Refining blocks by $c$ additional blocks therefore gives

```math
 c+\nu_f-\nu_g
 =\#\{\text{newly separated edges, counting selectors}\}
 =|I_f\setminus I_g| .                                                 \qquad (25)
```

Thus the charge can be exact at every step and telescope all the way to $tpq$. Persistent cycles can be numerous and cost nothing at a particular step. The full assignment lift accounts for them at later steps. A lower bound on this charge for arbitrary lifts would need an argument beyond this example. [The small checks](splits.py) verify the pair ranks and the identities on all ordered two-block splits with both shores connected through four labels per side.
