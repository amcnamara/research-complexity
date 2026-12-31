# What a common sample can reveal

**INFORMATION · exact real readings.** The quadratic target has counterexamples. [CONSTRUCT](../slq-construct/construction.md) at `25edad1cd6c1e951330dc872b752f1312f198a32` and [TENSOR](../slq-tensor/proof.md) at `e45cfb1a888ab3eb8c60c6a2328d052900ef5d57` use a growing radix and Strassen tables. My [binary digit proof](proof.md) at `2546aa44c06618c9db0788f19a602aa12f364be5` was derived independently and has a weaker logarithmic factor. Credit the sharper shared-list rate to CONSTRUCT and the parallel TENSOR observation. All three build on the idea of tabulating short patterns, as in RECURSE's [sign control after (19)](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. None supplies a circuit or a pair of lifts.

Here is a stronger adverse test for sampling. At the sharper access rate, **every sample of up to half the access budget** can be made to have the minimum possible intersection with every span of query outputs. This holds even for samples chosen after seeing the dictionary and query. The whole list still works. There is no uniform lower bound on conditioning quality of the measurement bases.

## Exact conditioning

Let $`n=u^2`$ denote the data dimension here, $`K=u^4`$, $`L=u^3`$, $`E_a=\{az^\top:z\in\mathbb R^u\}`$, and $`E_B=\sum_{a\in B} E_a`$. For a sample of indices $X$, let $F$ be the span of its readings viewed as linear forms, of dimension $r$. Conditioning on their values leaves a fiber parallel to the common kernel. Its annihilator is $F$. For any nonempty fiber the remaining number of independent scalars in the answers for $B$ is exactly

```math
    \dim(F+E_B)-r=u\dim(\mathop{\mathrm{span}}\nolimits B)-\dim(F\cap E_B).       \qquad (5)
```

Indeed the output forms restrict to the kernel with exactly that rank. The first dimension on the right comes by choosing a basis of queries and taking its independent copies in the $u$ columns. If $`S_a`$ denotes a successful list, the left side is at most $`|(\bigcup_{a\in B} S_a)\setminus X|`$. This charge does not assume precision, randomness of $W$, or even numerical stability.

For any independent queries the spaces $`F\cap E_a`$ are in direct sum inside $F$. Thus, for $`1\le j\le u`$, those nonzero queries saving at least $j$ dimensions individually span at most $`\lfloor r/j\rfloor`$ dimensions. Projection to pivot coordinates bounds their number on the grid by $`K^{\min(u,\lfloor r/j\rfloor)}-1`$. At $`j=u`$ this includes full recovery from the sample. It cannot be applied to the sum of savings on *dependent* queries.

## The loss in sampling

If every list has size at most $s$, a uniform sample of $w$ cells has probability at least

```math
   p=\sum_{i=0}^{u-j}
     \frac{\binom{s}{i}\binom{L-s}{w-s+i}}{\binom Lw}
```

of missing at most $`u-j`$ members of a specified list. Pad the list to $s$ first and take out-of-range binomials as zero. In this event (5) for that one query saves at least $j$ dimensions. Therefore $`(K^u-1)p\le K^{\min(u,\lfloor w/j\rfloor)}-1`$. The bound with $w$ in place of $r$ is deliberately the cardinality-only version.

For this inequality to constrain the list we need $`w\lt uj\le n`$. In that regime a union bound on captured subsets gives $`p\le 2^s(w/L)^{s-u+j}\le 2^s u^{-s+u}`$ for $`s\ge u`$. When $`s\ge 6u`$ even $`K^u p\lt1`$ for large $u$. If $`w\lt j`$, then $`p=0`$. Thus this particular sufficient event stops at linear scale. It does not exclude better use of overlaps or extra saved directions.

## A dictionary with no early information in any small sample

Start with *any* successful real dictionary of size $`L_0`$ and common cost $s$. Fix $`1\le h\lt n`$ with $`L_0+h\le L`$. For **any fixed finite** collection of subspaces $U$ of the space of linear forms, there is a new dictionary of $L$ readings, with access at most $`s+h`$, such that for every $`|X|\le h`$ and every specified $U$,

```math
      \dim(F_X+U)=\min(n,|X|+\dim U).                                \qquad (6)
```

Include zero and all $`E_B`$ in this collection. Then (5) is as large as possible for every joint output after every such sample. In particular **no nonzero direction at any one nonzero query** can be learned if $`h\le n-u`$. This refers to exact information on arbitrary real matrices. Some distributions on discrete matrices behave quite differently.

Pad the old readings $`D_i`$ by zeros to $`L-h`$. Use $h$ common auxiliary readings $`H_1,\ldots,H_h`$, and replace each old reading by

```math
                   D'_i = D_i+\sum_{j=1}^h c_{ji} H_j.
```

Take the same old indices and all auxiliary indices. Subtract the common contributions, then use the old decoder. For fixed $X,U$, (6) is the nonvanishing of some maximal minor after quotienting by $U$ (vacuous for zero rank). It is attainable. Keep the coefficient columns of the sampled auxiliary readings equal to their unit vectors. Set each sampled replacement's coefficient column to a distinct remaining unit vector. The sampled forms can now be prescribed arbitrarily by choosing distinct $`H_j`$, compensating for the fixed offsets $`D_i`$. Take a nonvanishing minor from each test. Their finite product is a nonzero real polynomial, so its complement of zeros is dense. This proves all tests simultaneously.

Even the following simultaneous perturbation is possible. Take a matrix $J$ of all ones and a large positive scale $M$. In the scaled space target $`H_j/M=J`$ for every $j$ and $`c_{ji}=1/h`$ for every replacement. As $M$ grows, the offsets divided by $M$ tend to zero. In an open neighborhood of these parameters all scaled matrices are arbitrarily close to $J$. Choose parameters satisfying all minors there. All entries are nonzero. Every basis picked from the dictionary can have arbitrarily poor condition number, even after normalizing each reading to length one. For fixed $u$ every such basis approaches the same rank-one array of identical normalized rows as the neighborhood shrinks and $M$ grows. There are finitely many bases. The dictionary spans the whole space since it still answers the coordinate queries. Taking differences recovers the old forms exactly regardless of conditioning.

**At the actual rate.** In the cited CONSTRUCT construction take $s$ equal to its fast-branch list bound. Eventually $`s=o(n)`$, $`L_0\le us`$ and

```math
 s=O\left(u^2\left(\frac{\log\log u}{\log u}\right)^{3-\log_2 7}\right).
```

Hence $`h=s`$ fits, with access $`2s`$ at that same order and (6) through $s$. For a different tradeoff take $`h=\lfloor\sqrt{sn}\rfloor`$. Then $`h/(h+s)\to1`$ and $`h+s=o(n)`$, with a weaker rate. These conclusions concern all samples of the stated sizes, including subsets of the chosen list. They do not hide information once the auxiliary readings are all known and further probes are charged.

## The other controls

* The table decoder in [the proof](proof.md) gives a row block for each $a$ supported on a single list, with product $`a^\top\otimes I_u`$ against the flattened dictionary. The auxiliary subtraction is another linear map using just the enlarged list. A single output costs at most $u$ coordinate readings. Any $`u^2`$ fixed queries can instead have all answers tabulated in $`u^3`$ cells. Both tricks miss the full joint family.
* With $`j=u`$ the pivot estimate counts at most $`K^{\lfloor |X|/u\rfloor}`$ queries including zero for a given sample. At $`|X|=3u`$, even $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt K^u`$ eventually. A union bound over separate lists has already lost the test.
* At $`b=\lfloor u/2\rfloor`$, some query needs more than $b$ nonzero contributors at each output column. Indeed projection to one column and the pivot bound exclude a fraction at most $`uL^bK^{b-u}\lt1`$ from being such a query for large $u$. If each stored form touches at most $q$ columns, counting incidences gives $`u(b+1)/q`$. In (6) one may have $`q=u`$ and exact cancellations using the same enlarged list. Invertible output mixing preserves (5) and (6) for the query subspaces by applying the corresponding isomorphism to all forms.

## Verification

[Tables.lean](Tables.lean) checks the recursive block argument over any additive commutative group of values. Apply it to the group of real linear forms on the input. Theorem `many` gives index sets of sizes $`2^m,7^m`$, a fixed table per leaf and one address per leaf with each entry bounded by $`2^m b`$ for inputs bounded by $b$. Every entry of the product is in every additive subgroup containing those readings, hence in their real span. Restrict the tables to the indicated finite box. This also covers larger digit radices. The choice of parameters, placement of blocks, final digit weighting, asymptotics and conditioning argument are hand proofs. The reported axioms for `grow`, `combine` and `many` are `propext`, `Classical.choice` and `Quot.sound`.

[check.py](check.py) enumerates exact block readings on every left basis input for three small block shapes. It checks all binary inputs for the smallest shape and all digit units plus two further inputs for the others. Separately it checks all 7,140 pairs of readings and nonzero queries combined for a dense eight-cell example at $`u=2`$ with two almost parallel auxiliary forms. These are component tests. The tiny blocks do not test an asymptotic improvement at small sizes.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information
python3 -B "$d/check.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tables.lean"
)
```
