# What the full price does exclude

**PRODUCT · circuit · candidate.** There is a direct use of $`t=\delta_{P^5}`$ which rules out [the adverse laws](placement.md) wholesale. It also rules out any substantial mass on much larger collections of successful or failed masks. This gives a smaller sufficient domain for the all-laws mean inequality. It does not produce a full separator by itself.

## Sequential removal and the two gate allowances

Use [the fixed experiment and notation](orders.md#budget-and-target), including the reviewed residual $`X,Y`$ and $`D=\Delta+Pt\ge vt`$. Consider any sequence of positive bits $`A_i,B_i`$. Start with $`X,Y`$. At stage $i$, require $`A_i=0`$ on all remaining negatives and $`B_i=1`$ on all remaining positives. Remove the positives with $`A_i=1`$ and the negatives with $`B_i=0`$. Write $`X',Y'`$ for the final sets. For one positive test $H$ on raw data at the end, work backwards from $H$, wrapping each successive answer $G$ by

```math
 A_i\lor(B_i\land G).
```

The answer agrees with $H$ on the remainder and is correct on both removed parts, including when a later stage would have misclassified an earlier deletion. Let $C$ count the joint producer and two gates per stage. All gates here are positive. Simultaneous tests sound on the whole original sign can just OR the first bits and AND the second.

**Inside the price.** Let $`C+s'\le s=P^5`$. For any laws $`\mu,\nu`$ let $`\alpha,\beta`$ be the removed masses. Taking $`H=0,1`$ shows $`\alpha,\beta\le t`$ separately, with no factor for the number of stages. This holds even for a choice of stages made after the laws are known. If $`t\lt1`$, let $`\mu',\nu'`$ be the normalized remaining laws and let $`t'=\delta_{s'}(\mu',\nu')`$. For every $H$, with conditional means $`p,q`$ on these laws, the wrapped advantage is

```math
 \alpha+(1-\alpha)p-(1-\beta)q
 =p-q+\alpha(1-p)+\beta q\ge p-q .
```

So $`t'\le t`$. Both signs in $Z$ have weights between $v$ and $P$. Removing mass $t$ on each side, including extra mass proportional to the remainder if needed, gives

```math
 \Delta\ge(1-t)\Delta'-(P-v)t,\qquad D\ge(1-t)\Delta'+vt. \qquad (23)
```

If $`\Delta'+(P+W)t'\ge W`$ holds on the reduced laws, then $`D\ge(1-t)W-(P-v+W)t`$. Using $`vt\le D`$ gives

```math
 D\ge\frac{v}{P+W}\,W(1-t). \qquad (24)
```

For $`t=1`$ this follows directly. In particular the same scales of width survive with a fixed factor and flooring. Equivalently, a violating pair at the scaled width supplies a violating pair on the remainder with the smaller positive-test allowance. The test of the remainder may use **every** raw coordinate again.

**Outside the price.** For a fixed removal independent of the laws, use the full $`s=P^5`$ on $`X',Y'`$ instead. Apply [the parent sampling and selector (5)](orders.md#full-physical-return) only to these sets, then wrap its residual output before the two final gates of the reviewed pair. No width factor is lost. An empty sign has the immediate constant answer there. For $`1\ll W=O(\ell)`$ one can afford $`C\le P^8/2`$, since all other costs including the reviewed pair and shared selector are $`o(P^8)`$. The same comparison also works with $s$ any fixed multiple of $`P^5`$. The count used throughout is the original physical count. In particular $`W=\Theta(\sqrt\ell)`$ or $`\Theta(\ell)`$ would still give $`\ell-L/2+O(1)`$ or $`\ell-L+O(1)`$ NOTs. This way of spending $C$ confers **no** mass bound based on $`\delta_{P^5}`$ if $C$ exceeds that budget.

## One positive pair for all permissions on a prescribed subgraph

Keep [the all-owner installation](placement.md#what-is-installed), with its anchor and core path and with the same padding pool. Free **all** tuple permissions at all sockets. Denote the vector of these distinct physical positions by $z$. Let $I$ be the fixed-one positions outside them and $J$ the fixed-zero positions, excluding allowed padding from $J$. Thus $I$ includes the baseline zero stars where required, and extra padding is optional. This gives a total cube at every padding choice. The exact answer there is feasibility of odd supported subsets at each socket with identical binary label marginals on every edge.

Fix a subgraph $H$ on all the sockets and on every edge outside $H$ fix a common label at both ends, say zero. Forbid tuples using any wrong fixed label. Add their permission positions to $J$ and remove them from $z$. The marginal on an omitted edge is now its required unit vector by odd totals. Connectivity of the **original** graph was used to require these totals. No connectivity of $H$ is required.

Given a tree decomposition of $H$ of width $a$, feasibility $`f_H(z)`$ has a positive circuit of cost

```math
 O(P D_0^{a+1}),\qquad D_0=2^{q^3},\qquad q=2^{32784}. \qquad (25)
```

Use as a local value any odd subset of the at most $`q^3`$ eligible tuples, with the positive conjunction of their permissions as its admissibility test. Adjacent values must have the same label marginals, a fixed compatibility table. A tree decomposition uses bags of at most $`a+1`$ vertices containing both ends of each edge in some bag, with a nonempty connected occurrence subtree for each vertex. Contract adjacent contained bags retaining the larger one. Root the tree. Each nonroot bag then introduces a vertex whose first occurrence is there, so there are $`O(P)`$ bags. For every bag assignment impose its local tests, consistency on internal edges and the conjunction of messages from children. The message to the parent is the OR over assignments agreeing with the specified values on the intersection. Connected occurrence gives exactly the possible extensions, by induction. Group by intersection before passing each message. Charge at most $`D_0^{a+1}`$ assignment entries per bag and per edge of the bag tree. Each unary permission test can be imposed just at the top occurrence of its vertex. All tests of static compatibility cost no gates. This proves (25).

The required two positive bits are

```math
 A_H=\left(\bigwedge_{i\in I}x_i\right)\land f_H(z),
 \qquad B_H=\left(\bigvee_{j\in J}x_j\right)\lor f_H(z). \qquad (26)
```

When $`A_H=1`$ the raw word contains a successful mask with minimal padding. Thus $`A_H`$ rejects every $V$. When $`B_H=0`$ the raw word lies below a failed mask with all padding, so $`B_H`$ accepts every $U$. They remove the **full upward and downward closures** of the corresponding successful and failed cubes respectively, including the words outside the cubes. The two bits share $`f_H`$. No recognition of the graph placement by the input and no opposite literals are required.

For any $`0\le\lambda\lt4`$, up to $`P^\lambda`$ prescribed layouts with $`a\le c_\lambda\ell`$ fit inside the price with $`s'=\lfloor P^5/2\rfloor`$ if $`c_\lambda\log_2 D_0\lt4-\lambda`$. At fixed width one may take a sufficiently small constant times $`P^4`$ layouts. Outside the price replace the two occurrences of $4$ by $7$, with $`C\le P^8/2`$. At positive-test degree $p$ or total degree $p$ the corresponding exponent allowance is $`p-1`$ for this cost term alone. The constants are fixed independently of the saving. In particular the disjoint path installation of [the observation obstruction](tradeoff.md) is covered in linear cost, with arbitrary permissions, arbitrary correlations and any number of failing pieces.

**Width boundary of this guarantee.** For any fixed polynomial degree $p$, take a single induced owner set of size $`\lceil C_p\ell\rceil`$ in the [direct packing](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. Keep the internal edges of its socket graph and no others in $H$. Outside sockets have the all-zero tuple permitted. This is a further restriction of the cube of (26) with all omitted labels zero. By odd totals the restriction is precisely the one direct task. Its treewidth is at most $`O_p(\ell)`$ just by taking one bag for the piece. Under [the three lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc` the middle boundary is at least a fixed positive multiple of $`C_p\ell`$, whereas any size $`P^p`$ monotone solution would give at most $`768\lceil\log_2(4P^p+2)\rceil`$. Choose $`C_p`$ sufficiently large. Either universally sound bit clearing its entire assigned sign there would solve the whole direct task. Thus one cannot remove **all** such permission cubes individually by these positive tests with a superlogarithmic width guarantee or even an arbitrary leading constant at logarithmic width. This concerns clearing entire signs. Large mass on only part of a sign can behave differently.

## Unknown active edges

There is also one pair of positive tests for a class of **unannounced** layouts inside the same installation. Use all permissions $z$ and the original $`I,J`$. Call an edge active when **some** enabled tuple at either endpoint uses a label other than zero on that edge. Let $`H_z`$ be the graph of such edges on the full socket set. Fix any path $T$ through all sockets in an arbitrary order, used only as an auxiliary parity computation. Its links need not be physical edges. For a fixed integer $`a\ge1`$ use $`O(P^{2a+1})`$ positive gates. The second test accepts all $U$ and rejects all downward changes of failed masks for which $`H_z`$ has treewidth at most $a$. The first rejects all $V$ and accepts all upward changes of successful masks for which $`H_z\cup T`$ has treewidth at most $a$.

The consistency method overlaps [the physical pruning calculation](../l3-minimal-faces/bypass.md#two-positive-computations) and [the hidden interfaces](../l3-minimal-faces/interfaces.md) at `1e0b9841b4de6db68597632f3439e74ff58ac086`. See also [Atserias, Bulatov and Dalmau, Theorem 1 and Definition 2](https://www.upf.edu/documents/220512456/220512632/abd07-k-width.pdf/552b7fef-6ac8-678a-5efc-77c6484f4580). Here we apply consistency directly to the **socket** relations, including a second system encoding the full odd obstruction. This gives positive bits for the price even when neither count nor the final regional bits offer any discrimination.

**Primal.** Use the same odd-subset domains as in (25) with every label available. Test equality of the full marginals on every socket edge. For the purpose of extending locally valid states, any inactive edge is redundant since both endpoints have the unit marginal at zero for any admissible values. There is no need to compute an absence flag for that edge.

**Dual.** Give each socket $u$ a bit $`b_u`$ and a private copy of a function $`s_e`$ to the binary field on the labels of each incident edge. Require $`s_e(0)=0`$. For every enabled tuple $`\tau`$ at $u$ require

```math
 b_u=\sum_{e\ni u}s_e(\tau_e).
```

Require the two copies to agree on every **active** edge only. Finally require $`\sum_u b_u=1`$ by carrying a bit along $T$ from initial zero to final one with successive updates by $`b_u`$. Both incoming and outgoing bits are included in the local state. If a path link is also a socket edge, impose both conditions on that pair. There is a fixed finite number of states independent of the order.

A global dual solution exists exactly when the primal fails. Indeed the primal asks for coefficients on enabled tuples with local sums one and incident marginals matching. Sum a system of equations witnessing inconsistency. The multipliers of local sums are $`b_u`$, those of marginal matching are the label values of $`s_e`$. Vanishing on each available variable gives just the displayed constraints and the right side must sum to one. Conversely these multipliers give such a contradiction. Subtracting $`s_e(0)`$ from all values on an edge and adding it to the two endpoint bits preserves the equations and the odd sum. Thus the normalization is free. Inactive edges now have no effect, and copies can be reset to zero there. Importantly a **failure** of any local dual check is a positive predicate. A violating tuple must be present, or unequal copies must be on an active edge, or the static checks already fail. This accounts for all dependence on the unknown graph.

**Cost and exactness.** Maintain entries for all assignments to at most $a$ sockets including the empty assignment. Initialize by the unary and pair conditions on those sockets. In each round require continued presence, presence of all restrictions and, for each additional socket, at least one locally legal extension with all restrictions of size at most $a$ present. Any global solution survives. At a fixed point, if the empty assignment survives and the effective graph has treewidth at most $a$, extend through the bags of a reduced decomposition as in (25). Start with the retained parent intersection, of size at most $a$. Extend one socket at a time up to bag size at most $`a+1`$. Even the last extension guarantees retained assignments on all outgoing intersections. Sibling subtrees share only already agreed vertices, so a global solution results. This applies to the reduced primal graph by redundancy, and to the dual graph including the path links. There are $`O(P^a)`$ entries and that many rounds suffice, since each nonstationary round loses at least one entry. One round uses $`O(P^{a+1})`$ binary gates by the finite-domain assumption. For the dual, implement absence throughout by exchanging AND and OR and using the positive initial failures and local extension failures. There is no NOT gate.

In (26) use presence of the final empty assignment for the primal in $`B_H`$, and absence of the final empty assignment for the dual in $`A_H`$. Global solutions always survive on their respective sides, so these replacements preserve the two required guarantees on **all** $`U,V`$. They clear the stated smaller classes by exactness on the effective graphs, then on the two closures by positivity.

At $`a=1`$ both full-price tests together cost $`O(P^3)`$, leaving the requested slack at $`P^5`$. At $`a=2`$ the $`O(P^5)`$ estimate may require a larger fixed multiplier in the price. At $`a=3`$ use the $`O(P^7)`$ cost **outside** the price for the literal cap $`P^8`$. No step bounds treewidth of an arbitrary residual input. The new application gives restrictions on putative low-price laws and a sufficient test on the remainder, while leaving unrestricted (1) open.
