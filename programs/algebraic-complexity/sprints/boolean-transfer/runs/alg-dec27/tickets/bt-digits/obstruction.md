# Every choice of exponent cuts can be expensive in the same DAG

This is a lower bound on the **specified conversion charge** in [radix.md, (6)](radix.md). It includes arbitrary per-variable powers of two for the cuts, arbitrary bases consisting of actual rows and a separate order for each carry calculation. The example has an easy formal representative. Thus an argument bounding this charge from the output digit weight alone cannot work on every presentation.

## Statement

There is a family with $`N=3n^2`$, $`s=n^{O(1)}`$, $`D=\Theta(n)`$ and $`C(L(P))\le s`$ such that, for any fixed constant $A$ and all sufficiently large $n$, **every** choice with $`E_q\le A D`$ has

```math
 \max\{m,K,B\}\ge N^{\Omega(D)}.
 \qquad (9)
```

The estimate allows mixing the sparse and order-based alternatives in (6). In particular the raw nonzero-row method also fails. Indeed, if each gate has at most $W$ nonzero rows, every scalar coordinate table has at most $W$ ones and all its prefix ranks are at most $W$. We make no lower claim for a conversion allowed to replace subcircuits algebraically before choosing cuts.

## A robust coefficient matrix

Take $n$ through sufficiently large multiples of 1024. Put $`t=n/256`$, $`l=n/1024`$, $`\delta=1/128`$. Fix a binary $n$ by $n$ matrix $H$ whose every $t$ by $t$ submatrix has rank at least $t/4$. For a random matrix each fixed submatrix violates the estimate with probability at most $`2^{-t^2/2}`$, by counting factorizations through $t/4$ coordinates. At most $`2^{2n}`$ submatrices need checking. Existence is enough, and the chosen matrix has only $n^2$ binary entries.

Use three pools $X,Y,Z$ of $n$ rows of $n$ variables each. With row indices taken modulo $n$, let

```math
 F(X,Y,Z)=\sum_{a=0}^{n-1}\left(\sum_{j=1}^n Z_{a,j}\right)
       e_l\big((X_i^{\mathsf T}H Y_{i+a})_{i=0}^{n-1}\big),\qquad
 G=F(X,Y,Z)+F(Y,Z,X)+F(Z,X,Y).
```

Here $e_l$ is the elementary symmetric polynomial, and the rows inside the bilinear forms are viewed as column vectors. The three multidegrees are distinct permutations of $`(l,l,1)`$. Within a shift the chosen pairs of rows are disjoint. The selector determines the shift. Thus $G$ is multilinear and homogeneous of degree $`D=2l+1`$, every variable is used as a selector in a surviving monomial, and the elementary symmetric recursion gives a polynomial-size DAG. The row-matching device is related to the [earlier selector examples](https://github.com/amcnamara/research-complexity/blob/97175684e0add08803be1424e0215599b2826de0/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-context/return.md). The current use needs deletion tolerance, high rank in base $n$ and no small dedicated selector bank.

Let $G_U$ set all variables outside $U$ to zero. Flatten its **formal coefficients** across a partition of $U$ into two parts, using monomials in the two parts as the row and column indices. The rank is at least $`(t/4)^l=N^{\Omega(D)}`$ in each of the following cases.

1. All variables are retained and each part has at least $`\delta N`$ variables.
2. At least $`(1-2\delta)N`$ variables are retained and the part sizes differ by at most one.

To prove this, call the smaller part left. Use a pool with the most left variables and a different pool with the fewest left variables, breaking ties consistently. Count pairs of their rows with at least $t$ left variables in the first row and at least $t$ right variables in the second row. Every row pair occurs in exactly one of the shifts for these pools. If the cyclic orientation is reversed use the transpose for counting ranks.

* In case 1 there are at least $`\delta n^2`$ left variables in the first pool and at least $`n^2/2`$ right variables in the second. The numbers of usable rows are at least $n/256$ and $n/3$, respectively. Indeed if there are $u$ usable rows the total is at most $`un+nt`$. All selectors are available. Some shift has at least $`n/768\ge l`$ usable pairs.
* In case 2 the first pool has at least $`0.48n^2`$ left variables. The second has at most $`n^2/2`$ left variables and at most $`6\delta n^2`$ deletions, hence at least $`0.45n^2`$ right variables. Each supplies at least $n/3$ usable rows. At most $`6\delta n`$ shifts have lost every selector in the remaining pool. Discard all their pairs. At least $`(1/9-6\delta)n^2\gt nl`$ pairs remain. Again a shift with a selector has at least $l$ pairs.

Keep exactly one such selector, set to one, and zero the rest of its pool. Both other cyclic terms vanish since they need $l\gt1$ variables there. In the two data pools keep exactly $t$ variables on the prescribed side for each of $l$ usable pairs at this shift. Set all other variables to zero. Then $e_l$ is just the product of the $l$ remaining bilinear forms. Its coefficient matrix contains the tensor product of the $l$ submatrices, of rank at least $`(t/4)^l`$. Substituting constants acts separately on both sides and cannot increase rank. This proves both cases.

## Follow the powers through every cut

Build the source from $`G_0=G`$ by iterating

```math
 A=G_{b-1},\qquad U_b=A(A+1),\qquad G_b=U_b+A=G^{2^b},
 \qquad 1\le b\le j=\lceil 2\log_2 n\rceil .
```

Output $`P=G_j`$. Each product has unequal inputs, and the final sum at each stage makes a pure power. The formal digit weight stays $D$ at those stages and the Boolean representative is $G$.

For chosen radices $`q_i=2^{a_i}`$, write $`S_b=\{i:a_i\gt b\}`$. If some $a_i=0$, that variable alone contributes $`2^j\gt AD`$ to the price $E_q$ on a monomial using it, impossible. Thus $S_0$ contains all variables.

At the gate $G_b$ the row dimension is exactly the coefficient rank of $G$ across $`S_b\mid S_b^c`$. Every chosen variable on the first side gives a distinct low letter $`2^b`$ versus zero, and every chosen variable on the second side gives a positive power in its quotient. Both encodings are injective on their own monomials. If a partition has both sides of size at least $`\delta N`$, case 1 proves (9).

Otherwise these decreasing sets either stay above $`(1-\delta)N`$, or jump from above that threshold to below $`\delta N`$ in a single step. The following observation applies to either possibility. Suppose $U$ consists of low variables at the stage under consideration and $`|U|\ge(1-2\delta)N`$. For a subset $T$ of $U$ of size $D$, set just those low letters to their active value. The corresponding quotient row is exactly the **constant** $`[x^T]G`$. Homogeneity leaves no room for any extra variable. The same assertion holds for that stage plus one, because $D\gt0$. In either child space the row one occurs by case 2. Pick any basis coordinate which is one on that row. On these letters its scalar table is precisely the coefficient array of $G_U$ at weight $D$.

This scalar table has prefix rank $`N^{\Omega(D)}`$ in **every** order. Indeed restrict all other coordinates to zero and the letters in $U$ to the two displayed values. Take the prefix at which half of $U$ has appeared, rounding down. Restriction cannot increase rank. Keeping total weight $D$ increases rank by at most a factor $D+1$, since it sums restrictions to left weight $i$ and right weight $D-i$. Case 2 gives the claim.

## The large rank cannot be avoided by choosing a sparse description

If $`S_j`$ is large, use $U=S_j$ at the final output. For the coordinate just chosen, the polynomial $J$ of (5) in [radix.md](radix.md) contains every degree $D$ monomial of $G_U$. There is just one index vector on the support of its scalar table giving each such support, since each active low variable has a unique positive letter. The number of monomials is at least the rank in case 2. Thus either pricing rule forces (9).

For a jump at step $b$, take $`U=S_{b-1}\setminus S_b`$. These variables all have $a_i=b$, so their active letter at the two children of $U_b$ is exactly half the radix. The zero row at $U_b$ must be selected in **every actual-row basis**. Indeed a degree $D$ monomial of $G_U$ gives its squarefree quotient monomial there through $`G^{2^b}`$. No other row has that monomial. All its $D$ variables must occur, and $A$ alone contributes only low letters on them.

Take a coordinate representing one at each child as above. For $r=0$ in (4) a nonzero pair must be zero outside $U$. Variables already above their cuts have no low letters, and for those still below their cuts the two positive letters would add to less than the radix. Inside $U$ the letters must coincide, with both positive exactly at the carry coordinates. Consequently the carry polynomial for this pair of basis coordinates has degree $D$ part exactly $G_U$ on $U$. Its monomial count is therefore at least the rank from case 2. The first scalar table alone already has large prefix rank in all orders. This proves (9).

A circuit that recognizes $`A(A+1)+A`$ can simply return the original $G$ on Boolean inputs. The conclusion concerns the cost certificate (6) on a presentation. It does not exclude a different way to assemble the same rows, nor does it separate formal and Boolean minimum sizes.

## Finite controls

[obstruction.py](obstruction.py) uses [radix.py](radix.py). On three pools of three rows of two variables, with two chosen pairs per shift, all 54 isolated products had coefficient rank four. The lowest ranks among 100 seeded balanced cuts for each deletion count of zero, one and two were 54, 48 and 35. Separately the script checks all 313 three-way placements retaining a monomial of a six-variable quadratic example at a jump, including the private monomial of the zero row and the top layer of the forced carry sum. The small cases are outside the asymptotic choice of parameters.
