# A late report must distinguish many site assignments

**Both bit prices hold.** There is a normalization slip in the [pinned support paragraph](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-report-check.md#storage-forced-by-the-same-cell-sizes). Changing an address bit moves $`1/r`$ between cells, so the coefficient under its $`1/(2r)`$ convention is **two**. The proof only needs a lower bound of one. Below I compare two draws from the posterior given the report. This avoids a choice of a good string or any requirement of simultaneous success across address columns.

Use $`g=d/2=5q`$, $`K=g/\varepsilon^2`$, $`k=2K`$. Group $`r=gv`$ independent uniform symbols of alphabet size $M$ into $g$ groups of $v$. Give each group two cells. Assume for now that fresh independent orientations, one per symbol, produce a balanced partition by a rule independent of the input and report. For this test the union masses must depend only on the tested symbols and orientations.

## Distinguishing two draws

Suppose two strings differ on $`s\ge r/3`$ sites. Their paired cell discrepancies are opposite and the first in each group has form $`X_j/(2r)`$ with

```math
 X_j=\sum_{i\in I_j} a_i\sigma_i,\qquad a_i\ge 1/B ,
```

where $`I_j`$ indexes differences and the signs are independent fair after absorbing fixed signs. Suppose $`B\varepsilon\le 1/20`$ and, when $`v\ge2`$, $`B\varepsilon\sqrt v\le1/64`$. The largest union discrepancy is $`Y/(2r)`$ with $`Y=\sum_j|X_j|`$. At $`v=1`$ this discrepancy is at least $`1/(6B)\gt2\varepsilon`$. Otherwise, expansion gives $`\mathbb E X_j^4\le 3(\mathbb E X_j^2)^2`$. Interpolating between the first and fourth moments gives $`\|X_j\|_2\le\sqrt3\,\mathbb E|X_j|`$. Therefore

```math
 \mathbb E Y\ge\sum_j\frac{|I_j|}{B\sqrt{3v}}
 \ge\frac{r}{3B\sqrt{3v}},\qquad
 \|Y\|_2\le\sqrt3\,\mathbb E Y .
```

Cauchy–Schwarz on the event $`Y\ge\mathbb E Y/2`$ gives probability at least $`1/12`$. There the discrepancy is at least $`1/(12B\sqrt{3v})\gt 2\varepsilon`$. This step needs all unions of one partition so the signs of the **group sums** can determine the union. The test uses orientations drawn independently of the strings and of the protocol coins.

Repeat the protocol independently a fixed odd number of times so coordinatewise medians fail jointly with probability at most $`10^{-3}`$ for each fixed input and partition. A majority of globally successful copies suffices. Let $Z$ be the concatenated reports and public tapes, and $U$ the tested string. Given $Z$, draw $`U'`$ independently with the posterior law of $U$. Now draw fresh orientations and run the same joint decoder with the same coins for both. Each marginal failure probability is at most $`10^{-3}`$, including after averaging over untested input data. If the two answers required are separated, at least one fails. Hence

```math
 \Pr(d_H(U,U')\ge r/3)\le24\cdot 10^{-3},
 \qquad \mathbb E d_H(U,U')\le 0.36r .
```

In bits, $`H(U\mid Z)=H(U\mid Z,U')`$ is at most $`r(h_2(0.36)+0.36\log_2(M-1))`$ by coding the mismatch indicators and wrong symbols, subadditivity and concavity. This forces $`I(U;Z)=\Omega(r\log_2 M)`$ uniformly, using $`h_2(0.36)\lt1`$ for the binary case and $`0.64\log_2 3\gt 1`$ for the rest. The public tapes alone carry zero information and the repeated fixed length costs a constant factor.

## Realizing the tests under the site cap

**Addresses.** Take

```math
 v=\max(1,\lfloor\min(K,n)/(4096g)\rfloor),\qquad
 u=\lceil\sqrt n/r\rceil,\qquad
 b=\lfloor\log_2(n/(ru))\rfloor .
```

Here $`r=\Theta(\min(k,n))`$, $`r\le n/4096`$, and $`\max(r,\sqrt n)\le ru\le2\max(r,\sqrt n)`$. In particular $`b=\Theta(\log_2(1+n/r))`$ even if $`r\ll\sqrt n`$. Reserve $`2^b`$ disjoint blocks of $u$ sites per symbol. An independent uniform address puts mass $`1/(ru)`$ at each site of its selected block and zero elsewhere. Padding sites also have mass zero. This meets the site cap even when using a single occupied site per symbol would fail.

For one selected column, put **all** blocks with address bit zero on one side and all blocks with bit one on the other, swapping sides independently per symbol. Every cell uses $`vu2^{b-1}\le\lfloor n/(2g)\rfloor`$ sites. Assign all remaining sites in fixed order to the prescribed balanced sizes. The selected side gets $`1/r`$ regardless of every other column, so the test above applies with $`M=2`$, $`a_i=2`$, $`B=1`$. For $`v\ge2`$, $`4096v\varepsilon^2\le1`$.

The same $Z$ serves each column separately since the channel is blind to the partition. For independent columns $`U_l`$, subadditivity of conditional entropy gives

```math
 I((U_l)_l;Z)\ge\sum_l I(U_l;Z)=\Omega(rb).
```

Even at fixed $d$ and tolerance, a partition constructed to test one column can distinguish diffuse supports. Testing a uniformly random partition of the sites would miss this requirement. The address bound gives the sparse rate and at least linear cost throughout the dense regime.

**Fine grid.** For $`K/n\ge1600`$ use $`v=\lfloor n/(4096g)\rfloor`$ and $`M=\lfloor\sqrt{K/n}/20\rfloor\ge2`$. Draw independent uniform symbols $x$ from the $M$ equally spaced grid points from minus one to one. For each symbol, put masses $`(1\pm x)/(2r)`$ on a pair of sites. Here $`n/8192\le r\le n/4096`$ so the cap holds for all sufficiently large $n$. Orient every pair independently, giving each cell $v$ sites, then pad with zeros. A grid difference has magnitude at least $`2/(M-1)`$. Take $`B=M`$, since $`M\varepsilon\sqrt v\le1/(20\sqrt{4096})`$. This gives $`\Omega(n\log_2(1+k/n))`$ because $`\log M=\Theta(\log(1+k/n))`$ on this range. Below this threshold and above $`k=n`$ linear cost suffices for the lower bound.

## Disclosure between acquisition and encoding

Fix the partition. Give each pair of cells masses $`(1\pm x_j)/(2g)`$ for $`x\in[-1,1]^g`$, uniform within cells, so site masses are at most $`1/(g\lfloor n/(2g)\rfloor)=O(1/n)`$. Maximum union discrepancy is $`\|x-x'\|_1/(2g)`$. Take a maximal packing at distances strictly greater than $`4g\varepsilon`$ in unscaled $`\ell_1`$ distance on $x$. It is finite and the closed balls cover. Each ball occupies at most $`(4g\varepsilon)^g/g!\le (4e\varepsilon)^g`$ of the cube by summing simplex volumes. Under the uniform packing prior a fixed decoder tape and one message succeed for at most one point. Thus length $L$ must satisfy $`2^L(4e\varepsilon)^g\ge2/3`$, giving $`L=\Omega(d\log_2(1/\varepsilon))`$. This discrete argument allows stochastic encoding and public coins even with exact input.

For the matching upper bound aggregate the accurate probability vector from blind measurements into cell masses. Round down at denominator $`\lceil2d/\varepsilon\rceil`$, adding a count at the largest fractional remainders until the total is restored. Each coordinate changes by at most one mesh unit so each union error increases by at most $`\varepsilon/2`$. Counting compositions gives $`O(d\log_2(1/\varepsilon))`$ bits. Spreading each cell mass uniformly within the cell specifies a probability vector.
