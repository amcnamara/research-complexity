# A support obstruction with no integrality hypothesis

Use the [single-action model](single.md) and write $J$ for merged support. **Candidate.** Closure of the support under either full axis forces at least $`2^{\Omega(n)}`$ terms when $`n+1\le m\le2n`$. The signed coefficients may be arbitrary reals and need not respect the action. Degree may be as large as $`mn`$. Both kinds of pair sources may be used. In fact the table bounds the size of the union of the indicated translates of *any* proof support from below. Put $`a=\lfloor n/2\rfloor`$, $`h=n-a`$.

| Union of translates | All $`m\gt n`$ | $`m=n+1`$ | $`m=2n`$ |
|---|---|---|---|
| Rows | $`2^n/(n+1)`$ | $`2^n/(n+1)`$ | $`2^n`$ |
| Holes | $`(m/(m-h))^a`$ | $`(2^{n+1}-1)/(2(n+1))`$ | $`(4/3)^a`$ |

For a rational proof with support closed under one action, mass $M$ at common denominator $D$ satisfies $`MD\ge J`$. Thus a polynomial-mass proof at twice as many rows requires a denominator with at least linearly many bits even under just one such closure. The argument charges only empty-row columns.

## Why every partial matching forces a completion

Use the [surplus design, (3)–(5)](../ge-surplus-degree/width.md) at `630d0afc5f1a1e5fd9e7af1756c500c24d6f0719` on many different restrictions. Prescribe any partial matching $P$ of cells. Set them to one and every other cell incident to a used row or hole to zero. Leave the remaining rectangle free. Discard terms forced to zero. A pair source either dies or remains a pair. Every surviving empty-row source is on an unused row $i$ and requires all its remaining cells zero. Label each original column by one source, consistently across restrictions.

For $b$ remaining holes apply the linear functional on multilinear monomials

```math
L(X_S)=
\begin{cases}
(b-|S|)! & S\text{ is a matching},\\[0pt]
0 & \text{otherwise}.
\end{cases}
```

The restricted sum has value $`b!`$, so some original term with nonzero coefficient has nonzero response. Both pair sources have zero response even with arbitrary refinements. To see what an empty-row term needs, retain its empty factor $`E_i`$ and expand the other negatives. For a matching $S$ off row $i$, the constant and single-hit contributions to $`L(E_i X_S)`$ cancel when $`|S|\lt b`$ since

```math
(b-|S|)!=(b-|S|)(b-|S|-1)! .
```

Two or more hits in that row give zero. Conflicting positive sets also give zero. Thus only matchings covering all $b$ remaining holes off $i$ can contribute, each with value one before signs. This includes the empty completion if $`b=0`$.

We have obtained a term $W$ and a disjoint matching $Q$ completing $P$ to cover every hole, with three properties.

* $P$ avoids all negative cells of $W$.
* $Q$ consists of **fixed cells** of $W$, positive or negative, outside the empty row $i$.
* All positives of $W$ lie in $`P\cup Q`$. In particular they form a matching.

The completion records terms of a polynomial expansion. Its negative cells need never be set to one on an input satisfying the column. The reasoning holds even for equality required only on partial matchings, since the functional kills every monomial containing a conflict and depends only on matching evaluations by inclusion-exclusion.

## Orbit price

A slice is a row or hole with its ternary pattern of positive, negative and free cells, retaining the other axis labels. For permutations of $d$ slices let $`d-t`$ be the largest multiplicity of a pattern. Choose a most frequent pattern, breaking ties by the pattern itself. This choice is constant on the orbit. Let $Z$ be its set of negative positions. The $t$ other slices are exceptional. If $`d-t\ge2`$, the common pattern has no positives by the matching property.

If the multiplicities are $`c_1,\ldots,c_s`$, the orbit size satisfies

```math
B=\frac{d!}{\prod_i c_i!}\ge
\binom d{\min(t,\lfloor d/2\rfloor)} . \qquad (5)
```

For $`t\le d/2`$ choose the locations of the common pattern. Otherwise concentrating the multiplicities up to the cap $`\lceil d/2\rceil`$ only increases the denominator. Indeed moving one unit from a smaller part to a larger unsaturated part increases the factorial product. This gives the central binomial bound. Charge each orbit only once in the union of translates.

## Rows

Test every subset $K$ of holes by matching exactly its complement, in any chosen way. On a common row the matched position for a hole outside $K$ cannot lie in $Z$. The completion position for a hole in $K$ must lie in $Z$ because it is fixed and there is no common positive. Therefore

```math
|K\mathbin{\triangle}Z|\le t. \qquad (6)
```

Every mistake uses its own exceptional row since the combined matching is injective. If the most frequent pattern occurs only once, (6) holds trivially since $`t=m-1\ge n`$.

The orbit accounts for at most $`\sum_{j\le t}\binom n j\le(n+1)B`$ tests by (5) and unimodality. For $`m=2n`$ it accounts for at most $B$. When $`t\le n`$, pad every error set with the first available labels from $n$ dummy positions to size $t$, giving an injection into $`\binom{2n}t`$ choices. When $`t\gt n`$ the central bound already reaches $`2^n`$. Summing over the orbits gives the first row of the table.

## Holes

Here $Z$ is a set of rows. Let $U$ be the rows occupied by $P$, and $K$ the rows used by $Q$. When the common pattern repeats, distinct erroneous rows require distinct exceptional holes. Consequently

```math
|U\cap Z|+|K\setminus Z|\le t . \qquad (7)
```

First suppose $`m=n+1`$. Test every nonempty set of free rows by prescribing $P$ on its complement. Exactly one row remains after completion. It is $i$ and belongs to $Z$. So (7) bounds the symmetric difference of $Z$ and the set of free rows by $t$. For $`t\le\lfloor n/2\rfloor`$ with a repeated pattern, the number of tests covered is at most

```math
\sum_{j\le t}\binom{n+1}j\le 2(n+1)\binom n t\le 2(n+1)B .
```

For larger $t$ the trivial count $`2^{n+1}`$ suffices by the central bound. The exceptional cases $`n\le2`$ also satisfy this table entry directly from $`J\ge1`$ for $`n=1`$ and $`J\ge2`$ for $`n=2`$, since no single legal term is constant one.

For arbitrary surplus choose a uniformly random $a$-set $U$ and match it to any $a$ holes. Then $`|K|=h`$. For each orbit fix an $h$-set $V$ of rows by trimming or padding $Z$, independently of the test. By (7),

```math
|U\cap V|\le |U\cap Z|+\max(0,h-|Z|)\le t .
```

Suppose $`t\lt a`$, so a repeated pattern exists. Write $`s=1-h/m`$. At least $`a-t`$ of the $a$ sampled positions must avoid $V$. Any specified such positions avoid it with probability at most $`s^{a-t}`$ by sampling without replacement. The fraction of tests this orbit can cover is bounded by

```math
\binom a t s^{a-t}\le\binom n t s^a\le B s^a ,
```

since $`\binom a t/\binom n t\le(a/n)^t\le s^t`$. For $`t\ge a`$ the same upper bound $`B s^a`$ is at least one by (5), $`\binom n a\ge 2^a`$ and $`s\ge1/2`$. Summing these probabilities proves the second row of the table. For nonclosed support this prices its closure only. A small list may have many distinct translates.

## Checks

[Errors.lean](Errors.lean) verifies the injection bound on both error sets given the local implications, the insertion of the one unused row and the trimming or padding inequality. [support.py](support.py) replays the signed response on both constructions for every partial matching with $`1\le n\le4`$, $`n\lt m\le2n`$ and $`mn\le20`$. It tests the properties term by term for every contributing completion, checks the orbit counts and compares the exact response with $`b!`$. For five rows and four holes there are 501 restrictions, with 744 and 7,032 contributing term-completion pairs respectively across those restrictions. The aggregate row and hole counting inequalities are also checked through 64 holes. The universal proofs above are hand arguments.
