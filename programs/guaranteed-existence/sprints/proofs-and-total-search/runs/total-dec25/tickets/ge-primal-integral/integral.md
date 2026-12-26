# Degree reduction with integer coefficients

**Candidate theorem.** Every signed integer ordering identity on $N$ labels, of any degree, has a replacement at degree at most $N$ with both support and integer mass at most $`2^{O(\log N\,\log\log N)}`$ times their respective input costs. The **same** list meets both guarantees. It uses bare stars and triangle columns each with exactly one undirected cycle and a cover of $`O((\log N)^2/\log\log N)`$ rows per column. Each column may have its own cover. The result also holds for the support objective alone over the reals.

Use one independent Boolean comparison per pair in a tournament. A legal column fixes a full outward star or a directed triangle, and any further literal requirements of either polarity. Work pointwise on all tournaments, target one, no auxiliary variables or side equations. Drop contradictions and repeated literals and merge identical columns, deleting zeros. Count every fixed pair in degree, including the violation. Support counts the remaining distinct columns. Mass sums absolute coefficients and equals the number of unit copies for merged integer lists. We pay for all copies produced in the construction even if later merges lower their cost.

The [previous real conversion](../ge-primal-degree/record.md) at `9318f471a171c8acfdc23f81676d5007264b76a6` allowed arbitrary support and used fractional coefficients in the scan and in forest pruning. Here the [Boolean anchor](anchor.md) at `6c36248f1b149f7b52b1273728c037ba48ebe91e` handles the scan integrally. We **discard an entire draw** when one surviving occurrence would need the expensive case. This works because the number of nonzero integer terms is controlled by mass.

## Quantitative form

Let $`L=\lceil\log_2 N\rceil`$. For sufficiently large $N$ set

```math
K=\left\lceil\frac{L^2}{\lceil\log_2(L+1)\rceil}\right\rceil,\qquad
B=(8(K+1))^8,\qquad m=\left\lfloor\frac{N}{64B}\right\rfloor,\qquad p=m/N.
```

Take $`m\ge4`$. Define

```math
t=\left\lceil\log_2\frac{N-2}{m-2}\right\rceil,\qquad
\rho=\frac{1089}{2048},\qquad H_N=2(3N)^L .
```

Assign each input column to one violation. For every column $W$ assigned to a triangle, choose any maximal matching of size $`q_W`$ in the undirected graph of **all** its fixed comparisons. Writing $`c_W`$ for its nonzero coefficient, put

```math
a=(N+1)\sum_W \rho^{q_W},\qquad
b=(N+1)\sum_W |c_W|\rho^{q_W}. \qquad (4)
```

The sums use only these triangle columns. Both are positive because a winnerless tournament exists. There is one replacement with

```math
J_{\rm out}\le N+2(3N)^t a,\qquad
M_{\rm out}\le N+2(3N)^t b . \qquad (5)
```

This holds for all integer inputs. For **any real input** both bounds hold if $`4a\lt B^{K+1}`$. In this case every output occurrence is a signed copy of an original coefficient or a unit star. In particular if the input has a common denominator $D$ then the output denominator divides $D$. For larger $a$ over the reals we still give the first bound and an integer replacement of mass at most $`N+H_N`$.

The parameters give $`t=O(\log L)`$ since $`m-2\ge m/2`$ and $`m\ge N/(128B)`$. Both input costs are at least $N$ by testing total orders with each possible winner. This gives the asymptotic theorem from (5). All omitted finite sizes have a direct integer proof, as explained below. In particular for minimum integer mass $`I_N`$ and its degree-capped version $`I_{N,N}`$ we get

```math
1\le I_{N,N}/I_N\le 2^{O(L\log L)}. \qquad (6)
```

The same comparison applies to the minimum support over the integers or over the reals separately. No limit assumption is needed.

## The two cost accounts

Write $`s_i(V)`$ for the full outward star of $i$ in $V$ and $`F(V)=1-\sum_{i\in V}s_i(V)`$ for the indicator of having no winner. Multiplying the input identity by $`F(V)`$ erases every assigned star column, even with arbitrary additional requirements. Thus

```math
F(V)=\sum_W c_W\left(W-\sum_{i\in V}W s_i(V)\right). \qquad (7)
```

Retain nonzero occurrences separately. Extend each original matching to a maximal one for each refinement. These sizes can only increase. This accounts for the $`N+1`$ in (4).

Choose a uniform subset $A$ of $m$ leaders beating a uniformly ordered transitive tail. Leave every comparison within $A$ free. Then $`F(V)`$ becomes $`F(A)`$, and every surviving directed triangle lies inside $A$. Sample one anchor independently on $A$ and fix one pair order for the whole proof.

For an occurrence from (7) with matching size $q$, let $P$ be the $`2q`$ endpoints. Its residual has the cover $`S=P\cap A`$ of size $h$, by maximality. Let $`U(S)`$ be the labels outside $P$ which this occurrence requires to beat a member of $S$, and $`u=|U(S)|`$. This can be computed before learning which other labels enter $A$. On survival all of $`U(S)`$ are leaders, and they are exactly the outside labels counted in (1).

Give this occurrence a nonnegative charge $Z$.

1. If dead, take zero.
2. On survival with $`h\gt K`$, take $`B^{K+1}`$ as a penalty. We will never use such a draw.
3. Otherwise use the number of records in the anchor scan times $`2(2h)^2(2h)!\,2^{2h+u}`$. This bounds the actual signed unit occurrences in (3) before merging.

For each fixed restriction with survival, the conditional mean over the anchor is at most $`B^h2^u`$ by (1) or the definition of the penalty. For each exact choice of $S$ the probability of this intersection **and** survival is at most $`p^{h+u}2^{h-q}`$. The designated $`h+u`$ labels must be included under sampling without replacement. Given a possible leader set, at least $`q-h`$ disjoint matching edges fall within the tail and each must face a prescribed direction. Swapping their endpoints independently proves the factor, with a trivial overestimate for $`h\gt q`$.

It follows that

```math
\mathbb E Z
\le 2^{-q}\sum_{S\subseteq P}(2Bp)^{|S|}(2p)^{|U(S)|}
\le 2^{-q}(1+2Bp)^{2q}
\le \rho^q . \qquad (8)
```

This is the [discount calculation](../ge-primal-degree/Charge.lean) at `5defbdf2cd1b47efb8752cea78abb62856c27c8e`, from [the placement bound](../ge-order-growth/support.md) at `d09bd087e75798d05c24a083e9fa158db5993650`. Paying the extra forced leaders is important when outside requirements point in both directions.

Let $X$ sum $Z$ over all occurrences in (7), and let $Y$ sum $`|c_W|Z`$ with multiplicity. The respective means are at most $a$ and $b$ since $`\rho\lt1`$. Some single draw has $`bX+aY\le2ab`$. This implies $`X\le2a`$ and $`Y\le2b`$. If $`4a\lt B^{K+1}`$ no penalized occurrence is present. [Selection.lean](Selection.lean) proves the joint selection step under the stated expectation and penalty hypotheses.

Apply (2) with that single anchor to the whole restricted equality (7). Its left side remains $`F(A)`$ because the map fixes every row function. The right side now consists of actual triangle columns from (3), with at most $`2a`$ coefficient occurrences and mass at most $`2b`$. Every change is integral in the input coefficients. We never average two proof lists.

## Lift and handle the remaining inputs

A triangle column with just one undirected cycle remains of degree at most $s$ on restriction to any $s$ leaders above a transitive tail. The triangle must survive intact or the column dies. Removing one triangle edge leaves a forest, with at most $`s-1`$ edges on the smaller set. Hence from the one list for $`F(A)`$ we may take lists at every smaller size without increasing either charge. Arbitrary columns of degree $m$ would lack this guarantee, as shown by the [five-label control](../ge-primal-degree/transfer.md).

For disjoint nonempty $C,R$, use the [reviewed split](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` in its direct form

```math
F(C\cup R)=F(R)+\sum_{i\in C}s_i(C)(F(R+i)-F(R))
                  +\sum_{j\in R}s_j(R)F(C+j). \qquad (9)
```

The plus sign in a set argument adjoins a label. Expanding the stars gives (9), since each product of the local stars cancels after grouping both orientations of their connecting edge. Split evenly until size at most $m$. Each child at size $r$ has size at most $`2+\lceil(r-2)/2\rceil`$. Thus $t$ levels suffice and every node has at most $`3N`$ signed child occurrences. Each multiplier is absent or a star meeting the child labels at most once, so the one cycle persists, adding at most one covering row per level. This proves (5) with cover at most $`2K+t`$ after adding the $N$ bare stars.

Independently, (9) down to size three, where the two oriented triangles suffice, costs at most $`H_N`$ for the deficit. Smaller base cases have zero deficit. The same cycle argument works with a cover of at most $`L+2`$ rows. If $`4a\ge B^{K+1}`$, then for large $N$,

```math
H_N \le B^{K+1}/4\le a .
```

Indeed $`\log_2 H_N\le L^2+2L+1`$ while $`(K+1)\log_2 B\ge (8-o(1))L^2`$. Use this direct list. It satisfies the support bound, and for integers it satisfies the mass bound too because $`b\ge a`$. This last use of integrality would fail on a list of many tiny real coefficients. This completes the proof.

## Encoding and search for a good draw

For input support $J$ and common denominator $D$, take $U$ to be the maximum of $D$ and the absolute input numerators at that denominator. The output can use the same denominator, with every absolute numerator bounded by

```math
U\big(N+2(3N)^t (N+1)J\big).
```

Indeed even the direct fallback meets this **occurrence** bound. The added numerator length is at most $`\log_2 J+O(L\log L)`$ bits. Each column is specified by at most $N$ pairs with orientations and a source, using $`O(N\log N)`$ bits. Printing unit copies for integer proofs additionally pays their multiplicity, bounded by (5).

For explicit rational data, one can find a draw with the factors 2 in (5) replaced by 4 in expected $`2^{O(L\log L)}`$ times polynomial work in the input length and $N$. Take the direct case as above. Otherwise sample until $`bX+aY\le4ab`$, an event of probability at least one half by Markov. Reject on the first penalty. Enumerate records and add their price before expanding a record. Stop a failed sample as soon as it exceeds budget. There are at most $`4a+1`$ inspected records, since every record costs at least one and the support account is monotone. The scan tree has depth at most $`\binom m2`$ and every branch leads to a record. On success the record prices bound the enumerated orders, positions and leaf expansions, with polynomial work per choice by evaluating slot intervals before taking products. The powers of $`\rho`$ have polynomial bit length and all probabilities are used only to prove existence or choose a draw. Exact uniform sampling of a permutation and the fair bits suffices. For arbitrary reals (5) is an existence statement.

## Exact finite tests

[Replay](integral.py) starts with the six-label identity from [the previous test](../ge-primal-degree/transfer.py). For the direct full identity $I$ and its prescribed seven-edge refinement $Q$, use $`(1+3Q)I-3Q`$ and $`(1+3Q/5)I-3Q/5`$. Both have support 73, degree twelve and respective masses 95 and $`343/5`$. The test assigns any term containing a directed triangle to that triangle class, including refined stars that also force a triangle.

For **each** input, the test checks all 30 choices of four leaders and a transitive tail and all 64 anchors per restriction. It uses a common pair order, checks the triangle realization, lifts every distinct terminal list and tests the full polynomial identity. No outcome is discarded. The actual parameters here test the algebra outside the asymptotic regime for $p$. The maximum $h$ among survivors is three in twenty restrictions and four in ten. Each input has 107 nonempty endpoint classes in the survival check.

| Cost per draw | Integer start | Denominator five start |
|---|---|---|
| Mean records | $`339/16`$ | $`339/16`$ |
| Mean unit occurrences on four, counted after merging within each insertion | $`214/3`$ | $`214/3`$ |
| Mean corresponding mass | $`367/5`$ | $`1773/25`$ |
| Draws within twice both empirical means | 1,806 of 1,920 | 1,824 of 1,920 |
| Final merged support range | 62–248 | 62–248 |
| Final merged mass range | 62–602 | 62–314 |

All final degrees are six and all denominators divide the starting denominator. These means use actual expansion costs, which can be much smaller than the conservative charges in (8). The separate dyadic test checks depth, the fallback inequality and sample record charges through $`L=256`$ when $`m\ge4`$.
