# Higher-degree rank inequalities with the same list in every factor

**DIMENSION · author extension of the [fractional obstruction](rank.md).** Use the same dense real dictionary, with the probe groups in that proof. Let $`M=\mathbb R^{u\times u}`$. For a positive number of copies $k$ and a matrix $`Z\in\mathbb R^{u\times k}`$, write $`H(a,Z)=(az_j^\top)_{j=1}^k`$ and $`D_i\otimes v=(v_jD_i)_{j=1}^k`$.

## Result

Let $`P:M^k\to\mathbb R^{p\times q}`$ be any homogeneous polynomial matrix of positive degree $d$. Expand

```math
 P\left(\sum_i D_i\otimes v_i\right)=\sum_T P_T(v).
```

Keep together all terms whose set of distinct labels with positive exponent is **exactly** $T$. Define $`c_T=\max_v\mathrm{rank}\,P_T(v)`$. If a single list $S$ answers $a$, it necessarily satisfies

```math
 \mathrm{rank}\,P(H(a,Z))\le\sum_{T\subseteq S} c_T . \qquad (1)
```

The decoder supplies one vector per reading, zero outside $S$. We use rank subadditivity only after grouping the terms, so all cancellations within a group are allowed.

**Obstruction.** For every integer $`1\le r\le u/512`$ and sufficiently large $u$ there is one distribution on sets of size at most $`r+16r\cdot48(3u-1)`$ for which

```math
 \mathrm{rank}\,P(H(a,Z))
 \ \le\ \mathbb E_S\sum_{T\subseteq S} c_T \qquad (2)
```

simultaneously for all real queries, all $`k,p,q,Z`$ and all such $P$ of degree at most $r$. More generally it suffices that every nonzero charge uses at most $r$ distinct indices. One may intersect the size bound with the storage cap. The distribution depends on the dictionary and $r$ alone.

Thus nonnegative mixtures of (1), even over different tests picked after seeing the query and dictionary, cannot force $`\Omega(u^{3/2})`$ using degree $`o(\sqrt u)`$ or $`\Omega(u^2/\log u)`$ using degree $`o(u/\log u)`$. A mixture that gave a strict contradiction for every set below such a budget would contradict (2) on averaging. This leaves open simultaneous *integral* feasibility and arguments using cancellations between different sets $T$. The much cheaper distribution for ordered terms below distinguishes those two expansions.

## Proof

Use the probe weights $`\lambda_i`$ in [rank.md](rank.md), of sum $`M_0=48(3u-1)`$ and maximum at most $`51/u`$ since every block has length at least $`u/17`$ eventually. For fixed $Z$, each label belonging to a probe has a fixed decoder vector $`v_i^*`$ for its own probe, by [coefficient recovery](pair.md). Use zero on other labels. Put $`Y_i=D_i\otimes v_i^*`$. For every linear matrix map $A$ we have the slightly more precise form of the earlier inequality

```math
 \mathrm{rank}\,A(H(a,Z))\le\sum_i\lambda_i\,\mathrm{rank}\, A(Y_i).
```

Indeed the proof via the three times average rank bound uses these very decoders before maximizing per label. The inequality is uniform in $A$, even with other parameters fixed arbitrarily.

Write $`P(X)=F(X,\ldots,X)`$ with $F$ symmetric multilinear over the reals, by symmetrizing the factors of each monomial. Apply the inequality to one argument at a time, holding all others fixed. This yields

```math
 \mathrm{rank}\,P(H(a,Z))\le
 \sum_{i_1,\ldots,i_d}\left(\prod_{j=1}^d\lambda_{i_j}\right)
 \mathrm{rank}\, F(Y_{i_1},\ldots,Y_{i_d}). \qquad (3)
```

Group the words on the right by support $T$, of size $`1\le t\le d`$. For each vector of positive multiplicities $`\beta`$ of total $d$ on $T$, the corresponding coefficient matrix in $`P_T((z_i v_i^*)_i)`$ is $`d!/\prod_i\beta_i!`$ times the symmetric multilinear value in (3). Its rank is at most $`\binom{d-1}{t-1}c_T`$. Indeed only that many monomials occur. Evaluations span the dual of their span since a polynomial over the reals vanishing everywhere is zero. Extract the coefficient by at most that many scalar-weighted evaluations and use rank subadditivity. In particular if $`c_T=0`$, all these terms vanish.

The total weight of the words of support $T$ is bounded by

```math
 d^t\left(\sum_{i\in T}\lambda_i\right)^{d-t}\prod_{i\in T}\lambda_i .
```

Mark one distinct position per required label, then sum freely over the rest. For $`t\le r`$ the sum inside parentheses is at most $`1/4`$. The total multiplier of $`c_T\prod_{i\in T}\lambda_i`$ in this estimate is therefore bounded by

```math
 2^d d^t 4^{t-d}\le(4t)^t
```

using $`d/t\le 2^{d/t}`$. This last step absorbs arbitrary positive multiplicities.

Choose each label independently with probability $`p_i=8r\lambda_i\le1`$. Replace outcomes larger than $`r+16rM_0`$ by the empty set. For every nonempty $T$ of size at most $r$, the retained probability of containing $T$ is at least

```math
 \frac12\prod_{i\in T}p_i
 \ \ge\ (4t)^t\prod_{i\in T}\lambda_i .
```

In fact, conditioned on inclusion of $T$ when it has positive probability, the expected number of further labels is at most $`8rM_0`$. Markov gives the bound. This proves (2) by summing over $T$.

## Ordered terms

A weaker test takes a multilinear $F$, possibly nonsymmetric, and charges each ordered word separately by the maximum rank of $`F(D_{i_1}\otimes v_{i_1},\ldots,D_{i_d}\otimes v_{i_d})`$ over a common assignment $v$. For this expansion one distribution of cost at most $`r+4M_0`$ suffices for *any* $`r\ge1`$ and all degrees through $r$. Use probabilities $`2\lambda_i`$, truncate as before and apply (3) directly. A word of support $T$ has weight at most $`\prod_{i\in T}\lambda_i`$, which is covered by its inclusion probability. The difference between $`O(u+r)`$ and $`O(ur)`$ is an upper bound on the cost of accommodating the different tests. It is not a lower bound on what grouping gains.

## Verification and limit

[Rounding.lean](Rounding.lean) proves the product measure's normalization and inclusion probabilities, the exact moment of the number of extra labels on the inclusion event and the truncated inclusion inequality used above. It works by finite sums, including zero-probability events. The printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The matrix estimates, polarization and application of the bounds are hand arguments.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Rounding.lean")
node graph/github_math.cjs "$d/powers.md"
```

The starting rank comparison is due to [Lakhani and Mukhopadhyay, Lemma 3.3](https://eccc.weizmann.ac.il/report/2026/185/revision/1/download/#page=12). The support grouping and distribution here concern the specific common-list inequalities. Priority remains open. No distribution here is asserted to recover a single hard query. The same dictionary has an actual homogeneous annihilator of degree $`u^3`$ for lists up to a constant times $`u^2`$ by [exterior compression](compression.md).
