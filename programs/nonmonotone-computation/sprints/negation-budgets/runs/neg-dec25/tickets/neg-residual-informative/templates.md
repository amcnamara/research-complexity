# Large exchanges select nearly fixed permutations

Use [the pool lemma](pools.md) and its notation. Choose one witnessing perfect matching $`\sigma_\pi\subseteq Y(\pi)`$ wherever possible and fix it for the whole argument. Put $`D_\pi=\sigma_\pi\setminus\pi`$, $`m=|D_\pi|`$. The target here is the regime $`m\ge n/4`$. We select templates before defining error events. The key feature is polynomial loss **conditional** on a short prescription, even though there can be quasipolynomially many prescriptions.

Fix $`C\ge2`$, $`p=\lceil C\log_2 n\rceil`$ and $`a=n^{-C-200}`$. Let $P$ be any prescription of at most $p$ permutation pairs. For a set $B$ of at most $n$ board cells, write $`W_B`$ for the permutations with a witness, $`m\ge n/4`$ and $`D_\pi\subseteq B`$. Let $`\nu(B)`$ be its maximum matching cardinality.

## A uniform bound under the prescription

For a sufficiently large constant $K$ depending only on $C$, put $`d=\lceil K\ln n\rceil`$. Then

```math
\nu(B)\le n-d
\quad\Longrightarrow\quad
\Pr[W_B\mid P\subseteq\pi]\le a^2/4 .                              \qquad (3)
```

Indeed fix $`n/4\le m\le n-d`$ and a candidate matching $D$ of $m$ cells from $B$, with row set $I$ and column set $J$. Feasibility requires $`\pi(I)=J`$ since the two permutations agree on the complementary rows. The unconditional price is $`1/\binom nm`$. If $P$ has $l$ pairs, with $r$ between $I$ and $J$ and the rest on the complements, the conditional price is multiplied by

```math
\frac{(n)_l}{(m)_r(n-m)_{l-r}}
\le \left(\frac{8}{1-m/n}\right)^p.
```

Other prescriptions are infeasible. The inequality uses $`d\ge2p`$ and $`p=o(n)`$.

Pad $B$ to $n$ positions with forbidden dummy entries. Pair off conflicting real entries greedily, using each entry at most once. If there are $u$ dummies and $v$ conflicting pairs, then $`n-u-2v\le\nu(B)`$, hence $`u+2v\ge d`$. In a uniform $m$-subset of the positions, the fraction giving candidate matchings is at most

```math
(n+1)(1-\theta)^u(1-\theta^2)^v,\qquad \theta=m/n.
```

Choose positions independently at rate $`\theta`$ and condition on their count being $m$, a binomial mode. For $`1/4\le\theta\lt1`$, both $`-\ln(1-\theta)`$ and $`-\ln(1-\theta^2)`$ are bounded below by $`c(1+\ln(1/(1-\theta)))`$ with an absolute $`c\gt0`$ by continuity and the ratio at one. Thus after multiplying by the conditional price and summing over $D$, the binomial cancels and the bound is at most

```math
(n+1)\exp\big((p\ln8-cd/2)(1+\ln(1/(1-\theta)))\big).
```

Choosing $K$ sufficiently large also pays for summing over $m$. This proves (3), including the case of a board with too few real cells.

## A short list for each prescription

For each $P$ consider just the pools with conditional mass of $`W_B`$ at least $a$. Greedily choose a maximal list of these pools so that $`\nu(B_i\cap B_j)\le n-d`$ for distinct listed pools. For any such pair the intersection of their events is exactly $`W_{B_i\cap B_j}`$, using the **same** chosen witness. By (3) it has conditional mass at most $`a^2/4`$. There are fewer than $`\lceil 2/a\rceil`$ pools for large $n$. Otherwise the first $`\lceil 2/a\rceil`$ events have union mass greater than one by the first two inclusion-exclusion terms.

By (3), each listed pool contains a matching of size greater than $`n-d`$. Extend one such matching arbitrarily to a permutation $`\tau_i`$. For any qualifying pool $B$ choose a listed pool sharing a matching of size greater than $`n-d`$, using maximality. There are fewer than $d$ cells in $B$ outside the listed pool and fewer than $d$ cells of the latter outside $`\tau_i`$. Thus

```math
|B\setminus\tau_i|\le 2d .
```

Take the union of these lists of permutations over prescriptions of size through $p$. This yields a fixed list $`\mathcal T`$ of size at most $`n^{2p+2C+405}`$ for large $n$, by counting prescriptions. Repeated templates may be merged. The list does not depend on any later designation of bad inputs.

**Consequence.** For any subevent of $`m\ge n/4`$ of probability at least $`n^{-C}`$, there is one template $`\tau\in\mathcal T`$ and one prescription $P$ of at most $p$ pairs such that on conditional probability at least $a$ we are in this subevent and

```math
|\sigma_\pi\setminus(\pi\cup\tau)|\le2d.                           \qquad (4)
```

Apply (2) to the subevent with the already chosen witnesses and select the one template for the resulting pool. No summation over the whole list is needed in this conclusion. The list length will instead matter in the size of the auxiliary circuit. This argument is purely existential, appropriate for the nonuniform lower bound.
