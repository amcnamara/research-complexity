# Charging the cost of pruning before separation

**Actual fixed points.** On the [carrier layout](carrier.md), the checked coefficient survives on words already closed under any fixed width of partial assignments. One can simultaneously include every connected region of any specified constant times logarithmic order. All gates used to justify this transfer are counted. In contrast, pruning can destroy the hardness of a *specified* pack once the domains cover each whole piece. The order of the quantifiers matters.

## Which tests are applied

Use a downward closed catalogue $`\mathcal I`$ of sets of host edges, containing all stars, with maximum cardinality at most $`w=\lfloor\xi P\rfloor`$ from [the carrier](carrier.md#partial-assignments-with-a-movable-exception). In the definition of $`T_w`$ use only domains in $`\mathcal I`$ for restrictions and extensions. Write $T$ for this operation. Set

```math
M=\sum_{I\in\mathcal I}2^{|I|}.
```

We have $`T_w\le T\le\mathrm{id}`$, $`T^2=T`$ and monotonicity as in [the test](carrier.md#the-test). Every row below the input survives, and no new row appears. The map $T$ costs at most $`4M^3`$ binary monotone gates.

Indeed, start one bit for each partial assignment. AND the input bits of all the stars completely covered by that assignment, using the tuple it specifies at each such star. For each assignment and each comparable domain require at least one matching assignment surviving on that domain, using restrictions in one direction and extensions in the other. AND all those ORs with the assignment's previous bit. During one round there are at most $`M^2`$ ordered assignment pairs to feed the ORs and at most $`M^2`$ requirements to AND. After $M$ simultaneous rounds all possible strict deletions are exhausted. The result is the greatest family since every valid family persists by induction and the fixed point is itself valid. Output the bits for the full stars. Initialization uses at most $`M^2`$ gates. All domains, pairs and their incidences are fixed before the input.

For example, the following can be included in one catalogue with $`M=P^{O(1)}`$.

* All edge sets up to an arbitrary **fixed** cardinality.
* The incident edges of each connected set of at most $`b\ell`$ vertices in the whole host, where $`\ell=\log_2 P`$ and $b$ is any fixed positive constant. At order $s$ there are at most $`v4^{2(s-1)}`$ such sets by traversing a spanning tree twice. Each contributes at most $`3^{4s}`$ to $M$ including all its subdomains. One may include a bounded number of arbitrary extra edges per domain, or unions of any fixed number of such sets.
* Any additional polynomial number of prescribed sets of $`O(\ell)`$ edges, including disconnected ones, with their subdomains.

In particular every surviving tuple can be extended over **every** listed region containing its star, with all covered vertices simultaneously obeying their surviving lists. This is a fixed-point test. It allows repeated use of one region to restrict another.

## Precomposition and the linear term

Choose the public core swaps in [the face construction](flag.md#removing-the-tested-positives) to avoid the prescribed crossing patterns for **both** uniform flag values. For each pattern the two forbidden events together have probability at most $`2\cdot 2^{-\delta r/2}`$, so one choice works. On a global row below a carrier image the flag must still be one.

Feed the circuit only words of the form

```math
y=T(\Psi(x)).
```

If $`x\in U_H`$, a supported row survives, and $`y\in X_*`$ by inclusion under the original image. If $`x\in V_H`$, then $`y\in V`$ by downward closure. Every odd component of every witness still uses the fixed expander $J[Q]$ and all its edges by [the compulsory vertex proof](carrier.md#a-fixed-linear-set-of-compulsory-vertices-after-pruning). Thus $`y\in Y_*`$. In fact the linear-width distributions there are supported on the surviving lists. At every interior of the transmitting path there is a surviving tuple with flags zero and at least two unused positions. Original witnesses with their independent toggles still cover $y$. Every star remains nonempty, including those in the carrier by the domain strategy. The optional uniqueness filter still misses these negatives.

The input seen by the circuit now satisfies $T(y)=y$. No free oracle or auxiliary knowledge is supplied. Write $`Y_T=T(\Psi(V_H))`$. Take $X=U$ or $`X=X_*`$, and write $`s=C_k(X,Y_T)`$ with $`L=2^k`$, or $`s=J_m(X,Y_T)`$ with $L=m$. Use [the same optimized gate model](price.md#optimization-and-cost-convention). A circuit for the tested sets precomposed with the one shared network for $T$ and the wiring for $`\Psi`$ solves the source at size at most $`s+4M^3`$, with the same NOTs or ranks. By [the source comparison](price.md#lower-bound-on-the-source),

```math
\log_2(2s+8M^3+1)\ge c(\ell+P/L). \qquad (1)
```

There is also a direct lower $`s=\Omega(P)`$ **without** this additive cost. Fix even one negative $`y\in Y_T`$. For every $`z\in Q`$ the address with sole exception $z$ and flags zero survives at all the other stars. Adding its tuple at $z$ gives a positive differing in just one bit. The bit was absent by negativity. The new positive lies in $`X_*`$ since $z$ is outside the core and every supported row uses one common flag by the path and tree constraints. Both values avoid all anchoring patterns. This gives $`|Q|=\Omega(P)`$ distinct essential input bits for **one** negative. The input and attainable-rank counts of [the price proof](price.md#lower-bound-on-the-source) give $`s\ge |Q|-1`$ for ordinary circuits or $`3s+3\ge |Q|`$ for joint ones.

If $M$ is polynomial, $`\log_2(2s+8M^3+1)=O(\log_2(2s+1))`$ by the linear term. Consequently **both** lower bounds (2) of [the price proof](price.md#optimization-and-cost-convention) hold on these actual fixed points, with constants depending on the catalogue size exponent. The original cap is exactly $`P^8`$. The source comparison allows the polynomial preprocessing overhead and retains the same coefficient. The same proof works with $`T(\Psi(U_H))`$ as the positive test for (1), while the direct linear term here uses the larger positive sets $U$ or $`X_*`$.

For all domains of size at most $d$ with $`4\le d\le w`$, a general estimate is $`\log_2 M=O(d\log_2(eP/d))`$ by the binomial sum. At the same cap (1) gives

```math
L=\Omega\!\left(\frac{P}{\ell+d\log_2(eP/d)}\right),\qquad
k\ge\ell-\log_2\!\big(\ell+d\log_2(eP/d)\big)-O(1)
```

in the respective models, using the second inequality for the circuit model. This is a loss of at most $`\log_2 d+O(1)`$ NOTs compared with the checked bound. At linear width it need not give more than a constant rank lower bound.

## Changing the catalogue changes which pieces suffice

Fix any one polynomial catalogue above. In the [packed comparison](price.md#where-the-improved-coefficient-is-lost) choose $`t=\lceil C\ell\rceil`$ with $C$ sufficiently large that the lower bound from one successful comparison exceeds $`P^8+4M^3`$. This is possible since the source piece search bound is exponential in $t$. Precomposition works even when we demand rejection only on $`T(\Psi(B_\Pi))`$. The same descent on this pack gives $`\Omega(P/\ell)`$ ranks or $`2^k=\Omega(P/\ell)`$. For the upper, the modified [monotone decoder](carrier.md#force-the-bit-only-after-adding-all-carrier-equations) on a pruned image returns a subword of its original source word. The set $`B_\Pi`$ is downward closed, since the same witness still works. The packed construction therefore still separates at the exact cap, including the linear decoder cost. On this pruned test with $X=U$ or $`X_*`$ we get **both** sharp prices

```math
K_8=\ell-\log_2\ell+O(1),\qquad
\min\{m:J_m\le P^8\}=\Theta(P/\ell).
```

Now keep **that same pack** fixed and enlarge the catalogue. Include all edge sets of size at most six and for each part the union of its full host stars and the first request, with all subdomains. This is still polynomial, since the parts have order $`O(\ell)`$, though the exponent can change. Write $`\widehat T`$ for the stronger test. The next argument also holds with all domains of size at most $w$.

For $`x\in B_\Pi`$ choose a part containing an odd component of a covering witness. In the strategy on $`\Psi(x)`$ no surviving assignment can give the first request flag one. Suppose otherwise. Restrict to that edge. On any two flag edges in the same surviving assignment the values must agree. Restrict to the pair and retain the **destination** while moving the current edge towards it in the flag tree. At each internal vertex extend to include its whole star, then restrict to the destination and the next edge. This takes at most five edges at once and preserves the current value by equality. Thus an initial disagreement is impossible.

Extend the single flag-one assignment over all the stars of the chosen part together with the first request. Every attachment in the part must now have flag one by the pair argument. All these source tuples must belong to $x$, with common internal edge addresses. Summing over the odd component contradicts the witness. If using all domains up to $w$, these part domains plus the request fit for all sufficiently large orders.

It follows that on $`\widehat T(\Psi(B_\Pi))`$ a simple OR separates against **all** positives. Take every carrier port violating (1) of [the carrier construction](carrier.md#force-the-bit-only-after-adding-all-carrier-equations) and every port at $o$ giving the first request one. Any supported row either has a violation or forces the request one by summation. No tested negative has either type of port. This costs at most $P$ binary gates with one rank and zero NOTs. The direct linear lower above still applies. Thus these more heavily pruned images have optimum $`\Theta(P)`$ even for monotone separation.

This is a limit for the specified pack. Increasing the constant in the piece size **after** the polynomial pruning test is fixed gives a new pack restoring the original lower bound. The fixed host and all its port prices are unchanged throughout. No claim of a better coefficient on the entire residual problem follows from these fixed-point tests.
