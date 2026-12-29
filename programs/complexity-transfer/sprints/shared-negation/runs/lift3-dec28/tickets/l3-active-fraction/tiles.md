# A matching bank on simultaneous switches

**Constructive test of [the grid bounds](spread.md).** The same $`R=\prod_i r_i`$ control vectors and $`h=\Theta(P/\ell)`$ data steps give sharp prices for the widths $`K_i`$ of individual hits. The construction rejects the entire negative closure, covers the grid positives and works on a larger restriction below. It also has a different, cheaper decoder which can ignore the hit widths. No positive layout or weight index is supplied.

## A paid predicate on each cell

Keep [the placement](spread.md#a-hard-product-inside-the-controls), including all three large permission tasks and the hard product. Fix $`C_R`$ to bottom. Now allow arbitrary $`C_L`$ permissions at a set of $`O(P/\ell)`$ selected weights, including top and the weight of a coherent row. Use actual signed $`C_L`$ success on those weights. Require all physical ports fixed to one by the installation with these permissions and $Q$ free. Call their conjunction $I$. Keep an even number $h$ of small tasks, pinning any leftovers to top.

Here is a positive test $J$ on the large carrier $Q$. Fix a logical edge labeling and a matching of linearly many logical edges, available by greedily using disjoint edges in the socket cycles. On the other edges keep the prescribed labels. At each unmatched socket require its prescribed tuple. At each matched edge OR over the common labels, ANDing the corresponding two endpoint tuple permissions with the other incidences at their prescribed labels. Conjoin all requirements. This costs $O(P)$ gates with the fixed alphabet. It implies success, permits independent choices on the matching and covers the entire nested grid built around the prescribed row. Removing an entire socket defeats success. There can be linearly many other permissions, enabled independently in the different control sets. The lower argument applies to every choice of base row, with the same order estimates.

Partition the $`r_i`$ possible prefix lengths into $q$ consecutive bands as equally as possible. On all raw words use the **counts** in the same sets of ports, whether or not their enabled subsets are prefixes. Denote the zero-based band indices by $`p_1,\ldots,p_d`$. These are positive unary observations by quadratic counting. They do not test the labels.

Use [the paid two-layer propagation](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/control.md#a-law-that-defeats-global-positive-coverage), interchanging the roles of $`C_L`$ and $Q$ in the large signed test. Split the small tasks evenly into early and late. Form one conjunction of early successes per late socket index, distributing the tasks in nonempty groups. In each late task permute these group guards around the sockets. Gate every tuple permission at a socket by its assigned guard. The rotation can use the signed large-task choices, and add an extra cyclic shift $`\sigma(p)`$, for example the sum of band indices modulo the number of sockets. One failed group then empties a socket of **every** late task. Odd total there is impossible. On all early successes every late test sees the actual permissions. The conjunction of the propagated late answers is exactly the small product.

Choose one common data rank $s$ as in [the signed controller lemma](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/control.md#select-signed-information-once). Add the selected-weight ordinal for $`C_L`$ to the bin of the small-task inputs. The latter counts every early permission with weight equal to the cube of the fixed alphabet size, and each late permission once. This bounds overlap inside one late test for **every** rotation. Thus the score, with $H$ levels, does not depend on which band vector is being tested. Use a fixed logarithmic clipping width, and fix the constant fractions of small tasks and selected $`C_L`$ counts sufficiently small that

```math
              H=\Theta(P/\ell),\qquad H\le M/8 .
```

This is possible uniformly for $`1\ll g\le\ell`$ since the widths, alphabet, arity and gate constants are fixed first. Shrinking the positive packing fraction retains $`\Theta(P/\ell)`$ small tasks and all lower estimates.

For each shift and score $j$ the [positive simulation on that score only](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/mixed.md#restrict-a-few-arguments-instead-of-computing-large-compensation-lists) costs $`O(P^5 H)`$. Write $`G_{\sigma,j}`$ for the resulting positive test of $I,J$, the selected count, actual $`C_L`$ success and propagated successes. If the control count is unselected the contribution is zero at its true score. Any acceptance **at its own score** supplies a successful installation below the raw word. This is why all of $V$ is rejected even with arbitrary extra ports. On the grid, $`C_L`$ is at top and $J$ holds, so the answer there is exactly the data decision. More generally the test covers arbitrary successful small permissions, any selected $`C_L`$ success and every $Q$ passing $J$ with the fixed ones present. It does not cover all $X$.

## Let incomparable cells stay off

Write $k=d+1$, $`n_1=\cdots=n_d=q`$, $`n_k=H`$. The observed point is $`v=(p_1,\ldots,p_d,s)`$, with zero-based indices. For every cell $u=(p,j)$ emit

```math
 L_u=[v\ge u],\qquad
 B_u=L_u\land\bigvee_{i=1}^k[v_i\ge u_i+1],\qquad
 A_u=B_u\lor(L_u\land G_{\sigma(p),j}).
```

All comparisons are positive unary cuts. At the true point the only possible hit is the matching cell. Strict predecessors have **both** bits one. Incomparable cells and all other cells have both bits zero. The veto is not a condition on one global lexicographic index. With multiplicity $`w_u`$, the exact counts are

```math
 b(v)=\sum_{u\le v,\ u\ne v}w_u,\qquad
 a(v)=b(v)+w_v G_{\sigma(p),s},\quad p=(v_1,\ldots,v_d).
```

At the last positive all other cells have already fired. With unit multiplicity the difference is only one, which fails the linear target as soon as $`Hq^d-1\ge M`$. A family with that dilute last hit can be tested at all small permissions present and all controls at maximum, taking all $`C_L`$ permissions present as well. On this word $I=J=1$.

### Linear activation

Let $`l=\log_2 g`$ and put

```math
 q=\left\lfloor\left(\frac M H\left(\frac l{8k}\right)^k\right)^{1/d}\right\rfloor,\quad
 \lambda_i=\frac l{2k n_i},\qquad
 \tau(u)=\sum_i\lambda_i u_i,\qquad
 w_u=2^{1+\lfloor\tau(u)\rfloor}.
```

Eventually $`q/l\to\infty`$, all $`0\lt \lambda_i\le1`$, and $q$ is at most polynomial in $`\ell`$, far below the available $`r_i`$. Each term is between $`2^{\tau(u)}`$ and twice that. Therefore

```math
 \begin{aligned}
 \sum_{u\le v}w_u
 &\le 2\cdot2^{\tau(v)}\prod_i(1-2^{-\lambda_i})^{-1}\\[0pt]
 &\le 2\cdot2^{\tau(v)}(4k/l)^k H q^d
 \le (M/2)2^{\tau(v)} .
 \end{aligned}
```

The middle inequality uses $`1-2^{-x}\ge x/2`$ on $[0,1]$ by concavity. The last uses $`k\ge2`$. Thus $`b(v)/M\lt w_v`$ at every cell, **including** the last. Since $`\tau(v)\le l/2`$, $`T\le M\sqrt g/2=O(P)`$. For any slot, a hit on the grid requires one particular band per control, hence

```math
 K_i\le\prod_{a=1}^d\lceil r_a/q\rceil
   =O\left(\frac{Rh}{M(\log_2 g)^k}\right).
```

This matches (1) of [the lower test](spread.md#quantifiers-and-bounds). In particular the extra power of the logarithm per independent direction in that bound is real for this notion of locality.

### Quadratic activation

Instead take $`q=\lfloor(M/(4H))^{1/d}\rfloor`$ and $`w_u=2`$. Then $`q\ge1`$, $`T=2Hq^d\le M/2`$, and two hits at the selected positive cell exceed $`1+(b/M)^2/8`$. Every slot satisfies $`K_i=O(Rh/M)`$, matching (2) of the lower test. When $`g=\ell`$ this allows a constant fraction of all control vectors. This example uses the sparse coverage of controller weights and a global witness on $Q$. It is not an all-laws construction.

## Shared gates and two receivers

Copying a signed-cell simulation into each of the $`q^d H`$ distinct cells costs $`O(P^5 H^2 q^d)`$ binary gates. Instead use one copy per **shift and score**, shared by all band vectors inducing that shift. The number of possible extra shifts is at most the number of small sockets, $`O(\ell)`$. Thus the joint price is

```math
 O\big(P^5 H^2\min(q^d,\ell)+P^2+kq^dH\big)
       = O(P^7/\ell)=o(P^8).
```

The estimate includes every cell guard and the two counters at length $T=O(P)$. Taking copies at the output incurs no new producer gate. The separate-copy bound itself is $`o(P^8)`$ for each fixed $d$, since $`Hq^d=O(M(1+\log_2 g)^k)`$. This calculation charges every use of a signed parameter via its positive simulation on the indicated cell. No raw complement is free. Exact hit concentration, sharing across shifts and the tested lower premise are separate issues.

The [count-only receiver](order.md#full-decision-at-the-literal-price) gives the stated respective bounds $`O(M\log_2(1+g))`$ and $O(M)$ on levels. There is also a decision-only bypass on the **same restriction**. Select the single sum

```math
            R_0+s+\sum_i p_i .
```

Its $`m_0+H-1+d(q-1)`$ levels suffice. Build positive cuts by repeated binary sums and decode the summands by lower guards at each selected sum. OR the $`G_{\sigma(p),j}`$ gated by their recovered flags, then combine with both regional wires. The padded tree uses exactly the ceiling log of the level count in NOTs and at most four times the padded level count in gates. All sums, splits and the final wiring add $`O_d(P^2+q^d H)`$ gates beyond the shared positive cones and the $`O(P^{7/2})`$ regional work. This reaches $`\ell-L+O(1)`$ NOTs. Under the three premises the hard product alone forces $`\ell-L-O(1)`$ for any exact answer there. Thus no unrestricted lower improvement follows from the activity obstruction.
