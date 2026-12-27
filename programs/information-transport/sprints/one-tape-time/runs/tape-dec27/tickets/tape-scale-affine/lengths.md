# Adaptive lengths, with unrestricted short and long calls

**Candidate extension.** The argument also works for varying query lengths at the same threshold schedule. There is one enlarged YES law that works both for [the fixed length theorem](movement.md) and for all three rows below. In particular the first row is a bound on actual running time with unit-cost replies.

Keep the exact source, machine model, single delayed verdict and powers $`j,\mu,\nu,\sigma`$ from [the fixed case](law.md). A valid query has length $`M_i=2^{a_i}`$, threshold $`s_i=\lfloor M_i^\nu\rfloor`$ and positive set $`B_i=Y_{a_i}(s_i)`$. Invalid lengths have a constant answer. Let $`T`$ include all steps, with each bit written at unit cost, and let

```math
G_j=T+\sum_{i\ {\rm valid}} M_i\max(2,a_i,s_i)^j .
```

For each row require matches **only** for calls whose thresholds satisfy $`n/\log n\lt s_i\le X`$. At each such arity fix in advance a menu of size at most $`2^{ns_i}`$. A test specifies $`r_i=8ns_i`$ distinct positions and any $`r_i`$ independent binary affine forms of the full raw tail as their values. There is room for the positions since $`M_i\ge s_i^{j+2}`$ and $`s_i\gt n/\log n`$. The choice among these tests, lengths, all other bits and the remaining calls can vary adaptively within the specified rules. Denote this path event by $`\mathcal E(X)`$.

| Resource $`C`$ | Scale $`Y`$ | Upper threshold $`X`$ |
| --- | --- | --- |
| $`T`$ | $`NS`$ | $`N^{2\sigma}`$ |
| $`G_j`$ | $`NS`$ | $`N^{\sigma/(1-\sigma)}`$ |
| $`G_j`$ | $`N^{2\mu}`$ | $`N^{\mu\sigma/(1-\sigma)}`$ |

For a sufficiently small fixed $`c\gt0`$, each row satisfies

```math
\Pr[\mathcal E(X)\ \text{and}\ C\lt cY]\le 2^{-\Omega(n^2/\log n)} . \qquad (12)
```

All three intervals contain the original $`s=\Theta(N^\sigma)`$ eventually. The last row asks about the critical bill even with a narrower interval of tests. These statements use exactness on every input, with no matching or speed condition on the inputs assembled in the proof. The proposed extra price in $`G_j`$ has no bearing on the first row.

## One enlarged source

To $`Z\oplus R`$ in (2) add an independent shift $`R'`$ by the same powering construction, now with binary dimension

```math
t'=2^{\lceil\log(8n\sqrt N+n)\rceil} .
```

All upper thresholds satisfy $`X\le N^{2\sigma}\le\sqrt N`$. Therefore $`t'\ge r_i+n`$ throughout. Conditional on $`Z,R`$ the atom estimate (3) holds with $`h=r_i`$ for each of these dimensions, by counting the roots in the larger field. Conditional on both shifts the old $`J`$-row marginals remain uniform. The original proof at fixed length applies on this same law, including its sharper error probability. In that proof one may also condition on $`R'`$ together with $`Z`$ when applying (3) to $`R`$.

Here is an elementary gate bound for the larger shift. Use the [quadratic tower](../tape-scale-sweeps/sweeps.md#a-machine-with-a-pending-query-at-the-cut) at `27d683cd64dc816ce2ef80d255a8f4661ee46427`. For binary dimension $`d=1`$ start with $`c_1=1`$. For each doubling with $`c_d`$ of absolute trace one adjoin $`w`$ with $`w^2=w+c_d`$. This polynomial has no old root since $`x^2+x`$ has absolute trace zero. The two conjugates are $`w,w+1`$, so $`c_{2d}=c_d w`$ has relative trace $`c_d`$ and absolute trace one. Use the old basis and its multiples by $`w`$.

Write $`C_d`$ for the gate cost of multiplying by $`c_d`$ and $`P_d`$ for a general product, in these bases. Multiplying $`x_0+x_1w`$ by $`c_{2d}`$ gives

```math
c_d^2 x_1+c_d(x_0+x_1)w .
```

For two variable inputs take the three old products $`A=x_0y_0`$, $`B=x_1y_1`$, $`H=(x_0+x_1)(y_0+y_1)`$. The product of the two inputs in the larger field is $`(A+c_dB)+(H+A)w`$. All additions take linear cost in the old dimension. Consequently

```math
C_{2d}\le3C_d+O(d),\quad P_{2d}\le3P_d+C_d+O(d),\quad
P_{t'}=O\big((t')^{\log 3}\log t'\big).
```

Indeed dividing by $`(2d)^{\log 3}`$ in the first recurrence gives a summable geometric error, and the second then has bounded increments after the same normalization. The powering circuit in [law.md](law.md#independent-translation) uses $`O(n)`$ products, with selection and binary dot product costing $`O(nt')`$ more gates. Its size is $`N^{(\log 3)/2+o(1)}=o(S)`$ by $`3^4\lt 2^7`$ and $`\mu\ge7/8`$. Every seed still yields a YES table. No uniform computation of a circuit from a table is involved.

## The three parts of the record cost

Work on paths with $`C\lt cY`$ and $`c\le1`$. Every submitted length is at most $`T\le N^2`$ and so there are at most $`2n+1`$ valid arities. Use the visit partition and notation of [the movement proof](movement.md#local-records-on-a-fast-reference), recording also the eventual length at each pending boundary for submitted calls, as in [the varying-length records](../tape-scale-queries/queries.md#what-crosses-a-visit-boundary) at `69e938735126c4e58ee2eac0151020e14805ebc2`. This is $`O(n)`$ bits per visit, including when a query began before the cut. For a constant predicate the length alone suffices to determine the reply.

**Short calls.** For $`s_i\le n/\log n`$, (1) gives $`\log(|B_i|+1)=O(n)`$ uniformly, using $`a_i\le2n`$. Store full projected labels at each nonempty incidence of a named query, using the outside flag and otherwise the rank as in (8). The at most $`2V_*`$ incidences cost $`O(nV_*)`$ altogether. Thus arbitrary words and either reply in this range fit the visit allowance.

**Long calls.** For valid $`s_i\gt X`$, store full labels again. Since the label costs $`O(ns_i)`$ and there are at most $`P_*`$ incident packets per query, the total length here is at most

```math
O\left(nP_*\sum_{i:\ s_i\gt X}s_i\right)
=O\left(\frac{N}{S}\sum_{i:\ s_i\gt X}s_i\right).
```

For the first row, $`M_i/s_i\ge s_i^{j+1}\gt N`$ because $`2\sigma(j+1)=1`$. Thus the sum of these thresholds is at most $`T/N\lt cS`$. For the last two rows,

```math
M_i s_i^j/s_i\ge s_i^{2j+1}=s_i^{(1-\sigma)/\sigma}
\gt X^{(1-\sigma)/\sigma}.
```

The right side is $`N`$ and $`N^\mu`$, respectively. In the second row the threshold sum is at most $`G_j/N\lt cS`$. In the third it is at most $`G_j/N^\mu\lt cN^\mu\le2cS`$. Thus unrestricted long calls cost $`O(cN)`$ bits in every case. This uses the sum of actual writes or the specified extra price on the same path, with no addition of overlapping elapsed times.

**Intermediate calls.** For every $`n/\log n\lt s_i\le X`$ the tree count is uniformly

```math
\log |B_i|\le(2\sigma+o(1))ns_i
```

since $`s_i\to\infty`$, $`s_i\le N^{2\sigma}`$ and $`a_i\le2n`$. With $`k=2/\sigma+1`$ and $`\gamma=1/256`$ from [the pattern exclusion](movement.md#patterns-made-from-several-positives), apply (6) separately at each arity, with $`s_i,r_i`$ in place of $`s,r`$. The log of each bound divided by $`ns_i`$ is at most

```math
1+(k+1)2\sigma+8H_2(1/256)-8+o(1)\lt-1,
```

because $`1+(k+1)2\sigma=5+4\sigma\le6`$ and $`8H_2(1/256)\lt1/2`$. In particular the log of the choices of runs is $`O_j(s_i\log n)=o(ns_i)`$ uniformly. Take the union over the at most $`2n+1`$ arities, obtaining failure probability $`2^{-\Omega(n^2/\log n)}`$. The union precedes any choice of lengths, test or path.

For each named intermediate query flag fragments as in (8), storing the ranks at heavy listed incidences only when the number $`v_i`$ of contributing visits exceeds $`s_i`$. The cost beyond the flags is bounded by

```math
O_j\left(n\sum_{i:\ v_i\gt s_i}s_i\right)
\le O_j\left(n\sum_i v_i\right)=O_j(nV_*) .
```

The same grouping works with unequal $`r_i`$. Indeed duplicate each slot of query $`i`$ exactly $`R/r_i`$ times for a common multiple $`R`$ of the finitely many sizes. With $`d=\lceil\gamma R/2\rceil`$, condition (7) holds for large $`N`$ since $`Q=O(N)`$, $`m^k\ge N^{\eta k}`$ and $`\eta k\gt1`$. Ignore this step when there are no such queries. After deleting up to $`k`$ owners of a color the remaining count among the duplicates is strictly below $`\gamma R/2`$, hence the original remaining count is strictly below $`\gamma r_i/2`$. Duplication is used only for the existence of the coloring. Every pattern and every record uses the actual positions once.

The [one-color replay](movement.md#why-one-color-at-a-time-preserves-the-replies) now applies query by query. It preserves the replies in all three regimes. The extra term of (10) beyond the visit allowance, snapshots and deficiency is $`O(cN)`$ from the long calls. Movement contributes at most $`O(D/S)=O(cN)`$, as $`D\le T\le C\lt cY`$ and $`Y\le2NS`$. For sufficiently small $`c`$ this again contradicts (10) outside deficiency mass $`2^{-\Omega(Sn)}`$. Together with the earlier union this proves (12). The varying-length result uses no common test coordinates across arities, and leaves open unrestricted intermediate calls.
