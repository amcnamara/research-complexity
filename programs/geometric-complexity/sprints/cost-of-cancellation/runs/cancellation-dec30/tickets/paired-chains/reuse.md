# What an unrestricted redesign would have to share

Use the paired family and [the independent interior prices (2)](control.md#1-the-price-space-and-the-test). Let $`k_s=(s-1)m`$ be the number of modes selecting payload block $s$. The $T$ mixed coordinates there have dual coordinate space $`E_s`$, viewed as a subspace of the full mixed dual. Write $`L=(B-1)T`$ for the number of independent mixed prices. The following is a necessary condition on **one signed scalar graph** in any order. It concerns actual switched derivatives. Its last step to a work bound requires either limited overlap or limited rank of external contributions.

## 1. Probes from one base price

Take a tagged row. Within arbitrarily small perturbations one can use a common baseline and one probe per mode $`\alpha`$, matched pair $e$ and interior cell $`(i,j)`$. Use independent increments of each positive length score, realized by successive differences of private anchor prices. Leave the zero length fixed. A probe changes just the two private increments selecting $i$ and $j$ in this mode and pair. In particular every mixed price is unchanged. The gradients of the scalar with respect to the mixed entries at the probes, minus the one baseline gradient, form a matrix $J$. The rows of $`J_\alpha`$ are exactly the coordinate basis of $`E_s`$.

Indeed at the baseline slightly prefer one endpoint near endpoint equality, price every mode below it by about three units and every positive length below zero by about one unit, using arbitrarily small common units. Keep every mixed entry very near zero. Prescribe strict item gaps as in the tagged construction. At the probe raise the two indicated positive length scores relative to zero length to about two units each. Both must be taken and only the selected mode wins. All other lengths in this mode are zero. The other modes are unchanged since the mixed matrix is fixed. The derivative in the interior price coordinates is exactly the selected unit vector. The endpoint has zero mixed gradient. These strict cells border the edge refinements in the sense that bringing the endpoints to equality and tying the selected alternative with them is possible arbitrarily near the original tagged row. The derivative probes themselves use the strict side. They require scalar correctness beyond the open wall.

All these requirements hold on an open joint set of baseline prices and private changes. Avoid the finitely many proper hyperplanes of branch-substituted gaps at the baseline and probes. Each map from the joint variables to one price has full rank since the baseline can vary freely. A remaining tie is identically zero on the local cell, and either fixed slot works for its derivative. In the bounded uniform absolute-error model first take the exact homogeneous limit on all real prices. The claims below concern that graph.

## 2. A common matrix of gap slopes

Normalize the signed graph as $`s=Uw+Nh`$, $`h=[s]_+`$, $`f=l^\top w+o^\top h`$, with strictly lower triangular $N$. Here $s$ in the vector notation denotes comparison gaps. Fix the baseline branches $t$ and let $S$ be the matrix of baseline gap derivatives with respect to all $L$ interior prices. This includes every direct affine reading of a mixed price. For probe $v$ use its actual branches $`u^v`$ and signed adjoints

```math
 a^v=o+N^\top\mathrm{diag}(u^v)a^v,\qquad
 Z_{vg}=a^v_g(u^v_g-t_g).
```

Resolve a persistent probe tie as at the baseline. Discard contributions from zero baseline rows. Then only strict opposite choices with nonzero net signed transmission can contribute, and

```math
                              J=ZS.                                    \qquad (9)
```

For a mixed direction $x$ the change $R$ of hinge derivatives satisfies

```math
 R=\mathrm{diag}(u^v-t)Sx+\mathrm{diag}(u^v)NR.
```

Multiplying by the adjoint gives $`o^\top R=Z_{v,*}Sx`$ since the direct output derivative cancels. A persistent baseline tie has zero gap derivative. This proves (9) including arbitrary reconvergence and all raw bypasses. [The finite Lean identity](Paired.lean) checks the cancellation. These are signed derivatives on open cells, distinct from the compatible nonnegative column loads in [the order test](orders.md). A bound on one kind of load is not assumed for the other.

## 3. Disjoint intervals, exceptions and shared directions

For each mode choose an interval $`I_\alpha`$ of physical labels in the common order. More generally any sets work. Define the external error by the actual rank

```math
 \delta_\alpha=\mathrm{rank}\left(Z_{\alpha,\overline I_\alpha}
                         S_{\overline I_\alpha,*}\right).
```

Here the first index $`\alpha`$ selects all its probes. Rank subadditivity in (9) gives

```math
 \sum_\alpha [T-\delta_\alpha]_+
     \le \sum_\alpha |I_\alpha| \le bG                               \qquad (10)
```

if each label belongs to at most $b$ sets. In particular disjoint intervals with mean external rank $`o(T)`$ require $`G\ge(1-o(1))MT`$. This permits arbitrary simultaneous signed processing within a mode. Any preprocessing unaffected by the private changes has constant local branches and drops out. An arbitrary final computation reading the earlier signals through $r$ scalar values contributes at most $r$ to the external rank if its direct mixed readings are included in that interface. Indeed its baseline gap slopes lie in the span of those $r$ mixed gradients. Direct new mixed readings outside the interface must be included separately. For example independent mode calculations with arbitrary common preprocessing of the mixed tables alone and a final combination of one scalar per mode have $`\delta_\alpha\le M`$. In the parent's original equal-size range $`M=o(T)`$. Ordering or redesigning those separate mode calculations cannot attain counting cost.

Here is a test allowing unbounded overlap on an exception set $H$ of gates. Let $`U_H`$ be the **row space of the actual product** $`Z_{*,H}S_{H,*}`$. Give each remaining gate multiplicity $`d_g`$ equal to the number of modes on which it contributes at least one nonzero outer-product row in (9). Then

```math
        \sum_{s=2}^B k_s\left(T-\dim(U_H\cap E_s)\right)
                 \le \sum_{g\notin H} d_g .                          \qquad (11)
```

For each mode project the row identity modulo $`U_H`$. The remaining rank is $`T-\dim(U_H\cap E_s)`$. Each contributing physical label outside $H$ supplies at most one dimension. Sum the incidences. In particular $`\sum_g d_g\ge MT`$, yet the left side of this last inequality counts a shared label multiple times. A common set of gates with many probes but low **net** mixed rank cannot pay the deficit. This reasoning is invariant under an invertible affine change of the price basis if the tested directions and their coordinate spaces are transported too.

For the parent's uniform $`p=\lfloor z/\ell\rfloor`$ one has $`T=\Theta_A(n^2/\ell^7)`$, $`L=\Theta_A(n^2/\ell^6)`$. Suppose $`G=O(D\log n)`$. For any $`b=o(n/\ell^7)`$ take $`H=\{g:d_g\gt b\}`$. Then

```math
                \sum_s \dim(U_H\cap E_s)=(1-o(1))L.                    \qquad (12)
```

In fact discard the first $`\eta B`$ blocks for any fixed positive $`\eta\lt1`$. On the others $`k_s=\Omega(\eta n)`$, so their total deficit is at most $`O(bG/(\eta n))=o(L)`$. The discarded contribution is at most $`(\eta+o(1))L`$ and $`\eta`$ is arbitrary. As the spaces are disjoint, (12) forces at least $`(1-o(1))L`$ **different physical labels** with this broad use and nearly full mixed rank even after their contributions are combined. In particular the conclusion survives simultaneous signed changes of all internal affine maps, with the probes chosen after the design. It remains compatible with the counting budget.

## 4. Why the identity alone misses conflicts

On the probe neighborhoods there is an explicit cheaper calculation. For each payload block and pair write $`X_{\alpha t},Y_{\alpha u}`$ for the increments above the zero lengths on the two chains. Let $`a_\alpha`$ be the whole mode score at all zero lengths. Pool the first and second choices **separately** and take the maximum over endpoints, all zero-length mode values and the scores

```math
 C_{se}(t,u)+\max_{\alpha\to s}(a_\alpha+X_{\alpha t})
                        +\max_{\alpha\to s}Y_{\alpha u},
       \qquad t,u\gt0 .                                               \qquad (13)
```

At the baseline all such scores lose. At each probe the two indicated entries dominate both pools for the designated cell and come from the same mode. No other pair or cell can reach the selected value. These facts persist on open neighborhoods, so the entire gradient identity is reproduced. For the probe test, unused singletons stay at zero length. This costs $`O(D\log n+L)`$ even with all the item calculations included. Process one block and pair at a time, using a running maximum for each pool and for the final scalar. Even if all length lists of one pair are computed before pooling, the number of crossing item outputs is at most $`O(n\max_c(p_c+q_c))`$ once each list is complete, with just one unfinished sorter. In the displayed parameters this is $`O(D)`$. The resulting actual split therefore permits peak $`O(D)`$ by the same cut identity.

But raise the two private lengths in **different** modes for the same payload, with the same three-unit offset loss. The true base cannot beat the endpoints. Formula (13) still returns a positive gain. Thus even having the switched responses with the right shared matrix, on open cells arbitrarily near the tagged tie, can miss exactly the consistency across the two length choices. The pooled graph is a control on those cells only.

## 5. A priced obstruction to separated alternatives

Keep one matched pair of given sizes $`p,p'`$ per payload block, with the same sizes across blocks. Freeze all other chains at zero lengths by small private penalties. At the tagged row allow independent positive-length increments $X$ on the first chains, $Y$ on the second, and the interior prices $C$. Suppose a proposed final computation is a binary maximum reduction of alternatives

```math
                        A_j(X)+B_j(Y)+D_j(C).
```

Arbitrary nonlinear computation and sharing within each of the three price groups are allowed for free in this lower bound. Even a common affine output term can be absorbed. There must be at least $`Mpp'`$ alternatives and at least $`Mpp'-1`$ physical binary maxima in the reduction.

For each triple $`(\alpha,t,u)`$ with positive lengths give one unit each to $`X_{\alpha t},Y_{\alpha u}, C_{se}(t,u)`$ and zero elsewhere, at an arbitrarily small common scale. Keep all mode offsets and endpoints zero. The true value is three units. For two different triples, swap one of the three whole price groups so that both crossed rows have value at most two. Indeed if the two first groups differ, swap them. The second and third entries together uniquely specify the compatible first one. If the first groups agree, swap the second ones, since the first and third determine the second. A value of three requires compatibility. Any one separated alternative has unchanged sum across the two rows under this swap. Since it is bounded by the answer on both crossed rows, it cannot attain three on both original rows. Consequently there must be a distinct alternative per triple. In a binary max-only reduction DAG the connected part feeding the scalar with $a$ distinct source values needs at least $`a-1`$ binary nodes by counting edges, regardless of fan-out.

In the original uniform range this already costs $`\Omega_A(n^3/\ell^9)`$ on a single matched pair per block. The proof even applies on the fixed tagged refinements used here. The adjacent strict probes in Section 1 were needed for (9), not for this argument. If the terminal computation takes signed affine combinations **of earlier maxima**, the reduction need not have the separated form. Counting its formal expansion would overcharge physical work. This is the remaining gap for the original range.
