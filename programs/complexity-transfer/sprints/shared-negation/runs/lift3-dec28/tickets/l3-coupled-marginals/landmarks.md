# A component containing many unknown contributions costs one rank unit

**Candidate · circuit.** Use the [counted decision](counts.md), its catalogue, alphabet, colors, physical guards and rank (7). The following variation removes even the charge per ambiguous outsider in (6) when contributing components meet a fixed set of owners. A test on the boundary of a catalogue set is essential. We spell it out because a projection on a truncated component could otherwise borrow a contribution from elsewhere.

## Terms admitted to the minimum

Fix two sets of owners, $D$ of landmarks and $F$ handled separately, with no disjointness requirement. Keep the cap $`b_*`$, colors and catalogue fixed. Require both conditions below.

1. At every member of $F$ the local syndrome has at most one possible value.
2. At every other owner with **any** possible nonzero local syndrome the component of nonmobile links meets $D$.

Violation of either is positive. The first uses the ambiguity test. For the second, combine the local test for a nonzero choice with separation from every member of $D$. Charge $`\nu_D`$ as in (6), replacing it by at least $`b_*+1`$ on violation via the maximum of the ordinary count and the penalty bit times $`b_*+1`$. All its thresholds are positive. Such terms can participate alongside (6) in [the same minimum](counts.md#selecting-the-least-cost-at-no-additional-levels), with the same limit on total list length. On a minimizing term in the budget, the retrieved value is exactly $`\nu_D`$. Thus we know the minimum bits $`m_i`$ on $D$ and their complements, at one minimum per represented component. No other signed component data need be decoded.

## One minimum and a local boundary

Let $t$ be a minimum. Try each catalogue set $S$ containing $t$. Use only its internal nonmobile graph, the flags of the crossing links of $S$, and the minimum indicators in $S$ as parameters. For an owner $`i\in S`$ define two permissions.

* **Inside** is allowed if no internal nonmobile path from $i$ reaches a different minimum and no such path reaches an endpoint in $S$ of a nonmobile crossing link.
* **Outside** is allowed if no internal nonmobile path from $i$ reaches $t$.

Use paths of length zero too. Each permission increases as mobile flags increase with the parameters fixed. Do not use a separate selector coordinate per possible pair of owners.

At each owner use two coefficient vectors supported on enabled tuples. Require their sum to satisfy the ordinary local equations, including odd totals. Require each separately to satisfy the cycle equalities and to have the **same** total at every socket of the owner, allowing either total. Set the inside vector to zero unless inside is allowed, and do the same for the outside vector. Impose the internal nonmobile matching equations of $S$ on the **sums** of the two vectors. For target $z$ add one equation of $r$ bits

```math
 \sum_{i\in S\setminus F} s_i(\text{inside vector at }i)=z ,
```

using the linear contribution map also on even changes. Take the OR over $S$ of these tests for each $t,z$. Use the singleton zero table at unused minimum indices. Require plain feasibility on each catalogue set as well. Convolve the resulting tables with the separate individual tables of the owners in $F$ and read the zero bit.

To prove necessity take a global feasible choice from [the transfer equivalence](moving.md#release-to-a-color). For each $t$ choose a catalogue set containing its component. Put that component inside and all other owners of the set outside. The conditions hold, and the contributions sum to zero since every unrepresented owner outside $F$ can contribute only zero.

Conversely any successful local witness for $t$ must contain its **entire** component. Were there a first crossing link along a nonmobile path out of $S$, owner $t$ would have neither permission, contrary to oddness. That entire component is forced inside. A piece of a different component that is cut by the boundary cannot contribute inside either. A different whole represented component meets its own minimum and is also excluded. The only remaining owners that could contribute are in whole unrepresented components outside $F$. They have zero contribution on **every** odd local choice by condition 2. This holds on the inside vector even if its total is even. In that case add it to the odd sum of both vectors. The result is still an allowed odd local choice and subtraction shows its change of syndrome was zero. This is why both copies obey their own cycle and common-total equations.

Thus $z$ is exactly the actual contribution of the component of $t$ outside $F$. Restrict one successful witness per represented component and use plain containing witnesses elsewhere. The contributions at $F$ agree with their individual tables by condition 1. This yields local choices with precisely the required XOR and matching on nonmobile links. The shared additive changes from (4) give a full solution.

For each fixed minimum mask the two-copy test is monotone in permissions and all local mobile flags, including boundary flags. Its signed circuit has size polynomial in $`V+\ell`$ by internal reachability and binary elimination. It uses $O(V)$ ordinary inputs at bounded skeleton degree. The fixed-mask recursion in [the price calculation](counts.md#one-table-per-actual-group-of-sites) therefore applies without assuming that the two permissions are complements. There are at most $`O(P^{5/4}P2^r)`$ tests per term. All prices, routing and scores of (7)–(8) hold. At a single term and $r=1$ the additional cost is $`O(P^{17/4}+k)`$, so $`P^5`$ slack suffices for logarithmic $k$.

## A linear number of moving contributions in the actual product

Use the [moving hard trials](layouts.md) and [probe product](scores.md) at `20f5cb6650cd32d8a9a2e5aef6f8aea81d0cd086`. Use $F=U$, the small linear connected parity region, and one color for the first digit at every link incident to it. Keep the fixed graph, original singleton charge, one stem and repairs. Reduce the fixed fraction defining $M$ to reserve another $`\Theta(M)`$ packed sets with linearly many contacts in each, in addition to the hard trials, slack trial and probes. The bound $`d_*\le a`$ already charged all packed sets. Here the trial size is denoted by $`t_0=\lceil C X\ell\rceil`$ to distinguish it from a minimum.

In every contacting trial set retain exponentially many connected interiors $W$ of size above $`t_0/2`$ as before. Fix **one** contact owner in each retained family that is present in all its interiors. This is possible by averaging, since at most one eighth of the available contacts are missing from each interior. Use that owner as the landmark. On each hard or slack trial use this contact alone with the padding from [the coupled equation](giant.md#how-the-trials-enter-the-parity). Thus the hard comparisons retain the full original alphabet. Use no landmarks in probe sets. All landmarks together form $D$.

On the extra contacting sets, use zero and one first-digit-one symbol on retained internal links of $W$, excluding every other symbol at both ends. On the cycle edges use the same two symbols. At each chosen contact in $W$ expose a cycle digit by padding the designated link to $U$. Use fixed zero at the other incidences to $U$, and repeat over all symbols on every other omitted link as before. One may choose a positive fraction of the contacts after fixing the circuit, giving $`\Theta(P)`$ uncertain local contributions across these pieces. At full two-symbol top all those digits are locally variable. One can also impose correlations along internal paths, subject to retaining the desired feasibility. The earlier two-contact equality is one example.

Every link inside an extra $W$ is nonmobile because an unused nonzero coordinate at both ends has color zero and cannot reach the dummy. Thus all its contributions belong to one component with the designated landmark. On the hard trials the sole possible contributing owner already is a landmark, even if that owner becomes isolated. In $U$ the local contributions are fixed by the socket equations. All required positive inputs and the repair-only probes pass the guards. The nonmobile components remain contained in the old packed sets or singletons. There is no restriction on the number of ambiguous owners per represented component. The charge $`\nu_D`$ is at most $`|D|=O(P/t_0)`$, within $`b_*`$ with the chosen constants. The component in the **old** unreleased graph is still linear and common to the contacts. No enlarged subpolynomial catalogue of the earlier independent-release test removes it. Across the choices of $W$ the distinct unions still number $`2^{\Omega(P)}`$.

For the score test keep the extra sets at their two-symbol tops with a fixed coherent row for the law. Retain one slack trial. The additional choices extend by the same parity correction and have already been paid for in $`d_*`$. They impose no extra conditioning. The original arbitrary-source baseline on this product is still $m=M$, $j=0$, $`W=\alpha=1`$ with $k$ actual source NOTs. On the new circuit (7) has a constant $`\nu_D`$ offset along the exterior batches and under the one-permission repair deletion, since mobility does not change. Choose the same residue one as [in the actual score test](scores.md#two-actual-implementations-on-one-product). Replace $`k_w`$ there by $`k_w^*`$ and add the constant offset inside the scaled rank. The arithmetic and bin argument are unchanged. In particular

```math
 m=\Theta(P/t_0),\quad j_*=2+\lceil\log_2(2^{k_w^*}/M)\rceil,\quad
 k'=2+\max(k,k_w^*),\quad W=2^{-j_*},\quad \alpha=1,\quad
 (m+1)2^{j_*}=\Theta(P/w).
```

The circuit at $`w_0`$ bounds all short scores on the same product by $`O(2^j+PG/\ell)`$. This extends the obstruction with the same source qualifications and no exposure of a solution or of the raw signs. An unrepresented component with a possible nonzero contribution can violate condition 2. The sparse exceptions in (6) and the bag method address other cases. None of these tests asserts coverage of every residual input.
