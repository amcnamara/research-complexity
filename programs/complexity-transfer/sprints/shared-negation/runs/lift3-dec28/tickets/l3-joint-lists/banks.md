# Two sets of auxiliary tasks on the same raw word

CERT · circuit · candidate

Here we test joint choices made **as a function of the word**. All the [fixed simultaneous tests](joint.md) still pass, with the same long obstructing parity. This construction also leaves two independent sets of hard comparisons on which to check adaptive tests. An auxiliary task is a direct permission task on the original graph. The two sets have distinct logical roles.

## Geometry

Keep the [model and notation](joint.md#model-and-quantified-test) at `50cc447b4099366c9d20df6fad08dd32c323cd9b`, with its three lower inputs. As before $`T=2T_0=\Theta(\ell)`$ from [the full construction](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. In particular $`\lambda T\gt B_{14}=768\lceil\log_2(4P^{14}+2)\rceil`$ eventually. Each task requires **more than** $`P^{14}`$ monotone gates even on coherent address rows against the stated full-alphabet columns. These are local permission words. After substitution only physical raw inputs are supplied to a circuit.

Choose $`m=\Theta(P/\ell)`$ and $`s=\Theta(P/\ell)`$, with sufficiently small fixed multipliers specified below. Keep $s$ data tasks and $m$ additional tasks on the tree of $D$, all with $`u+d=1`$ at their respective anchors. Call the latter the series tasks. Use $m$ further tasks with separate requests $`h_i`$ to core vertices in the giant of $H$. Call these the parallel tasks. Each of these anchors requires $`u=h_i`$. At the giant endpoint of each $`h_i`$ include this bit in the vertex parity. The remaining parity lists, all the free edges $J$, the attachment $`e_0`$, the fixed tree of $K$ and the zero incidences are as in [the common placement](joint.md#placement-on-the-original-host). In particular the sets of altered incidences are disjoint except for sharing a vertex parity. This uses the prescribed matching throughout.

Here is why both sets fit even after choosing $J$ to meet the catalogue.

1. There are at least $`\rho n`$ packed owners. Each has a reserved socket with its own unit anchor and a matched request into the core by [the construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) and [the ordered matching](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). Use one such request per **owner** as a candidate. Their core endpoints are distinct, at least $`cN`$ in number for a host constant $`c\gt0`$. A piece can use any one of its $T$ candidates as its marked socket.
2. Decrease $`\kappa`$ in (1) of [the joint proof](joint.md) if necessary, recalculating the other constants. Require $`\kappa+(3\kappa+2\delta)/\sigma\lt c/4`$. Find $D$ as before using just one mark per piece. Retain $`s+m`$ of its pieces, with $`(s+m)T\le cN/4`$. Pick the common $J$ and the attachment by the same argument. The set of core vertices outside the giant of $H$ has size at most $`(\kappa+(3\kappa+2\delta)/\sigma)N`$. Indeed sum expansion on the small components, charging the deleted incidences and edges, and add $D$.
3. At least $`cN/2`$ candidates remain in the giant outside the already used pieces, from at least $`cN/(2T)`$ different pieces. Select $m$ of those pieces, one request each. Make the multipliers small enough for the [unused guest argument](joint.md#placement-on-the-original-host) after all $`s+2m`$ pieces have been removed. The size of $K$ can again be linear. The data multiplier may be reduced independently after providing for both sets of $m$ tasks.

## Truth and the smaller disagreement

Write $X$ for all data permissions, $`W_i`$ for the individual series permissions and $`Y_i`$ for the individual parallel permissions. Write $`D_0(X)`$ for conjunction of the data successes, $`f_i`$ and $`g_i`$ for the corresponding single-task predicates. The true positive condition on this entire wire product is exactly

```math
 \left(D_0(X)\land \bigwedge_{i=1}^m f_i(W_i)\right)
       \ \lor\ \bigvee_{i=1}^m g_i(Y_i).                 \qquad (4)
```

In any coherent solution $`d=\sum_i h_i`$ over the binary field by summing on $R$. When $`d=0`$ the data and series tasks all have to succeed. Their successes extend with all parallel requests and core bits zero. When $`d=1`$ at least one parallel task succeeds. Conversely route one unit from $`e_0`$ to any one successful parallel request inside the giant, zero elsewhere. The path may be empty. All data and series unit bits are then zero, with zero completions regardless of permissions. This proves (4). Each local list is affine, including the disabled tuple lists. Infeasibility gives a covering table by the [affine summation with offsets](../l3-product/product.md#the-map-and-constants) on the full connected host, retaining the first-core singleton charge. Thus each completion is genuinely in $U$ or $V$.

For the [local witnesses](joint.md#local-assignments-at-the-false-value-of-the-lock), always take every $`h_i=0`$ with the parallel tasks identically zero. Keep $`d=1`$ with the same one movable defect. Every condition, scope overlap and appended equality has the same proof. Only core edges move. The same obstructing projection proof works, since the extra request contributions are zero on the witnessing product. The homogeneous obstruction on $K$ is unchanged. Consequently the **whole** product, even when a parallel task succeeds or a series task fails, lies in $`Z^\dagger`$. This includes every opposing word used for the additional comparisons. In particular using the two original tests together with the [charged repeated test](price.md) in place of the original disagreement has no effect on this proof.

Select independently in every series task a coherent row $`w_i`$ and in every parallel task a column $`y_i`$. For $`0\le a,b\le m`$ let $`x_{ab}(X)`$ use

* $`w_i`$ for $`i\le a`$ and top for $`i\gt a`$ in series,
* $`y_i`$ for $`i\le b`$ and bottom for $`i\gt b`$ in parallel.

All series tasks succeed and all parallel tasks fail. Every point has the data sign $`D_0(X)`$. Increasing $a$ makes the raw word smaller, increasing $b$ makes it larger. The vertices $`a=0`$ and $`b=0`$ supply predecessors. The interior uses $`1\le a,b\le m`$. For every fixed pair of indices the whole $s$-task data product remains. We next select the $`w_i,y_i`$ so that even tests using signed decisions have a common obstruction.
