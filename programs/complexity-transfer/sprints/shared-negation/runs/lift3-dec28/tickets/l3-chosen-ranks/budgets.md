# How the obstruction scales

Use the [same two closures and physical model](slopes.md) on the fixed ordered family. Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$.

## Prices in the basic range

For every sufficiently large order the [single selector](selector.md) is a full decision at $`O(P^6)`$ gates and at most $`\lceil\ell\rceil-17`$ NOTs. The [even-index version](signed.md) also meets these bounds. The [version treating one extra projected coordinate](changes.md#allowing-large-components-with-one-distinguished-bit) costs $`O(P^7)`$ with the same NOT bound. Thus all fit $`P^8`$ literally. The first two fit $`P^a`$ for every fixed $`a\gt6`$, the last for every fixed $`a\gt7`$. The constants do not depend on a desired saving. The results persist along every subsequence at those degrees.

On every basic placement and every selected fraction $`P^{-b}`$ for fixed $b$, the [necessary rank](forced.md) has exponent $`\Omega(\ell)`$ in base $P$, even allowing the full choice of histories and directed splits. The preceding price test would need exponent $O(1)$ to reach the lower endpoint, $`O(\sqrt\ell)`$ for the midpoint and $`O(\ell/L)`$ to gain even $`\log_2 L`$ at the indicated scale. All three rank bounds fail on this class of decisions. The obstruction here is stronger than the existence of one poorly chosen gate or one difficult layout.

## Larger placements

In the [placement with deletion](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-adaptive-histories/scaling.md#how-many-stages-fit) take fixed positive $`\eta,\xi,\beta`$ with $`\beta+2\eta+2\xi\lt1`$, $`n=\Theta(v^\eta)`$, paths on the scale $`v^\xi`$ before the routing overhead, and $`D\le P^\beta`$. The omitted rows in the constructed placements number at most $`O(P^{\beta+\eta+\xi}\ell^c)`$ for a fixed $c$, since every segment has logarithmic length and the number of matchings is polylogarithmic. The union of all leaves is still $o(v)$. The same constant-score positives work for every one of these tests.

* If $`\beta+\eta+\xi\lt1/2`$, use $`Z_0=\lfloor P^\gamma\rfloor`$ with $`\beta+\eta+\xi\lt\gamma\lt1/2`$ in the component construction. The squared range is still $o(v)$. This proves the all-history result, including constancy on mixed signs, with the earlier binomial ratio $`P^\rho`$ in place of $`P^{1/20}`$, where $`\rho=\eta(\mu-1/2)/2`$ for $`m=\lfloor n^\mu/64\rfloor`$ and $`1/2\lt\mu\le3/4`$. The group count remains valid. With $`\xi=1/8`$ this covers every fixed $`\beta\lt3/8`$ by taking $`\eta`$ sufficiently small. With the reviewed regions alone it covers every fixed $`\beta\lt1/2`$ by also taking $`\xi`$ small.
* For the entire larger range use the aggregate version of the selector. Its $`Z_0=\lfloor v/\ell^2\rfloor`$ covers the indicated orders. All histories with at most $K-6k$ old doubles are terminal for steps of size at most $6k$, since the number $e$ then stays at most $K$. The empty history works at every base when $`6k\le K`$. If the headroom is smaller, one more batch in a fresh copy raises $e$ above $K$. The actual score then strictly increases, and the word changes. There are at least $6k$ leaves in the fresh copy and enough padding room. Thus on this particular circuit **every** terminal choice has the required headroom. The mixed menus with $`4l\le4k`$ additions are still in that interval of constant score. Apply [the count](forced.md#counting-groups-of-small-rank) with $`k=\lfloor K/6\rfloor`$ itself. This gives the same $`P^{\Omega(\ell)}`$ lower bound for every permitted terminal selection at this radius. If using a smaller step radius the bound is $`P^{\rho k-b-O(1)}`$ on some group. Unlike the component variant, no claim about every history outside the interval is needed.

For $`\xi=1/8`$ the aggregate statement allows every fixed $`\beta\lt3/4`$ with the earlier extra checks. For just the reviewed regions it allows every fixed $`\beta\lt1`$. Its empty terminal gives the test directly even when the total variation on much longer chains is large. It does not increase the general placement range or guarantee that a different circuit offers such terminals.

## If a growing saving is found

The obstruction can coexist with a hypothetical saving at essentially its original cost. Suppose one has **any** full decision $G$ of size $s$ with $`k\le\lceil\ell\rceil`$ NOTs. There is a full decision with the behavior in [the basic rank test](forced.md), using

```math
 \max(k,(24/25)\ell+O(1))+3\ \text{NOTs at most},
 \qquad s+O(P^6)\ \text{gates}.
 \qquad (4)
```

Here is a direct construction. Take the component threshold bits $A,C$ of the middle region. Also compute $U$, the conjunction of the all-ones tuple ports at every vertex. This implies a coherent assignment. Use three NOTs to have both signs of $A,C,U$. Give priority to $U$ and return one there. When $U=0$, use the middle computation for $A=1,C=0$ and use $G$ elsewhere.

In the middle, search just the index $f$ of [the selector](selector.md#the-interval-to-be-treated-separately). Its range is $`O(Z_0^2)=O(P^{24/25})`$. To recover $B$, use the same single-port deletions on $f$ with the deleted input required also to pass $A$. A deletion at a true visible bit either fails $A$ or strictly lowers $f$ inside the middle. The omitted data and decisions thus follow with the stated cost.

Time-order the NOTs within each of the two cases. At position $i$, OR the two input wires gated by their respective mode flags, using zero at missing positions. Negate once and wire the output to both consumers. All flags are available beforehand. By induction in the active case the signed output is its actual one. If $U=1$ neither input is enabled. This adds $`O(k+\ell)`$ gates beyond the two computations and the three mode signs. Every circuit and its final answer are physical.

On the common-score positives $U=1$ and the two region flags are both zero. Thus the NOT word is constant across central weights. On the placement $U=0$ because of the private pins. Throughout the required fresh changes the middle remains active with constant $f$. The same statements hold for the mixed negatives. Therefore the whole argument forcing rank applies to the new decision. The component version with eligible blocks can also be used, replacing the additive size term in (4) by $`O(P^7)`$.

In particular any proposed upper bound $`\ell-S+O(1)`$ for $`S\to\infty`$ and $S=O(L)$ transfers with the same leading saving. This includes both the midpoint and the upper endpoint, and also smaller improvements. Under the original three lower inputs a fixed-degree full decision already needs $`\ell-L-O(1)`$ negations, which eventually exceeds the second argument of the maximum. For $`s=o(P^8)`$ or with enough additive slack the new design still costs at most $`P^8`$. An exact saturated $`s=P^8`$ only gives degree $`8+\epsilon`$ here for every fixed $`\epsilon\gt0`$. More generally a bound at $`P^a`$ gives $`O(P^{\max(a,6)})`$, hence every strictly larger exponent, with no dependence of the degree on the saving. A subsequence premise gives only a subsequence conclusion.

This conditional transfer has a simpler alternative whenever $G$ is known, namely using $G$ directly. It does not prove that the signed work of every optimized $G$ must be insensitive. The unconditional single search and the [two redesign tests](signed.md#what-simplification-can-do) are the evidence about pruning. The transfer shows why simply adding an asymptotic NOT target to a universal statement about **all** cheap decisions would have to confront the same obstruction if such savings exist.

## Remaining unrestricted comparison

The three inputs are the [induced packing, fixed-alphabet Index lifting and rational Tseitin degree statements](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). Keep the [reviewed upper construction](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) and the [raw residual conversion](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) with its actual premises. In particular size $`o(P^8/L)`$ and $`k\le\lceil\ell\rceil`$ NOTs for a correct raw residual suffice at the cap with at most $`\max(k,k_0)+3`$ NOTs for the full decision, where $`k_0=\ell-L+O(1)`$ is the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/771c5d017e048dd12dbb39c35f7d0bac9a6a9f32/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) count. Restricting any full decision to the disagreement is free. This conversion may alter the signs and the behavior on chains. Nothing here supplies an unrestricted growing saving or a larger unrestricted lower bound, including on any subsequence. The interval remains

```math
 \ell-L-O(1)\le K_8(P)\le\lceil\ell\rceil-17 .
```
