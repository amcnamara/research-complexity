# Linear degree forces factorial-scale coefficient mass

[Surplus register](../../../../../../OBLIGATIONS.md) · [Exact mask checks](width.py) · [Alternating products](Degree.lean)

**Model.** There are $`m\gt n\ge1`$ rows and $n$ holes, one independent Boolean variable per cell. The sources are the $m$ empty rows, $`n\binom m2`$ pairs of marks in different rows in a common hole and $`m\binom n2`$ pairs in different holes of one row. A column is a source times any conjunction of further positive and negative board literals. Discard contradictions, remove duplicate literals, merge identical columns. Degree is the **total number of fixed cells**, including the source. A proof is one finite real vector $c$ with $`\sum_W c_W W=1`$ on all $`2^{mn}`$ boards. Charge $`\sum_W|c_W|`$. There are no new variables, promises, degree discounts or errors. Use the pointwise twin-literal conventions in [Potechin and Zhang, Definitions 5–9, Proposition 12 and Definition 13](https://doi.org/10.4230/LIPIcs.ICALP.2024.117).

Write $`T_D(m,n)`$ for the minimum mass at degree at most $D$, with value infinity when infeasible. Label each term by any source it refines. For a term labeled by an empty row, let $`d_W`$ be its degree.

**Claim.** Every identity satisfies

```math
n!\ \le\ \sum_{W\ \mathrm{empty\ row}}
  |c_W|\left(\frac{d_W-n}{n}\right)^n . \qquad (1)
```

No degree below $`2n`$ is feasible. For $`D\ge2n`$ we have

```math
T_D(m,n)\ge n!\left(\frac{n}{D-n}\right)^n
 \ge \left(\frac{n^2}{e(D-n)}\right)^n . \qquad (2)
```

Thus **no fixed linear cap** admits polynomial real mass even for $`m=2n`$. In fact at polynomial mass $`n^{O(1)}`$ we must have $`D\ge n+(1-o(1))n^2/e`$. The obstruction concerns empty-row terms alone, regardless of the number, magnitudes or degrees of the other terms. It applies also to integer coefficients, to the plain model with within-row sources removed and even to identities required only on partial matchings.

## One signed function on all boards

For a set of cells $S$ let $`X_S`$ be their positive monomial. Define a linear functional on the multilinear basis of all functions on the Boolean cube by

```math
\Lambda(X_S)=
\begin{cases}
 (n-|S|)! & S\ \mathrm{is\ a\ partial\ matching},\\[0pt]
 0 & \mathrm{otherwise}.
\end{cases} \qquad (3)
```

A partial matching has at most one cell in each row and hole. In particular $`\Lambda(1)=n!`$. The weights in (3) are the familiar factorial design for assignment equations, also given in [the CslibFrontier functional pigeonhole declaration](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/Nullstellensatz/FunctionalPigeonhole.html). We will evaluate the design on literal refinements of the **empty-row product**. A linear sum equation for each row has a different degree price.

This is a single signed measure, independent of the proof. Explicitly, at the board with mark set $A$ put weight

```math
\mu(A)=\sum_{S\supseteq A}(-1)^{|S|-|A|}\Lambda(X_S).
```

Summing over $A$ containing $B$ gives (3) at $B$ by cancellation on each interval of subsets. Only partial matchings receive nonzero weight. All collision terms and all within-row terms vanish even with arbitrary refinements.

For row $i$ write $`E_i`$ for its empty indicator. On the support it equals $`1-\sum_j X_{\{(i,j)\}}`$. If $S$ is a matching of size $p$ outside row $i$ with $`p\lt n`$, there are $`n-p`$ ways to extend it into row $i$, each of value $`(n-p-1)!`$. Consequently

```math
\Lambda(E_i X_S)=
\begin{cases}
1 & S\ \mathrm{matches\ all}\ n\ \mathrm{holes\ outside\ row}\ i,\\[0pt]
0 & \mathrm{otherwise}.
\end{cases} \qquad (4)
```

This includes sets meeting row $i$ and conflicting sets, which vanish on the support of $`E_i\mu`$.

## Both signs and every refinement

Delete redundant literals on row $i$. Let $`P,N`$ be the disjoint sets of positive and negative fixed cells off that row. For a literal column $W$ labeled by $`E_i`$ set

```math
\mathcal J_i(P,N)=
\{S:\ S\text{ matches every hole outside row }i,\quad
 P\subseteq S\subseteq P\cup N\}.
```

All matches here and below are injective assignments of the holes to distinct rows. Expand the negative literals by inclusion and exclusion. By (4) every surviving summand contains exactly $`n-|P|`$ chosen negatives. Hence when $`|P|\le n`$,

```math
\Lambda(W)=(-1)^{n-|P|}|\mathcal J_i(P,N)| . \qquad (5)
```

For more positives the value is zero. In particular a negative literal can contribute just as much as a positive one. Requiring an additional empty row or other violations needs no special cases.

Equivalently on row deletion, for each injection of holes into the other rows independently keep or erase each assigned mark with signed weights $`+1`$ for keeping and $`-1`$ for erasing. Sum over injections **without averaging**. This represents $`\Lambda(E_i\,\cdot)`$ because it gives exactly (4) on positive monomials. A fixed injection pairs with an arbitrary mask by multiplying the difference of its two acceptance bits in every hole. If a hole misses its assigned cell in the mask, the two bits agree and that entire product vanishes. The surviving products have the common sign in (5). This representation explains the difference from the unrestricted row-deletion witness of [Tripodo, Lemma 15](https://hexagonmath.org/pdf/2611.01187v1#page=6), which uses weights two and minus one, allowing an untouched hole to make a nonzero contribution.

Write $`b_j`$ for the number of off-row fixed cells in hole $j$. Every surviving injection must choose one such cell in each hole. Thus

```math
|\mathcal J_i(P,N)|\le\prod_j b_j
\le\left(\frac{\sum_j b_j}{n}\right)^n
=\left(\frac{d_W-n}{n}\right)^n . \qquad (6)
```

At degree below $`2n`$ at least one $`b_j`$ is zero. Applying (3) to the whole identity and using (5)–(6) gives (1) and the infeasibility statement. The elementary bound $`n!\ge(n/e)^n`$ gives (2).

For a given degree $D$ the sharp maximum response in (5) over all columns is the largest number of hole-saturating matchings in an $`(m-1)`$ by $n$ board with at most $`D-n`$ allowed cells. Indeed taking the cells of that board as **negative** literals attains their full count. For $`D=2n`$ it is one. For $`D=mn`$ it is $`(m-1)_{\underline n}`$, the falling factorial, so this same signed test permits very cheap high-degree terms. These two checks isolate the role of the degree cap. The support of the coefficient vector is treated separately.
