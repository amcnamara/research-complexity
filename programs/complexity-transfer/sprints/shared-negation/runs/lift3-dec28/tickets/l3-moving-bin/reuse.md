# What remains after removing every call

Use [the fixed source and the two count conditions](order.md#source-and-transport) at the [same physical comparison](activation.md#physical-comparison). Assume a transport into an interval missing the 127 cuts, or missing the one cut in the total-count case. This is the case needed for any growing disjoint family of such transports. The following are implications, with **no assumed short-band lower bound**. Use $A$ ordinary positive gates, $m$ calls and

```math
                B_0=A+O(mP^2+P^2)
```

for the separate counts. Take $`B_0=A+O(P^2)`$ for total count. These prices include [the substitution](order.md#what-a-transport-would-compute). In either case, if the source only required correctness on $[a,z]$, first clip the new circuit by the two positive $R$ thresholds to get the two tails on its profile. The permission inputs and the original prefix remain free.

## Return at the identical order and width

Suppose at each call some **marked** count of a free control is retained within a quarter. All total weights and all other counts may change arbitrarily. Use $r$ marks per block and denote the fixed alphabet by $`q_*=2^{32784}`$. There is now a **single** positive decision for the original two tails, with no restriction on the marks, of size at most

```math
       O\big((4^r+q_*^{2r}+1)^b\,(B_0+P^2)\big),                  \qquad (10)
```

where $b$ counts free large blocks, one or three. In particular, if this price fits $`S=P^8`$, a hard original band at $S$ precludes such a transport. With $`B_0=O(P^{8-\epsilon})`$ for fixed $`\epsilon\gt0`$, choose $`r=\lfloor c\ell\rfloor`$ for sufficiently small fixed $`c\gt0`$. Then (10) is $`o(P^8)`$ and the number of tolerated changes of **marked** permissions grows. These are ordinary circuit gates. There is no purchase of a candidate $S$-gate oracle at each call.

**Proof.** In the erasure proof prescribe the opposite extremes just at the marked counts. Every query still misses. The circuit is valid with each marked block prescribed wholly low or wholly high, and **all other permissions and counts arbitrary**. Remove one such prescription at a time. All recodings below preserve the other prescriptions.

At a reserved socket one may independently permute the names on each of its two cycle edges, applying the same permutation at the other endpoint. The cycles are private to their owners. Eliminate the cell parity trees as in [the common-rank proof](order.md#one-opposite-profile-contains-a-parity-cube). The change preserves success and all ranks because the owners are wholly in their groups. This is a permutation of the permission input wires at the same physical sites. It changes neither the actual fixed group nor any link or charge. Independent choices on the marked owners are simultaneous.

* **To use a low prescription**, for each marked position choose one of the four corners of the zero-one square and permute it to the marked position. Then delete the marked permission. Take the OR of the given test over those $`4^r`$ maps. Each map can only lower both the predicate and the rank relative to the unmodified input. Thus on the required negative tail all tests reject. At each socket one can choose a missing corner, or if none is missing, delete any one. In the latter case its column equals the sum of the other three, including the socket total, all other marginals zero. Local projected spaces and feasible demand values are unchanged. Hence there is one simultaneous choice preserving rank and success, which accepts on the positive tail.
* **To use a high prescription**, for each mark permute any chosen incident pair to the mark, then enable that permission. AND over those $`q_*^{2r}`$ maps. All positives on their upper tail are preserved. For a negative on its lower tail with every marked socket nonempty, one simultaneous choice of already present tuples preserves failure and rank. This argument alone misses some negative inputs. A positive test $J$ for nonemptiness at all marked sockets detects when the next clause can be omitted.

### When a marked socket is empty

In this case the free block $B$ itself fails. The branch using it can be inactive even on a positive. To use the high prescription add to the AND the clause

```math
                      J\lor T(x^{\rm off}).                       \qquad (11)
```

Here $T$ is the given test on that prescription. In $`x^{\rm off}`$ keep just the marked permissions in $B$, all others there off. These isolated enabled tuples have no enabled neighbor along the owner cycle. They therefore have zero coefficient even **inside their own group**, by a cycle cell equation and the choice of distinct owners. The block fails, with zero projection and zero demand. If $J=0$, this replacement preserves the global sign.

To restore the rank, use the original $`r_B`$ of [the group calculation](activation.md#one-installation-many-permissions). With prefix unchanged the new rank is exactly $`R-r_B`$. Indeed the old group has a point with the entire task zero by the omitted stem. Its slice at zero task projection has dimension the kernel dimension. A zero projection forces zero demand by the unit functional. Any point of that slice can use the zero task internally with exactly the same outside and boundary, and conversely the replacement adds no possibilities except those already present with zero task. Thus the slice is precisely the new group hull, also for a group meeting other demands. On canonical words the active constraints are affine and unused vertices with padding contribute independent factors. This proves the dimension assertion even in groups that do not meet a mark.

Use prefix length $`\min(N,j+r_B)`$ in (11). Its bits are positive thresholds computed in $`O(P^2)`$ gates. On the old band the length is legal without saturation since $`R\ge j+r_B`$. The latter follows from the same kernel equality, since the untouched padding alone contributes $j$. On an upper tail saturation still gives at least $N$. On a lower tail the new rank is at most $R$. Hence (11) accepts whenever needed and rejects every remaining required negative. It works even for an isolated source, where an empty socket already precludes a positive. No complements of $J$ or of any guessed slot are used.

Induction gives (10). For a canonical joint source on all its exact words, the same one test now solves the **whole** active cube with any compatible exterior padding by shifting into that bin. In detail compute the active and exterior rank contributions from [the fixed template](../l3-certified-windows/translation.md#restoring-a-fixed-template). Select the old rank bin of width $g=z-a+1$, indexed from zero. For bin start $u$ feed the prefix whose bits are the exterior thresholds shifted by $a-u$. Mask by the bin flags, using one copy of the test and $`O(P^2)`$ gates for thresholds, flags and wiring. Saturation is harmless by $`F\le a`$ and $`z\le N`$. Positive guards for compulsory and forbidden pins restore both generated closures. For an isolated test the same construction covers just its isolated cube and the two generated closures, or one can use [the three-test accounting](activation.md#what-each-price-buys) if all three are available. The NOT price is $`\ell-\log_2 g+O(1)`$ for $`1\le g\le\ell`$. This claim about the installation does not cover the rest of the residual.

## Return with arbitrary relabelling and linear changes

For either of the full count conditions in [the source definition](order.md#source-and-transport) one may still retain a substantial part of the arbitrary task. For some fixed $`c_1\gt0`$ the price $`B_0`$ now suffices **separately** for each binary target span problem with $n$ columns, at most $h$ nonzero matrix entries and

```math
                  n+h\le c_1 P/\ell^2                             \qquad (12)
```

on any interval of at most $g$ consecutive Hamming weights. All constants, including the column matrix and its target, may be fixed before the circuit. The same positive circuit on the opposite profile is used by wire substitutions. The source of this implication is a transport on the single full permission band with its prefix. It need not work uniformly on unrelated installations.

**Routing.** Select $B$ and the other controls as for [the tree](order.md#one-opposite-profile-contains-a-parity-cube), imposing the required low and high counts, including the marks. After deleting marked sockets one can still use an expander of linear order. For completeness, if the original order is $J$ with expansion $`\sigma`$, prune nonempty sets of size at most half the remainder with outgoing edge count less than $`\sigma/4`$ times their size. Deleting $o(J)$ vertices of bounded degree first costs $o(J)$ edges. If the pruned union first reaches $J/4$, its size is between $J/4$ and $5J/8$. Its original boundary is at most $`o(J)+5\sigma J/32`$, contradicting expansion. Thus the remaining graph suffices.

For a nonconstant span predicate keep independent equations and their right sides, using consistency at top. Make the [subcubic affine network](../l3-review-band/review.md#three-monotone-comparisons) with one unary permission for each column (even for an unused column), equality trees to split its occurrences, and parity trees for the checks. A unary permission allows zero always and one exactly when the input is on. Put more than the group bound many equality vertices between each such leaf and its first branch or free end. Subdivide to make a simple guest if needed. Apply [elementary routing](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#elementary-routing-bound-used-in-1) at `af686a76aa49bc666b7b97768c3ff778afc47d3c` in the remaining socket expander. The size including delays is $O(n+h)$. The walks occupy $`O((n+h)\ell)=o(P)`$ sockets. Thus all choices of opposite density and marks away from the used sockets are still possible. Pin unused labels on each used socket to zero, meaning its tuple has symbol zero there. At each unused socket permit its zero tuple, with extra permissions according to the profile.

Each solution of the checks gives a coherent tuple selection. Conversely at demand one each socket has odd total. Extract the marginal of symbol one on each active edge. The two ends agree and an odd sum preserves every local affine equation. Hence even with all permitted extras the answer is exactly the source span predicate. This is the [reviewed marginal argument](../l3-review-band/placement.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5`.

### One unit of actual rank per logical permission

The direct-task realization needs a further step beyond counting one raw port. In a group containing such a leaf take the initial segment of the equality path up to the first edge leaving the group. There must be an exit before any branch. For a newly permitted one, add the difference toggling **both** coefficient positions at the leaf (the zero and the one tuple) and both along this initial segment. The two totals cancel. The active marginals of symbols zero and one both toggle, unused marginals remain fixed, and every internal match holds. Even a socket with a demand edge has unchanged total. In the physical split group eliminate the cell trees as in the parity proof. The first cut has a separate coordinate for each of the two toggled symbols. With the permission off the symbol-one marginal vanishes all along that segment. Thus this direction is new in the actual projected boundary. It is independent of other permissions even when two segments start in the same group or paths reenter. Conversely fixing a tuple coefficient to zero imposes at most one equation before projection. No other group sees the change. This proves the exact rank increase on successes **and** failures. A change to the list of an unused socket during the calculation would invalidate this argument. Those lists have been fixed already.

At zero exterior prefix the rank is therefore $`R_0+|x|`$ on the new logical bits, with $`R_0+n\le F`$. To test weights $[u,u+d-1]$ with $`d\le g`$, use the very same prefix length $`a-R_0-u`$ for all inputs. This lies in $[0,N]$ and sends all required weights into $[a,z]$. Success and failure have the right signs. Only constants and wires are substituted into the erased circuit. This proves (12).

### Literal price back on the two full closures

Let $M'$ be an allowed smaller host length with $`8M'\le c_1P/\ell^2`$ and $`1\le g\le M'`$. Use the [port matrix and padded receiver](../l3-certified-windows/plateaus.md#single-decision-if-the-packing-fails) at `4569bdde7ae25970862d40225bc4b9f29a3c50fb`. At a receiving vertex $u$ give port $z$ the column $`c_u e_*+\sum_{e\ni u}e_{e,z_e}`$, with its prescribed charge and common edge-address coordinates. A row sums to the target $`e_*`$, while the covering tables together with value one at $`*`$ annihilate all the negative columns. Take $2M'$ zero columns and the single interval $[2M',2M'+g-1]$. There are at most $5M'$ nonzero entries, so (12) applies. With $`t=\lfloor |x|/g\rfloor`$, feed $2M'-tg$ high padding bits. Compute the thresholds by triangular counts and select $t$ by one flagged binary search as in the cited receiver. One erased copy suffices, with

```math
\begin{aligned}
    k' &= \lceil\log_2(1+\lfloor M'/g\rfloor)\rceil,\\[0pt]
    s' &\le B_0+M'(M'+1)+4(2^{k'}-1)+2M'+1 .                      \qquad (13)
\end{aligned}
```

No signed decision is included in $`B_0`$. The true size at the receiver is what matters. At $`M'=\Theta(P/\ell^2)`$ and $`B_0=O(P^{8-\epsilon})`$ for fixed $`\epsilon\gt0`$, (13) meets the literal $`(M')^8`$ cap. At $`B_0=O(P^8)`$ it meets every fixed degree above eight, with no automatic claim at eight. Check (13) directly if the overhead is closer to the cap. In particular a transport whose own work and prefix comparisons take $`o(P^8/\ell^{16})`$ already suffices for eight. The same calculations replace eight by any fixed exponent above two with the corresponding logarithmic loss and threshold.

For all sufficiently large supplying orders the conclusion applies at every sufficiently large receiving order by inverting the scale with a large enough constant. For an infinite subsequence take a corresponding subsequence. The two logarithms of the lengths have ratio tending to one. With $`g=\Theta(\sqrt\ell)`$ or $`\Theta(\ell)`$ this gives the two upper targets on the **full** receiving host. Every slower unbounded width through $`\ell`$ saves $`\log_2 g-O(1)`$ NOTs. This would follow from a count-preserving reduction able to avoid the cuts within these budgets. It is not inferred from an arbitrary small packing of hard intervals.

## Returning to an affine-rank band at smaller scale

One can also recover **one positive decision** on an arbitrary old band of a smaller installation, allowing every control setting. For a group with nonempty hull $`S_i`$, use the columns $`(e_i,z)`$ for $`z\in S_i`$ with the same coordinates on common crossing edges, and target $`\sum_i e_i`$. A matching assignment gives a sum, and any successful sum takes an odd number of points per group. The affine hull condition makes each resulting assignment valid in its group. This test is correct on both closures by the [original column interpretation](../l3-certified-windows/bypass.md). Its number of possible columns and nonzero matrix entries are linear in the receiving length since group sizes are bounded. Columns are enabled by positive point flags.

Take one fixed $C$ larger than the maximum number of **possible** points per group. Give group $i$ additional zero columns enabled to count

```math
               C(1+\dim S_i)-|S_i|.
```

This quantity is nonnegative and increasing on nonempty hulls. A strict inclusion adds at least one dimension and at most $C$ points. Use threshold flags by constant-size local monotone enumeration, zero on the empty list. Guard nonemptiness separately. Thus total enabled count is exactly $`C(\#\text{groups}+R)`$ on nonempty inputs. A rank band with endpoint difference $d$ uses $Cd+1$ consecutive weights. At a sufficiently small constant times $`P/\ell^2`$, (12) supplies such a test for $`Cd+1\le g`$. All flags and guards cost $O(M')$. Clip by the two raw rank thresholds at $`O((M')^2)`$ to get both tails, with the isolated or joint template just a further restriction. This gives one positive circuit on the changing-control band even at the original comparison degree under the slack just stated. The scale and constant change of width here are explicit. The same-order result (10) makes neither change.
