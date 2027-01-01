# The price in an arbitrarily small neighborhood

**KERNEL · [slack](../../../../../../OBLIGATIONS.md).** Fix any actual mixture $u$ in the [direct model](../../../../MODEL.md). Use $u$ also for its pair frequencies. The next test keeps all actual mixtures as directions and uses only entries of the given physical table. Write
```math
          E=\{l:T_l(u)=0\},\qquad Z=\{x:G_x(u)=0\},\qquad
          t_l(w)=T_l(w)-\min_{j\in E}T_j(w)\quad(l\in E).
```
In particular $Z$ includes the known zero word. The subtraction is the **actual** common minimum on these columns. No new objective is tested.

## Exact local comparison at a fixed scale

Assume first that $`\phi(u)=0`$, using the [normalized minimum](radial.md#domain-and-premises). For $`M\gt0`$ put
```math
      p_u(M)=\mathrm{rank}_+[c_l(w)+M t_l(w)]_{w\in P,\ l\in E}.
```
On every sufficiently small relative neighborhood $W$ of $u$ in the mixture simplex,
```math
        p_u(M)\le\mathrm{rank}_+ A_M[W,*]\le p_u(M)+2d+1 .             \qquad (28)
```
For the joint version, for **any** $u$ and $`\gamma\gt0`$, the analogous statement holds with the full joint table on $W$ and
```math
       j_u(\gamma)=\mathrm{rank}_+
           [G_x(w)+\gamma t_l(w)]_{w\in P,\ x\in Z,\ l\in E}.
```
When $`\phi(u)\gt0`$, the local radial table alone has width at most $2d+1$.

**Proof.** By the finite strict gaps, nearby winners all belong to $E$, as in [the nested-face observation](../om-overlap/walls.md). In particular, on the segment $`v=(1-s)u+sw`$ for a sufficiently small common $`s\gt0`$ and all mixtures $w$,
```math
        T_l(v)=(1-s)T_l(u)+s\left(T_l(w)-\min_{j\in E}T_j(w)\right)
                        \quad\text{for every }l.                       \qquad (29)
```
Indeed $T_l$ uses the same support as the maximum over $E$ there, and all labels in $E$ tie at $u$. The formula even includes losers outside $E$. When $`\phi(u)=0`$ the radial columns zero at $u$ are precisely those in $E$. Their entries at $v$ are $s$ times the entries in $p_u(M)$. The corresponding joint zero columns are exactly $`Z\times E`$. Every neighborhood contains a contracted copy of the whole simplex, proving both lower bounds.

Conversely on a sufficiently small neighborhood the entire zero block agrees with its stated restriction to those actual rows since $`\min_E T=0`$. All other columns have strictly positive values at $u$ and are affine in $d$ quantities, namely $d-1$ pair frequencies after using the mass equation, and the support. Use displacements $`z_i`$ from their values at $u$. For any column $`a+\sum_i b_i z_i`$ of this positive block take one common $`\epsilon\gt0`$ with $`a\ge\epsilon\sum_i|b_i|`$, possible by finiteness. On a small enough neighborhood $`|z_i|\le\epsilon`$. The constant row and $`\epsilon\pm z_i`$ pay the entire block, using the positive and negative parts of $b_i$. This proves (28) including ties and all positive losing entries. The neighborhood size may depend on the shift.

The $t_l$ have common width at most $`a=\mathrm{xc}(L)`$ by (29), using the original lift and positive rescaling. For tight $u$, at any $`x\in Z,l\in E`$ the coefficients in [equation (1)](radial.md#domain-and-premises) vanish outside $E$. Evaluate there at $u$. The left side is zero, and only vertices in $E$ have zero deficit. Differences of deficits within $E$ are unchanged after the common subtraction. Thus [both directions of (2)](radial.md#equality-of-orders) apply on **all** the new entries, with the same geometric premise,
```math
     \min_{M\gt0}p_u(M)\ \le\ \min_{\gamma\gt0}j_u(\gamma)\ \le\ \min_{M\gt0}p_u(M)+a .                       \qquad (30)
```
In the projection direction $`z_l\in Z`$, so both the word and the zero-word column are available. The local issue is the simultaneous rank after the genuine subtraction in (29). Discarding it from the definition of $t_l$ would give only a lower test up to one positive row.

**Different vanishing rates.** For a finite list of actual mixtures $`u_0,\ldots,u_m`$ with positive weights proportional to $`1,s,\ldots,s^m`$, the winners for all sufficiently small positive $s$ are the vertices successively tied for best reading on this list. Each pairwise comparison has the sign of its first nonzero coefficient, or is an exact tie. Tight words are the intersection of the individual tight lists since losses are nonnegative. Every other word loss has the leading order of its first positive term. The deficit at a losing vertex has the leading order of its first strict difference from a final winner. Thus (28) applies at this **single actual mixture** with exactly the retained zero columns, including when the first positive terms have different orders. This is a local statement. It does not give a common radius or dictionary over all flags.

## How many forms can meet there?

Let $`\mathcal Z_u`$ be the different normalized forms in [the contact classification](contacts.md#which-forms-occur) that vanish at $u$. If $`\phi(u)=0`$ they are exactly the different forms on $E$. One inclusion follows from the common minimum. For the other take the contact center for a prescribed member. Every small positive step toward that center makes it the unique tight normalized form, and some vertex of $E$ wins at the step. In particular
```math
                 p_u(M)\le|\mathcal Z_u|+a .
```
This gives a local polynomial payment whenever the list is polynomial. For example if all positive marginals are at least a constant $c$ and at most $O(\log n)$ labels are absent, any tight $01$ word uses at most $2/c$ positive-marginal labels by the average hit count.

At $M=0$ the small-neighborhood price is within $2d+1$ of the unshifted rank on the list $`\mathcal Z_u`$. Every such form occurs on $E$, all additional columns vanishing at $u$ merely repeat them, and (29) is unnecessary for the other columns. Two lower tests follow.

* At a pure mask $A$, take one fixed member of $A$ and any nonempty proper subset $J$ of the $2r$ labels outside $A$ for the word. They all occur by the classification. Use rows indexed by $`1\le|I|\le r`$ outside $A$, padded within $A$ avoiding the fixed member. After column scaling the entries are $`g(|I\cap J|)`$. There are at least $`3^{2r}/2-2\cdot2^{2r}`$ disjoint pairs for these indices, since one of the two disjoint sets has size at most $r$ and empty sets can be removed. The [Kaibel–Weltge count](https://arxiv.org/pdf/1307.3543#page=3) gives width $`\Omega((3/2)^{2r})`$.
* More generally $`|\mathcal Z_u|=2^{\Omega(r)}`$ forces exponential local width at shift zero. Fix a positive-weight mask $A$. After dropping polynomially many pair forms, every remaining word hits $A$ in one or two labels. Restrict to one such pattern on $A$, keeping an exponential family on its $2r$ outside positions. This shatters a linear number of positions. Indeed at shattering dimension $h$ the count is at most $`\sum_{i\le h}\binom{2r}i`$, by splitting the last position and applying induction to the union and intersection of the traces as in [the earlier projection test](../om-outer/grid.md). If $`h=o(r)`$ the binomial estimate gives $`2^{o(r)}`$. Keep at most $r$ shattered positions, reserving two of them to be in every test mask and absent from every chosen word. Use arbitrary subsets on the remaining positions for masks and words, and pad masks inside $A$ avoiding the common pattern. This gives the full disjointness count on linearly many positions.

The unshifted expense does not rule out a common positive shift on these faces. In particular the [small-total-mass example](margins.md#small-total-mass-does-not-replace-the-support-test) only samples two-mask segments, while (29) needs all directions even at a pure mask.

[Germ.lean](Germ.lean) checks the initial segment identity, zero condition and interval decomposition using only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 at trust zero with warnings as errors. The neighborhood argument, joint comparison, flags and rank bounds are by hand. Independent review and priority are open.
