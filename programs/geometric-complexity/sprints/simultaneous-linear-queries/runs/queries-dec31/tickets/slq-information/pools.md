# How much common side information repairs the lists?

There is a sharp gap between the local rank witnesses in [the separation](local.md) and the amount of common side information needed to make those same lists work. Even the addresses **within** a much larger pool can be left to the designer. This result is about pools assigned independently of the query geometry. It cannot be used as an unrestricted lower bound.

## Exact tradeoff

Keep $`n=u^2,L=u^3,K=u^4,Q,E_a`$ as in [the separation](local.md#statement). Assign a uniformly random ordering of the $L$ cells independently to every nonzero query. For a pool size $p$, its allowed pool is the first $p$ indices. Reveal *all* orderings before the designer chooses the $L$ real readings and an additional common subspace $F$ of dimension at most $f$ of free real linear forms. For each query separately, the designer can use any subset of its pool together with $F$. Count how many independent linear combinations of the $u$ outputs can always be recovered, even allowing which combinations to depend on the query. As before, addressing and linear coefficients are independent of the matrix and of the values read.

With probability tending to one, simultaneously for every integer $`0\le p,f\le n`$, the maximum guaranteed number is exactly

```math
         j_*=\min\left(u,\left\lfloor\frac{p+f}{u}\right\rfloor\right).     \qquad (14)
```

Thus the least common dimension for full recovery is $`n-p`$. In particular take the first $s$ entries as the lists in (7). Their local real witnesses cost zero extra readings. To make the lists work globally costs $`n-s`$ extra common dimensions. Even if allowed to expand each list to the first $`n-1`$ entries and completely redesign the dictionary, one common dimension is still necessary. The guarantee in (14) also holds if one can choose one pool out of $`\lfloor K/16\rfloor`$ independently ordered options per query. One cannot mix options in a single answer.

**Achievability.** Use the subspace of matrices supported on the first $`j_*`$ output columns, of dimension $`d=uj_*`$. If $`d=0`$ there is nothing to show. Choose $`L+f`$ vectors there such that every $d$ are independent, for example Vandermonde vectors at distinct real points. Give the last $f$ for free. Every pool together with the free space spans that entire subspace, so the corresponding output columns are recovered.

**Necessity.** Fix $`1\le j\le u`$ with $`p+f\lt uj`$ and a dictionary and common space for now. For a single pool, its span together with $F$ has dimension at most $`p+f`$. The nonzero queries for which this space contains at least $j$ directions of $`E_a`$ number at most $`K^b-1`$, where $`b=\lfloor(p+f)/j\rfloor`$. This is the [direct sum and pivot argument](conditioning.md#exact-conditioning). The marginal distribution of a pool is the same at every query. For $m$ options the expected number of queries with a successful option is therefore at most $`m K^b`$. We can take

```math
          m=\left\lfloor K^{u-b}/16\right\rfloor,                     \qquad (15)
```

which is at least the claimed menu size. Successes are independent across queries for the fixed dictionary and common space. Writing $`N=K^u-1`$, the probability of at least $`q=\lceil N/2\rceil`$ successes is at most

```math
    \frac{(m K^b)^q}{q!}\le \left(\frac{e K^u}{16q}\right)^q
        =\exp(-\Omega(N)).
```

For the first inequality sum the probabilities for each subset of $q$ different successes. The power counts all their orderings and also permits repetitions.

Now use [the zero-pattern proof](local.md#why-no-global-dictionary-works) with $n$ extra columns to specify $F$ by any $f$ generators padded by zeros. The test is a rank difference between the columns for $F$ and the pool, and those same columns with a basis of $`E_a`$ appended. It is determined by the same type of minors. There are still just $`\exp(O(u^7\ln u))`$ patterns for **all possible pools and queries together**, since the variable count is at most $`n(L+n)`$ and the minors have at most $n$ columns. Union bound over their fixed representatives and the polynomially many $`p,f,j`$. One can draw $`K^u`$ orderings per query and use the indicated initial number of options in each test. This proves (14), even with the larger failure tests (15). No success on half the grid at a strictly higher guaranteed dimension is possible in this model. By intersection of high probability events the first option's lists of length $s$ can simultaneously obey every conclusion of the separation.

## Where a transfer would have to improve

To transfer this result by forcing an arbitrary successful list of length $t$ inside a uniform pool of size $p$ with $`t\le p\lt n`$, the hit probability of one option is

```math
       \frac{\binom pt}{\binom Lt}\le(p/L)^t\le u^{-t}.
```

Even the largest option count (15) is at most $`u^{4u}`$. The sufficient event of containing a given witness is therefore negligible for $`t\ge 5u`$. To use this argument at either smaller lower target one would need a theorem forcing many sufficiently different alternative witnesses for the same query, or a different correlated distribution of pools admitting a uniform rank bound. The next calculation limits the first possibility.

## Even many disjoint shortest lists can be hard to hit

We now give an adverse **real** dictionary at the rate of the [CONSTRUCT and TENSOR tables](conditioning.md). It uses full storage and has no compulsory common cell. Every query has polynomially many disjoint shortest lists. Yet with high probability even exponentially many independently sampled pools, each of size below $n$, contain **no** successful list for **any** nonzero query.

Use the CONSTRUCT parameters at the revision in [the conditioning note](conditioning.md) but replace its table width $g$ by $`\lfloor g/2\rfloor`$. The number of leaves read increases by at most a constant factor for large $u$ and the table multiplier is at most $`\sqrt u`$. Denote this new list bound by $s_0$ and the true minimum for each nonzero query in this starting dictionary by $`t_a`$. Thus

```math
     t_a\le s_0,\qquad
     s_0=\Theta\left(u^2\left(\frac{\log\log u}{\log u}\right)^{3-\log_2 7}\right).
```

Here the order for $`s_0`$ follows from the actual count of group pairs times leaves, not a lower bound for any shortest list. In particular $`2s_0\lt n`$ eventually.

Set $`h=s_0`$, $`m_0=\lfloor u^{1/4}\rfloor`$. Partition the $L$ indices as evenly as possible into $`m_0`$ groups. Each group has room for a copy of the entire starting dictionary and at least $h$ zero forms, since $`s_0\sqrt u+h=o(L/m_0)`$. Fill remaining slots with zeros. Call these old forms $`D_i`$. Choose separate generic subspaces $`H_b`$ of dimension $h$ of $V$ for the groups $b$, and at each position in group $b$ store one form

```math
                         D'_i=D_i+v_i,\qquad v_i\in H_b .
```

Use independent generic coefficients within each group. These choices are fixed before the query. For $X$ any sample and $A$ any set of groups, let $`X_A`$ be its cells in those groups and $`D(X_A)`$ the span of their **old** forms. The exact new joint rank with every $U$ in the finite family consisting of zero and all joint query spaces is

```math
 \dim\left(U+\mathop{\mathrm{span}}\nolimits\{D'_i:i\in X\}\right)
  =\min\left(n,\ \min_A\big\{|X\setminus X_A|+h|A|
                        +\dim(U+D(X_A))\big\}\right).                \qquad (16)
```

Indeed use the [representatives argument for (13)](local.md#realization-for-the-fixed-region) modulo $U$ on the affine choices $`D_i+H_b`$. Once a group occurs in the minimizing subfamily, including every other sampled position of that group costs at most one new dimension per position and makes the count of remaining positions drop accordingly. For any full set of such groups, the span together with $U$ is the sum of $`U+D(X_A)`$ and their auxiliary spaces. Its dimension is $`\min(n,\dim(U+D(X_A))+h|A|)`$ for generic auxiliary spaces. A group with no sampled cells need never be included. Taking the outer minimum with $n$ gives (16). As before finitely many nonzero minor requirements suffice, first for the spaces and then for the offsets. One can also take the stored forms dense and arbitrarily close to parallel after normalization by the open-neighborhood argument of [the conditioning test](conditioning.md).

**All shortest lists.** For a successful sample with $`|X|\lt n`$ the ranks in (16) at zero and at $`E_a`$ agree and are below $n$. Take a minimizing $A$ for $`E_a`$. Its cost cannot go below the minimum at zero when $`E_a`$ is removed, so $`E_a\subseteq D(X_A)`$. This forces $`|A|\ge1`$ and $`\dim D(X_A)\ge t_a`$, by choosing a basis from those old forms. The rank at zero is therefore at least $`h+t_a`$, so at least that many probes are necessary. Conversely each group can use an old optimal list and $h$ transformed zero positions. Those positions span its entire auxiliary space by genericity. Subtract the offsets to decode. Thus the true new minimum is exactly $`h+t_a`$, and $`m_0`$ such lists are pairwise disjoint. Equality in the lower bound requires one group and no cells outside it.

**Stress on the whole dictionary.** If every group contributes at most $h$ indices to $X$, (16) reduces to $`\min(n,|X|+\dim U)`$ because $`h|A|\ge |X_A|`$. Therefore no such sample of size below $n$ can serve even one nonzero query in full. For $`|X|\le n-u`$ it recovers no nonzero query direction. These assertions cover arbitrary recombinations across groups. They persist if one first conditions on up to $`\lfloor h/2\rfloor`$ handpicked readings and then takes a pool contributing at most $`\lfloor h/2\rfloor`$ per group, provided the same total size limits hold.

A uniform pool of size less than $n$ has probability at most

```math
     m_0\binom{n}{k}(2/m_0)^k\le m_0(2en/(k m_0))^k
                         =\exp(-\Omega(h\ln u)),\qquad k=\lceil h/2\rceil ,
```

of taking at least $k$ cells from some group. For a specified $k$ draw positions the without-replacement probability is bounded by the group fraction to the $k$th power. Here $`n/h`$ grows only polylogarithmically. Union over $`K^u`$ pools for each of the fewer than $`K^u`$ nonzero queries still costs a vanishing probability, since $`h/u\to\infty`$.

This rules out a transfer based solely on there being many disjoint efficient witnesses. The common cost of exposing an entire auxiliary space of one group, and redesign that drops the offsets, remain genuine escapes. The example does not assume a minimum over dictionaries. It therefore supplies no implication from a hypothesized optimum below either remaining threshold.

**Finite check.** [regions.py](regions.py) tests the earlier rank formula used in the local comparison on two overlapping three-element lists at $`u=2`$. It verifies (11) with the groups restricted to those two queries against a concrete real dictionary for all 256 subsamples and six test spaces, 1,536 exact ranks. Run `python3 -B regions.py` in this directory. This tests the realization step in isolation. The small lists are outside (7). The tradeoff and (16) are hand proofs.

## At the two remaining thresholds

The preceding examples concern the known access rate. Here is a **conditional** test at either remaining rate. It rules out a proposed necessary condition for *all* cheap representations as an easier intermediate goal, unless one can already exclude those representations. It does not preclude imposing the condition by redesign.

Take either $`B(u)=u^{3/2}`$ or $`B(u)=u^2/\ln u`$. If there is an unbounded sequence with $`T(u)=o(B(u))`$, there is also an unbounded sequence of sizes $v$ with dictionaries of cost $`o(B(v))`$ satisfying both of the following.

* Every nonzero query has a growing number of pairwise disjoint shortest lists in the supplied dictionary.
* With probability tending to one, no pool among $`(v^4)^v`$ uniform random pools of size $`v^2-1`$ per query for all the queries recovers even one nonzero output direction, **even after adding any** $`\lfloor v\ln v/2\rfloor`$ extra chosen cell indices to each pool. The additions may be made after seeing the pools. Independence between pools is unnecessary.

For the proof choose a growing integer $`m\le\sqrt u`$ so slowly that $`\sqrt m\,T(u)/B(u)\to0`$. Set $`v=mu`$. Partition both axes into $m$ blocks of length $u$. Every entry below $`v^4`$ has at most two digits in radix $`u^4`$. On each of the $`m^2`$ rectangles run the starting scheme on those two input digits using the same stored cells. Sum over input blocks and apply the place values. This takes at most $`m^2 u^3`$ readings stored and $`2m^2 T(u)=o(B(v))`$ read. For the second rate use $`\ln v/\ln u\le3/2`$.

Write $`h=\lceil v\ln v\rceil`$. Choose a surjective linear map $`P:\mathbb R^{v\times v}\to\mathbb R^h`$ such that on each nonzero $`E_a`$ any $v$ rows of $P$ are independent. For each such test a determinant is nonzero for some choice by extension from the $v$-dimensional space. Include a surjectivity minor and take a finite product. Fix a right inverse $R$. Replace every lifted reading $D$ by $`D-RPD`$ and include the $h$ forms $`R e_i`$. Make $`b=\lfloor m/2\rfloor`$ identical copies of this entire dictionary. Storage is at most $`b(m^2 u^3+h)\le v^3`$ eventually. Zero padding to $`v^3`$ is harmless. Read one set of all $h$ additional forms and restore the old readings by addition. The new cost is at most $`2m^2 T(u)+h=o(B(v))`$. Any shortest list for a nonzero query uses no repeated forms or zeros, so it can be taken in each copy separately.

Only the $bh$ additional positions project nontrivially under $P$. Each supplies a single coordinate axis. Any nonzero member of $`P(E_a)`$ has at most $`v-1`$ zero coordinates. In particular a list recovering even one nonzero direction must include at least $`h-v+1`$ additional positions. A successful augmented pool would thus have to hit at least $`k=\lceil h/3\rceil`$ of them before augmentation for large $v$. For each pool this has probability at most

```math
       \binom{bh}{k}v^{-k}\le (3eb/v)^k
                  =\exp(-\Omega(v\ln^2 v)),
```

since $`v/b\ge 2u`$ and $`\ln v\le (3/2)\ln u`$. Union over fewer than $`v^{8v}`$ query and pool pairs proves the claim. Here too, one can intentionally read all $h$ additional forms first. A rank argument must account for that choice or show why a different dictionary can be used.

Thus at either rate, excluding all dictionaries with these two adverse properties is equivalent to the desired asymptotic lower bound. In particular, a general assertion of enough alternative witnesses to make uniform pools work would carry the full burden of the lower bound. There is no assumption here that a violation actually exists.
