# Deterministic price of the shared computation

**WINDOW · circuit · candidate.** For any fixed binary matrix $A$ on $n$ ordinary columns and $O(n)$ rows and a fixed target $v$, one nonuniform positive circuit on the mask $X$ decides $`[v\in\mathrm{span}(A_X)]`$ at every weight in $`[a,a+g)`$, for any one fixed interval with $`0\le a\le n`$ and $`16\le g\le\log_2 n`$. Both signs are exact, with no supplied information about rank, dependence, valid projections or auxiliary witnesses. The total physical price is at most
```math
                   n^{15/4} 2^{3g+O(u/\log_2 u)},\qquad
                   u=\lceil\log_2(n+2)\rceil.                       \qquad (4)
```
The bound includes all repetitions and selectors. Only binary AND and OR are used. Input nodes, constants, wires, fan-out and depth are free. There is no assumption on the output off the interval. Thresholds can make it zero below and one above if desired.

## Simultaneous fixing

Use the [common sequence, two-stage mixing and tensor code](codes.md) and [one-position updates](scan.md). First fix a single input in the required interval. The common sequence fails with probability at most $`5(n+1)2^{-s}`$. Conditional on each good sequence, the $p$ versions independently fail their mathematical conditions with probability at most $`n^{-10}`$ each. This independence concerns their defining spaces and maps. The circuit outputs themselves communicate and may be dependent. Since $`p\le n`$ eventually, the chance of at least $s$ failures is at most $`p^s n^{-10s}\le n^{-9s}`$. Therefore the probability that this outer trial does not have the proved guarantee is at most $`2^{-s/2}`$ eventually. All its good versions handle the input simultaneously.

Draw the least odd $F$ at least $`16n/s`$ independent outer trials and take a positive strict majority of the resulting decisions. The probability of error on this input is at most
```math
                 2^F 2^{-sF/4}\le 2^{-sF/8}\le 2^{-2n}.
```
Union over at most $`2^n`$ masks fixes the wiring of one circuit valid everywhere required. This is an existence proof for each fixed matrix. The number of versions actually computed is $`Fp=\Theta(n)16^h`$. There is no reduction to a sublinear bank of complete trials. The savings are in the physical size of the data managed by each version.

## Gate count for one position of one outer trial

Use the symbols $`b,h,s,p,\Lambda,N`$ from [the parameters](codes.md#parameters), and $`q,d,t`$ from [the data definition](scan.md#data-fixed-in-advance). Factors polynomial in $u$ cover the count and rank slots, auxiliary lists, label maps, short binary indices and their votes. A long row now has
```math
                    L_0=2\Lambda+d+N/s=O(n/s)
```
data coordinates. A short row used for answering one query has $`2\Lambda+d+1=O(s)`$. The $`O(n)`$ names per version are base units and zero. A table on rows with $l$ coordinates has $`2^q`$ labels. A convolution is at most $`O((l+1)2^{2q})`$ gates, by direct pairing, complete-presence tests and all OR trees. Positive triangular threshold tables suffice for votes.

**Work within one version.** The dense correction for a fixed pair of lists and new choice of $`\lambda,c`$ is shared by every destination name. Its $`O(n)`$ additions plus the additions to every name cost $`O(nL_0 2^{2q})`$ gates. Multiplying by the choices and allowing all routing gives
```math
                       u^{O(1)} n L_0 2^{d+2q}
```
per version. This includes testing the new row and computing all new labels on each contributing row by dual-flag parity on $`O(s+d)`$ boundary values. An equality comparison to each possible destination label and routing every coordinate to each label fit the pair count. The membership tests have one dense request per position per slot, with no multiplication by the number of names after forming its table. Copy branches, checking coverage of every unit name, majority on each bit, index propagation and the final target test fit this price. Initialization by enumerating $`2^d`$ choices also fits.

**Selecting moving coordinates.** The following wires prevent an extra factor of $n$ in the query cost.

1. Use the one-hot rank flags to select a group containing $`r+\Lambda+1`$ and a position within it. Each possible rank contributes to one flag of each kind, costing $`O(n)`$ in all per slot. For every stored row, mask its encoded bits by the group flags and OR separately on the two rails. This costs $`O(N/s)`$ per row. Combine with its boundary and auxiliary data after gating by the row's original completeness. These shortened tables are made once per sender, before any receiving queries.
2. Selecting a dense constant's boundary costs $`O(ns)`$ from the rank flags. This covers the one current row of $`P_j`$, the incoming and target vectors in base coordinates and the version's own auxiliary columns, up to the stated polynomial factors in $u$. Only one row of $`P_j`$ is needed and only offsets in its band are used. For an ordinary unit name $`e_m`$, an offset $z$ of the selected boundary is one precisely on the flag for $`r=m-z`$. For its zero flag use the two ranges strictly below and above that index, shared via prefix and suffix ORs of the one-hot array. Use the active bit and zero constant for out-of-range cases. Thus the boundaries of **all** unit names together cost $`O(ns+n)`$ per slot. The same rule covers shifted destination indices. No complements of rank flags are taken.
3. For each sender slot and boundary offset select the shortened table for unit $`e_{r+z}`$ by OR of its data masked by the rank flags, using the zero name for padded positions. This costs $`O(ns^2 2^q)`$ for all offsets per sender, up to polynomial factors in $u$. The result is shared by all receiving rows. Each sender forms the shortened tables of all auxiliary columns from each receiving version by $`O(n)`$ base additions **per column**, independent of the receiving name. These cost at most $`u^{O(1)} p^2 n s 2^{2q}`$ over ordered version pairs. Equality of active indices across those pairs costs $`u^{O(1)}p^2 n`$. No sender repeats selection on behalf of each individual row.

**Work across versions.** For one receiving row with list, map and name fixed, each sender uses the [query identity (3)](scan.md#ask-for-one-new-coordinate). The boundary adjustment uses $`O(s)`$ fixed or selected bits, plus the $d$ auxiliary terms. A gated choice of a term or the zero table is linear in a short table. There are $`O(s)`$ short additions costing $`O(s2^{2q})`$ each, followed by comparisons and the two flag votes. Including all $`O(n2^q)`$ receiving rows per version and all ordered pairs gives
```math
                        u^{O(1)}p^2 n s^2 2^{3q}.
```
The $`2^q`$ factor outside the additions charges a separate query even for every possible colliding label. All sender checks use **short** tables. In particular there is no array of $`p^2`$ translations of the long tables. Each receiving row also decodes $p$ replies using at most $`hp2^{O(b)}`$ gates and selects the needed bit from $s$ decoded bits. This fits the same bound with an additional factor $`2^{O(b)}`$.

## Total

Multiplying by positions and outer trials gives at most
```math
 \begin{aligned}
  \frac{n^2}{s}\,2^{3g+O(\sqrt u)}
   \left(\frac{p n^2}{s}+p^2 n s^2\right)+O(n^2)
      &= 2^{3g+O(u/\log_2 u)}
          \left(\frac{n^4}{s}+n^3s^3\right)+O(n^2).
 \end{aligned}
```
The displayed bound absorbs constants, including the polynomial factors in $u$, since $`q=g+O(\sqrt u)`$, $`d,b=O(\sqrt u)`$ and $`p=s 2^{O(u/\log_2 u)}`$. The additive term pays the shared prefix and suffix count guards and both final levels of positive majority, as $`Fp^2+F^2=O(n^2)`$. Since $`n^{1/4}/b\lt s\le n^{1/4}`$, this proves (4). It uses the actual transition at each permission and charges every auxiliary response, including those on erroneous branches.
