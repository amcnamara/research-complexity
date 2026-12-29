# One kernel loss and two propagation directions

**PRIOR · compare · candidate.** For the [three-type construction](cuts.md) strengthen inequality (2) there to

```math
 r_S+s_*\ \ge\ b/3-g,\qquad
 g\le2+3\log_2(n+1) .                                        \qquad (1)
```

Here $b$ is the number of routed edges across this cut, $`s_*`$ is the exterior rank loss for the whole presentation and $`r_S`$ counts partial states after enforcing all homogeneous conditions in $S$. In particular it suffices to charge only the rank of their **actual crossing values**. The same lower bound holds if one instead propagates the primal homogeneous solutions, with the corresponding exterior rank loss for their equations. Each cut may use the smaller of these two bounds on state requirements. The result concerns representing the partial solution on a side before using the interior conditions of its complement.

## Lift responses once

Use the lifting of arbitrary contracted cells in [the cut proof](cuts.md#free-contraction-recoding-and-order). Let $W$ be the full image of $B$ including padding. Its pure routed summand has dimension $`|E_G|-g`$. Intersect that summand with $`B(H)`$ to get a space $V$ of dimension at least $`|E_G|-g-s_*`$. Take a fixed linear section of $V$ into $H$ by lifting a basis. No section is given to a decision circuit. This one is for the count.

Read the routed responses on side $S$ of a lifted vector. This has rank at most $`\sum_{i\in S}d_i`$. On the kernel of that reading, all equations on the visited side hold, including the padding equations, since the response was pure. Reading the crossing slopes now has rank at most $`r_S`$. Finally on the kernel of both readings it suffices to read only the routed slopes internal to the **other** side. This last reading is injective on that kernel. Indeed if these last slopes also vanish, the outside routed response vanishes. All other responses are already zero. The original element of $V$ is the response itself, hence zero.

For $`e_{\bar S}`$ internal edges opposite, we conclude

```math
 |E_G|-g-s_*\le\dim V\le\sum_{i\in S}d_i+r_S+e_{\bar S}.
```

Since $`|E_G|=e_S+e_{\bar S}+b`$, (1) follows by the [same incidence count](cuts.md#dimension-lower-bound). [Cut.lean](Cut.lean) checks the subspace intersection inequality, the linear dimension estimates for the three readings and the terminal arithmetic.

## Swapping the two systems

For the primal version read a partial compatible assignment itself, ignoring its affine translation. The homogeneous membership equations now come from the orthogonal complements of the original local directions. At a variable this exchanges a line with a plane, at a check a plane with a line, and at a wire the line is unchanged. This is the same system with the two types exchanged. The two full kernel dimensions are equal by the square matrix rank identity and the expansion count is unchanged. The terminal imbalance bound is symmetric. In particular one cannot make the cut small just by propagating the side with fewer free labels, choosing the dual representation everywhere, or retaining a different invertible basis. This proof does not cover arbitrary mixed changes that couple the two representations.

## Support tests before choosing an order

The three even type values on the **variable** side give full local primal support on any compatible translate. The same observation holds with the roles reversed. Give each check one bit according to its check type, with the three type bits summing to zero. The other end of each variable then sees exactly that even triple of slopes, in the order of its incidences. These assignments extend every allowed individual homogeneous slope on the routed graph. On compatible masks their constants necessarily sum to zero. Thus even globally exact single-site support filtering in either of these two homogeneous spaces cannot thin the routed data. This argument asks about global extension of slopes, without requiring an odd constant sum. Testing global extension **with** that bit would include the remaining decision itself.

In particular the [published equation pruning](https://github.com/amcnamara/research-complexity/blob/642400602e5a2a795358e39a32d0083dcc0ced0f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess/trim.md#retain-the-equations-needed-by-a-connected-witness) leaves the obstruction on these compatible examples. At each routed site the equations with zero slopes on unused incidences and valid routed slopes have matching equations at their neighbors. Each nonzero one uses two or three edges. They survive every iteration together, as do the zero equations elsewhere. The preliminary unary conflict test passes by compatibility. Any enlarged local space obtained by intersecting the surviving equations still projects into the old routed affine space, and contains the entire old space with unused labels zero. Subtracting two such points shows that its direction is the direct product of the old routed direction and a space on unused coordinates. Hence the pure response argument still applies. Additional global processing of the equations, as in [the paid alternative](kernel.md), can avoid these state requirements.
