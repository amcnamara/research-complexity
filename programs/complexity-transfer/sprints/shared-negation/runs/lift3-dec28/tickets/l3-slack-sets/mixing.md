# Removing the factor for a prescribed group

The [installation bound (3)](host.md#statement) can be strengthened to

```math
 n+h+\ell^2\le c_4 P/\ell^2                                     \qquad (20)
```

with a sufficiently small fixed $`c_4\gt0`$. This includes one prescribed eligible group carrying **all** permissions. Use the same range $`g\le C_0\ell`$ for a fixed $`C_0`$. This improvement changes the order comparison and the correlated test, with no further lower-bound premise.

## A collision estimate for allowed starts

Return to [the allowed terminal proof](../l3-joint-lists/support.md#route-to-a-set-without-specified-destinations) and [the mixing estimate](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#mixing) on a bounded-degree expander of order $N$. Suppose each vertex of a simple subcubic pattern has an allowed set of size at least $A$ for its start. Only degree-one vertices are required to stay at that start after trimming. The others can use the whole host. Let $K$ be the symmetric lazy walk, $`\pi`$ uniform, and $`\lambda\lt1`$ the constant norm bound on the mean-zero subspace. For any uniform start law $`\mu`$ on such a set,

```math
 \|\mu K^i-\pi\|_2\le \lambda^i\|\mu-\pi\|_2\le\lambda^i/\sqrt A .
```

The norm uses counting measure. For two **independent** starts with laws $`\mu,\nu`$ and independent walks, the probability of meeting at specified times $`i,j`$ is

```math
 \langle\mu K^i,\nu K^j\rangle
 =1/N+\langle\mu K^i-\pi,\nu K^j-\pi\rangle
 \le 1/N+\lambda^{i+j}/A .
```

Take the old $`t=O(\log N)`$ for pointwise mixing at $`t,2t`$. Summing over both times through $t$ costs at most $`(t+1)^2/N+1/((1-\lambda)^2 A)`$. The transient term is summable in **both** times. Bounding every meeting by $`1/A`$ would also multiply that term by the square of the walk length.

The actual walks have specified endpoints. Condition on all independent start choices. An outward half from either end of a length-$`2t`$ bridge is pointwise dominated by three times the walk from that end, by the kernel ratio at its midpoint and reversibility. In each forbidden meeting the two owners differ. For two half walks their edge seeds differ as well, since the two halves of the same edge may meet. Thus conditional probabilities of joint paths are bounded by nine times the product of the unconditioned laws begun at the specified starts. A terminal alone has length zero, with factor one. Integrating removes the other endpoints from the bound. The two remaining starts are independent, **even for a terminal and the opposite half of its incident edge**. Their allowed sets may coincide or overlap. This proves the forbidden-pair bound

```math
 9\left(\frac{(t+1)^2}{N}+\frac1{(1-\lambda)^2A}\right).
```

The [dependency and trimming proof](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#choose-and-trim-the-paths) is unchanged. Each event reads at most four start choices and two edge seeds. Each such variable influences a constant number of pieces, so the dependency degree is at most a constant times the pattern size. The elementary avoidance inequality applies at pattern size at most a sufficiently small constant times

```math
 \min\{N/\log_2^2 N,A\}.
```

The disjoint retained pieces allow the same median choice, with the original terminal always kept for a leaf. Length summed over all pieces is at most a constant times the pattern size times $`\log_2 N`$. This is a change to the local lemma estimate using the same walk, with no use of a stronger minor theorem.

## Charge the larger pattern

Here the core has $`N=\Theta(P)`$ and the prescribed terminals have $`A=\Omega(P/g)`$ available starts. Since $`g=O(\ell)`$, the walk term suffices. Equation (20) follows for the subcubic pattern including the large source. The used core and guest sites together with their immediate neighbors now number at most $`C_5 c_4 P/\ell`$ for a family constant $`C_5`$. There were at least $`\eta P/(2g)`$ usable controls per eligible group. Choose $`c_4`$ so $`C_5c_4 C_0\lt\eta/4`$. Thus even if all touched sites fell in one group there would still be at least $`\eta P/(4g)`$ unused controls there. The protected $`2W`$ high ports per eligible group, the tree and variable padding still fit. The exclusion is $`o(P)`$ before the tree. All local arguments giving (4) are independent of path lengths beyond the prescribed terminal.

Consequently the [single true branch](transfer.md#smaller-orders-literal-cap-and-sharing) works for $`p\le c_6P/\ell^2`$ with $`p\ge d`$ and $`c_6`$ sufficiently small. It suffices to take $`P=\Theta(p\log_2^2 p)`$ on all orders, or $`p=\Theta(P/\ell^2)`$ on a supplying subsequence. Equation (17) is unchanged. Now $`s=o(P^8/\ell^{16})`$ suffices for the literal smaller cap, including $`s=O(P^{8-\epsilon})`$ for any fixed $`\epsilon\gt0`$. The multiplicity condition $`h_e\le M/\ell^{17}`$ in the sharing argument suffices for a physical union of size $`P^8`$. A bare size $`P^8`$ for one fully shared branch still needs an extra estimate to reach $`p^8`$.

In [the pinned correlation test](correlations.md#one-fiber-with-simultaneous-pins) we can instead take $`m=\lfloor c_7P/(\ell^2 k^2)\rfloor`$ for a sufficiently small fixed $`c_7`$. Thus the rejecting count across arbitrary nontrivial splits is at least $`2^{\Omega_C(P/(\ell^2 u))}`$, or $`2^{\Omega_C(P/\ell^2)}`$ for balanced group splits. At $`u=\Theta(\sqrt\ell)`$ and $`u=\Theta(\ell)`$ the first exponent is respectively of order $`P/\ell^{5/2}`$ and $`P/\ell^3`$. These are bounds on the restricted decompositions only.
