# Cost of combining symmetric filters before taking ranks

[The selector controls](selectors.md) allow large terms to cancel. Could one first combine the corrections, then express their sum using very few evaluations of the whole circuit? We give a second limitation, for scalar evaluation rules with symmetry within each table. The conclusion concerns a proof technique. It imposes no lower bound on a circuit's number of gates.

## What is being priced

Use the path restriction of [the gap argument](gap.md), with $m$ paths and $p$ internal vertices. Each of these $p$ tables retains $Q$ independent bits. Each of the other $`d-p`$ tables has just an on/off bit, with the tuple prescribed by the terminal matrix index or fixed. For each common setting of these bits, the matrix in the terminal indices of any function of form (1) has rank at most $R$, since the factors see at most one terminal side. The test with dense internal tables on the true target has rank $`Q^m`$.

Take a binary linear functional $`\Lambda`$ implemented by a weighted sum of $T$ such common settings. It acts identically on every matrix entry. Count all distinct settings with nonzero net coefficient, after any cancellations in the rule. At total degree at most $`d+h`$, consider just squarefree monomials using every table. The rule should have the following properties on these monomials.

1. Its value depends only on the vector of numbers of bits used in each table. This allows different treatment of different tables.
2. Its value is one on weight one everywhere.
3. Its value is zero if any table weight exceeds $k$.

There is no constraint here on missing tables or on the values at the other weight vectors within the promise, beyond symmetry. The specific combined filter in (2) satisfies all three conditions and also eliminates missing tables. A rule using the actual labels might violate the first condition. The theorem below does not assert that the three conditions are necessary for every possible recovery procedure.

## Bound

Let $`1\le s\le p`$, $`1\le k\le Q/2`$ and $`h\ge 2(s+k-1)`$. Then

```math
 T\ \ge\ (\lfloor Q/k\rfloor-1)^s .
 \qquad (8)
```

In particular suppose $`k\le r`$, $`p\ge m+1`$ and $`h\ge 2(m+k)`$. Take $`s=m+1`$. At the assigned alphabet scale the bound exceeds $`Q^m`$ for large $r$, because $`(m+1)\log_Q(2k)=o(1)`$ and $`\lfloor Q/k\rfloor-1\ge Q/(2k)`$. These hypotheses hold for the displaced layouts in [the controls](selectors.md) at a linear excess budget such as $`h=d`$. In those layouts every path has five internal vertices. One may use the larger terminal alphabet $`[Q]`$ in (8) regardless of the smaller submatrix used for the controls.

Consequently comparing $`Q^m`$ with $TR$ by rank subadditivity alone cannot exclude even $`R=1`$ in this range. The argument allows arbitrary sharing of evaluation points across the algebraic expansion. It says nothing about sharper estimates that exploit the matrices jointly, such as a common gap within a group of terms.

## Proof

For polynomials $`A_i,B_j`$ in the retained bits, the matrix $`[\Lambda(A_i B_j)]_{i,j}`$ is a sum of $T$ outer products, one per setting, so has rank at most $T$. This is the elementary moment matrix bound, related to the classical node-count argument in [Fialkow and Petrović, Theorem 1.1](https://www.cs.newpaltz.edu/~fialkowl/files/cubature.pdf#page=2) for real cubature. We use only this direct factorization over the binary field. We construct a large identity minor, reducing products on the Boolean cube before reading their weights.

Include every exterior bit once as a fixed common factor on the column side. Let $`f(w_1,\ldots,w_p)`$ be the value of $`\Lambda`$ on a monomial of local weights $`w_i\ge1`$ with this exterior factor. It is defined on $`\sum_i(w_i-1)\le h`$ with $`w_i\le Q`$. At the all-ones vector it equals one. The same description applies recursively after fixing equal row and column choices in the tables processed so far. At each step call the current function $f$, and write $w$ for the weights at the later tables.

In the next table take the largest $`j\le k`$ with $`f(j,\mathbf 1)=1`$. Put $`n=\lfloor Q/k\rfloor-1`$ and choose $j$ disjoint pools of $`n+1`$ coordinates indexed by $`0,\ldots,n`$. For $`\alpha,\beta\in[n]^j`$ use the row and column factors

```math
 A_\alpha=\prod_{i=1}^j (x_{i,\alpha_i}+x_{i,0}),
 \qquad B_\beta=\prod_{i=1}^j x_{i,\beta_i}.
 \qquad (9)
```

If any coordinate differs, the two terms of that row factor both contribute one new bit relative to the column factor, in a pool disjoint from all the others. They cancel by symmetry, whatever the later weights. For equal indices the value becomes

```math
 g(w)=\sum_{\ell=0}^j\binom{j}{\ell} f(j+\ell,w).
```

This is independent of the common index. In particular $`g(\mathbf 1)=1`$ by maximality of $j$ and vanishing above $k$. The vanishing condition in later tables persists. The table consumed at most $`2j-1`$ units of excess, so the new domain includes all later profiles in the remaining budget.

Continue until the sum of the chosen $j$ values first reaches $s$. They are positive and at most $k$, so this uses at most $s$ tables and the final sum $u$ lies in $`[s,s+k-1]`$. At every step there is enough degree budget to try each $`j\le k`$ and read through weight $2j$, since before that step the accumulated sum is at most $`s-1`$. Fill unused tables by one fixed bit on the column side. Take products of the chosen row and column factors across tables. The first unequal index gives cancellation, and all equal indices give one. This produces the identity of side $`n^u`$ and proves (8).

The precise place where symmetry enters is the unequal-index cancellation in (9). For example a rule that partitions each table's labels into pairs and sums over settings enabling one pair per table, with exterior bits on, has value one on all singleton profiles and kills weights above two. At weight two it distinguishes labels in a common pair from labels in different pairs, and the cancellation need not hold. This example for even $Q$ marks a gap in the proof, without claiming an efficient asymmetric recovery.
