# A cost for each occupied row on every short witness

**WIDTH · sharing · candidate.** [A first local bound](local.md) allows each phase to have arbitrary internal behavior. There is a stronger conclusion even for arbitrary subsets of nonconsecutive phases selected **separately for every row**. Retain the [one-permutation restriction](matching.md#one-permutation-for-unrestricted-length), its colour pin, and the same interface. Only actual vertex names have to cross each switch.

**Conclusion.** Fix a polynomial-size program and any constant $C$. At all sufficiently large even $k$ there is one positive for which the following holds on **every** accepting path with $`p\le Ck/\log_2 k`$ wiring phases. Even given all the data, nearly every occupied row individually requires $`\Omega(k/\log k)`$ of these phases to certify its disjointness clause. More precisely for every fixed $`\varepsilon\gt0`$ at most $`\varepsilon k`$ occupied rows can use fewer than $`c_\varepsilon k/\log_2 k`$ phases, for a positive constant depending on $`\varepsilon`$, $C$ and the size exponent. All those phases may be shared between arbitrarily many rows. The statement is about what the chosen endpoints jointly imply. In particular, if there is a witness with few phases, **the sum of the minimum numbers of phases needed per occupied row is $`\Omega(k^2/\log k)`$**. This sum is not a count of physical vertices.

## One inequality for all phase counts

Use any library of $`s\ge2`$ predicates on permutations fixed before drawing the input. In a program one may take all $`S^2`$ wiring-only reachability predicates between pairs of physical vertices, with constants allowed. Set

```math
 \lambda=\log_2(2s),\qquad H(j)=j\lambda+4\log_2 k .
```

Choose a uniform permutation $`\pi`$ independently of a uniform half-set $Z$ of columns. As in [the local test](local.md#what-the-verifier-is-given), $`X=\pi^{-1}Z`$, $`Y=\overline Z`$ as sets, so the input is positive. Each list $L$ of $j$ library predicates defines their intersection $`B_L`$. Write $`J_i(B)=\{\sigma(i):\sigma\in B\}`$. The empty list gives all permutations.

With probability at least $`1-2(k+1)/k^4`$ the following hold for **every** list of **any** finite length.

1. If $`\pi\in B_L`$ then $`|B_L|\ge k!\,2^{-H(j)}`$.
2. If $`J_i(B_L)\subseteq Z`$ then $`|J_i(B_L)|\le H(j)`$ for every such $i$.

For the first, a fixed smaller set is hit with probability less than $`2^{-H(j)}`$. For the second, the probability that a fixed set of more than $`H(j)`$ columns lies in a uniform half-set is at most $`2^{-H(j)}`$, by sampling without replacement. Sum over $k$ rows and over the at most $`s^j`$ lists at each $j$, using $`\sum_{j\ge0}s^j 2^{-H(j)}=2/k^4`$. The design and the library can vary with the input length. There is no postselection of a particular accepting path.

Fix such a draw. For any accepting path, let $B$ be the intersection for the ordered list of its $p$ wiring phases. The original data paths and any witnessing paths for the prescribed wiring predicates concatenate. Therefore every $`\sigma\in B`$ must send each occupied $i$ into $Z$. For $`i\in X`$ let $`r_i`$ be the least number of wiring phases whose predicates already imply this for $i$. The entire list suffices. If $`B_i`$ is the larger set obtained by retaining such a minimum sublist, then

```math
 J_i(B)\subseteq J_i(B_i)\subseteq Z,\qquad |J_i(B)|\le H(r_i).
```

This is the crucial order of choices. All these bounds constrain **the same** $B$, even though each sublist may be different. For any $`U\subseteq X`$ of size $`u\ge1`$ there are at most $`(k-u)!`$ completions of a prescribed injective image tuple on $U$. Counting noninjective tuples as well for an upper bound gives

```math
 k!\,2^{-H(p)}\le |B|\le (k-u)!\prod_{i\in U}H(r_i).
 \qquad (1)
```

There is no factor counting how the $u$ sublists were selected or how much they overlap. The same proof even allows each row to use an arbitrary list of predicates from the library whose conjunction is implied by $B$, in place of a sublist.

By arithmetic and geometric means and $`u\le k/2`$,

```math
 \lambda\left(\frac1u\sum_{i\in U}r_i\right)+4\log_2 k
 \ \ge\ \left(\prod_{i\in U}H(r_i)\right)^{1/u}
 \ \ge\ \frac{k}{2}\,2^{-H(p)/u}.
 \qquad (2)
```

If $`p\le Ck/\log_2 k`$ then $`H(p)=O(k)`$ at polynomial size. Take $U$ to be the $`\lceil\varepsilon k\rceil`$ cheapest occupied rows for $`0\lt\varepsilon\lt1/2`$. The right side of (2) is a positive constant times $k$. This proves the conclusion, including the sum by taking $`U=X`$.

Conversely suppose every positive has a witness on which some fixed positive fraction of the occupied rows have average certificate size $`O(k^{1-\delta})`$ for fixed $`0\lt\delta\le1`$. On our hard positive (2) gives

```math
 H(p)\ge u\big(\delta\log_2 k-O(\log\log k)\big).
```

Such witnesses on **all** positives require $`\Omega(k)`$ worst-case phases, even if a row may pick unrelated fragments at arbitrary places and even with unrestricted path length. The direct scan meets this order. Thus merely giving each row a few scattered checks, or even allowing a fixed sublinear power of the length in rows, does not close the phase gap.

## Description length instead of a phase list

An equivalent necessary cost can be imposed on a fixed decoding convention for permutation predicates. Give any finite binary string $z$ a predetermined interpretation $`B_z`$ independent of the current data. The decoder can even have the actual permutation as side information. Condition on that permutation for the following count, since the random half-set is independent of it. The original library defining the full transcript remains fixed in advance. At once for all strings, except on draws of probability at most $`2/k^3`$, the inclusion $`J_i(B_z)\subseteq Z`$ implies $`|J_i(B_z)|\le 2|z|+4\log_2 k`$. Use the same union bound with $`2^j`$ strings of length $j$. Combine with the first event above. If $`B\subseteq B_z`$ and $`B_z`$ certifies row $i$, replace $`H(r_i)`$ in (1) by $`2|z|+4\log_2 k`$. Thus at the proposed phase count, almost all occupied rows need linear individual description length for such consequences. The decoder may know the program and the length and even have different fixed conventions by row. Giving the decoder the data for free to **define** $`B_z`$ would invalidate independence. The data are given for free when **testing what follows** from $`B_z`$.

## Scope of the obstruction

The permutation restriction is a literal projection of full prints with both orders legal. It has linear site overhead and uses promised inputs only. Consequently these requirements apply to every proposed common program on all orders, free to redesign the implementation and to choose either mixed answer at every point. They also apply to programs with the simultaneous length target. They count needed references to shared evidence per row. A single group of phases can impose many constraints jointly. Neither (1) nor (2) bounds how many times a phase may contribute to such joint implications. Charging these references as independent computations would assume the missing step.
