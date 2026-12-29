# Final price with a single exponential width factor

This completes [claim (27)](bundle.md) with the [stable routing argument](network.md). It retains the same input interval, order of quantifiers, physical gate model and arbitrary enabled nullity as [claim (17)](blocks.md#claim).

## Ordinary steps

Use the same $`I(r,j)`$ and physical shrinking schedule through each block as in [the ordinary block proof](blocks.md#spend-one-position-of-overhang-on-every-step). Labels still use just $`J_r`$ and the auxiliary value. Require the upper and true flags only at individually good maps. This is the convention of [the linear label price](../l3-shared-amplification/labels.md) at `29430da2b56417c05437786e7d5366bf33cabd8d`.

* On a skip or unchanged-rank inclusion, for fixed list and rank the old homogeneous space is contained in the new one. A destination map good on the new kernel is good on the old kernel too. Only the overhang shortens. The guard on the unchanged-rank inclusion is the same membership test as before with a vote over maps for each list. Use affine additions for the membership and final mark tests.
* On an increment use the correction in [the ordinary step](blocks.md#spend-one-position-of-overhang-on-every-step). Every literal or coded coordinate in a row is a linear observation of the underlying pair at fixed indices. Use [affine additions and protected address changes](bundle.md#one-change-and-one-route) with all the long data. Gate on completeness of this long row. For each fixed old and new list and choice of coefficient and new auxiliary value the differences of genuine surviving rows have zero auxiliary, lie in the old kernel and become differences in the new kernel. Indeed the fixed translate cancels, leaving the same difference vector in $`W_i`$ with zero first $`r+1`$ projected rows. The linear observations at the two ends can differ. Both addresses are injective on these differences at good maps and the new data and address are determined by the available old data by (20). Hence the same routing bound applies. Vote over routes before joining choices, then over old maps before joining old lists. Exactness on the true path follows from the onto old list and $`(Y,0)`$ in the requested old sum. This reasoning applies separately to the overhang at the current physical time.
* Activation requires incoming and count guards and a single list with the following property. For each name take a strict majority over maps of the assertion that **some** label is present. Require this for every name. Use the same [one-hot index discipline](price.md#slots), including the candidate range before the tests. In a good version each incoming branch first satisfies $`\rho_{i+1}\le r'+x_{i+1}-w'`$ by the membership guard, by a rank increment, or by paying count slack for a skip. Thus after count guards we are in the range of the destination label guarantee even before the activation vote. The vote now certifies an actual preimage for each projected unit at one list. Therefore $`r'\le\rho_{i+1}+d`$. At true indices the onto list passes every test. Colliding maps never certify a guard alone.

These arguments also cover a prefix at which one correct vote suppresses some answers at incorrect indices. A skip into the true count and rank with enabled current position is impossible from a smaller old count. The correct inclusion or disabled skip from the old true state supplies equality. Base, membership, shrinkage and every renewal therefore give the induction used in (31). At the end take a majority over all $p$ versions after the OR over active slots in each. All versions outside $`S_*`$ give the correct decision on both signs.

## Fixed circuit

For a fixed mask condition first on a good $C$. Since $p$ and the number $`p(K+h a_*)`$ of edge occurrences are each below $n$ eventually, union over $B$ failed versions costs at most $`n^{-9B}`$. Given all version choices, the same bound applies to failures among edges between good versions. This uses simultaneous per-edge guarantees over all prefixes, irrespective of the actual table errors. Thus a trial fails with probability at most
```math
               5(n+1)2^{-s}+2n^{-9B}\le2^{-B/2}
```
for large $n$. Use the least odd $`F\ge16n/B`$ independent trials. Count a trial with any of these failures as arbitrary. The error of strict majority on this mask is at most $`2^{F-BF/4}\le 2^{-2n}`$. Union over masks fixes all the choices. The graph of lists is already fixed for every set of size at most $`s/4`$. Neither the graph nor the circuit depends on a test of success or auxiliary input advice.

## Count every physical gate

Write $`E=2^{O(u/\log_2 u)}`$ for the factors independent of $g$ up to polynomial factors in $u$. In particular each of $`p/s`$, $`s/B`$, $K$, $`2^{O(b+d)}`$ and $`2^{q-g}`$ fits $E$. Products of a constant number still fit. We have $`Fp\le n E`$.

1. Per ordinary position and version, [the earlier charges](price.md#one-physical-step-without-renewal) with linear-label operations are at most $`E\,n(s+n/s)2^g`$. Each addition or redistribution takes $`u^{O(1)}(s+n/s)2^q`$ for all labels of a name, with $`O(n)`$ additions per dense correction then one addition per name. Routing carries the entire data and address along $q$ stages. The $`2^{d+1}`$ guesses, data selectors including both signs, guards and votes are included. Initialization and mark testing fit this bound.
2. At a renewal both networks together cost at most $`E\,p n s^2 2^g`$ per trial. Indeed each edge carries at most $`2p`$ separate bits, so (28) costs $`E\,n s^2 2^g`$, and the number of edges is at most $`E p`$. Votes at the $p$ vertices on at most $`u^{O(1)} n(s+1)2^q`$ common flags and indices per vertex cost a further factor at most $`O(K^2)`$ on that quantity. For every bundle the designated incoming bits are selected by fixed digits, with $`O(n)`$ gates for each count and rank comparison and positive gating for every flag. No path enumeration is charged to a gate. The actual connections between successive levels use only one predetermined input per separate bit at each vertex.
3. Extraction of the two groups in each original version costs at most $`u^{O(1)} n(s+n/s)2^q`$ per version. Per receiving label and name, decoding and even direct selection among the offsets cost at most $`O(hp\,2^{O(b)}+s^2)`$ as in [the block count](price.md#one-renewal). The total fits the renewal bound since $`s\gt\sqrt n/b`$. True-slot data do not need an extra square in label count. At each individually good receiver map the extension is attached at its original address.
4. There are $n$ positions and at most $`\lceil n/s\rceil`$ renewals per trial. The one-time prefix and suffix threshold charges and both final majority layers cost $`O(n^2+Fp^2+F^2)`$, absorbed below. Thus the total cost is bounded by
```math
 \begin{aligned}
 E\,2^g Fp\left(n^2(s+n/s)+(n/s)n s^2\right)
      &\le E\,2^g\left(n^3s+n^4/s\right)\\[0pt]
      &\le n^{7/2}2^{g+O(u/\log_2 u)}.                                 \qquad (32)
 \end{aligned}
```
This proves (27). Both the short changes and the ordinary steps count every width-dependent operation. The factor saved over (17) uses the joint transmission of independent observations under one common set of equations. Keeping all $`p^2`$ separate changes would give $`n^3s^2`$ for the renewal term after the block saving, up to $`E2^g`$, balanced at $`s=n^{1/3+o(1)}`$ for degree $`11/3`$.

## Consequences at the fixed ports

Apply the [two transfers](transfer.md) literally with $`E(P)=2^{g+O(\ell/\log_2\ell)}`$ in place of the earlier width factor. For **exactly (1)** use $`n=2M`$. The actual positive supplier is bounded by $`P^{7/2}E(P)`$, hence $`P^{9/2+o(1)}`$ even at $`g=\lfloor\ell\rfloor`$. In particular the promised-only transfer with $`D=1+\lfloor P/g\rfloor`$ and entire deterministic supplier size $`s_{\rm supp}`$ costs
```math
  O(D^2(s_{\rm supp}+1)+D^3+P^2)
  \le P^{11/2}E(P)/g^2+O(P^3)\le P^{13/2+o(1)}.
```
Through arbitrary nullity, the entire direct price is $`P^{7/2}E(P)+O(P^2)`$, at most $`P^{9/2+o(1)}`$. Both are strictly below the literal $`P^8`$. Both include all selectors and give (24) for the exact two full closures.

For $`g=\lfloor c\ell\rfloor`$, fixed $`0\lt c\le1`$, the respective powers before $`o(1)`$ are $`11/2+c`$ and $`7/2+c`$. The same endpoint at every fixed degree above $`11/2`$ or $`7/2`$ therefore holds with a larger admissible width multiplier. The midpoint and slower divergences in [the comparison](transfer.md#exponents-and-comparison) require no additional assumptions. The stronger width factors give no literal degree $`7/2`$ or $`11/2`$ endpoint. No change to the lower premises is used.
