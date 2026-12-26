# Independent reconstruction of the support bound

I worked from the statement, the [first checkpoint](freeze.md), the assigned program instructions and the name of the pinned file. I verified the pin without displaying its contents. This proof and the programs on this page precede consultation of the pinned argument or a search for a lower bound. In particular I use no proof complexity lower bound as a premise.

## Statement

Let $`n\ge 2`$ and let $F$ be any field. A board is a partial matching from $`2n`$ rows to $n$ columns. A cube fixes some cells to one and some to zero, with all cells of at least one row fixed to zero. Choose any one such row. Suppose a single finite list of cubes with coefficients in $F$ equals one at every partial matching. Merge identical input cubes and omit zero coefficients. Write $L$ for the number left. I get

```math
L\ \ge\ \frac78 e^{-1/4}
\left(\frac{73}{72}\right)^{\lfloor n/1000\rfloor+1}.
```

The constant is deliberately conservative. This is exponential in $n$ uniformly over fields, including fields depending on $n$. There is no degree, symmetry or coefficient bound. All probabilities and inequalities about counts are ordinary real ones, and all identities and linear maps below are over $F$. No ordering or averaging of field elements is used.

The proof has two parts. First a graph with enough neighbors on small sets of rows forces some term to depend on many rows. Then a random restriction to such a graph makes that event exponentially unlikely for each original cube. Both parts work on partial matchings alone.

## A linear obstruction on a sparse graph

Fix a bipartite graph $G$ of maximum left degree six. Its left vertices are rows. Write $`N(A)`$ for the column neighbors of a row set $A$. For an integer $`r\ge0`$ assume

```math
|N(A)|\ge2|A|\quad (|A|\le r).
```

Put $`t=\lfloor r/10\rfloor`$. I claim there is a linear map from functions on the partial matchings of $G$ to $F$ sending one to one and killing every function that

* depends only on a row set $S$ with $`|S|\le t`$, and
* vanishes whenever all rows of $S$ are matched.

A cube on those rows naming an empty row in $S$ has these properties. No additional restriction on its signs is needed.

### Close small row sets

Start at $`T=S`$. While there exists a nonempty set $U$ outside $T$ with $`|T\cup U|\le r`$ and $`|N(U)\setminus N(T)|\lt |U|`$, adjoin it. Each addition contributes at most as many new columns as new rows. Therefore

```math
2|T|\le |N(T)|\le6|S|+|T|-|S|,
\qquad |T|\le5|S|\le r/2.
```

The process terminates. Choose one resulting closure for each $S$. At termination, for any $`V\supseteq T`$ with $`|V|\le r`$, the rows $`V\setminus T`$ can be matched into columns outside $`N(T)`$. Indeed every subset has enough neighbors there. In particular, a **single fixed matching** on the added rows works simultaneously with every matching saturating $T$.

Here and below the finite matching criterion follows directly by taking a maximum matching. From an unmatched left vertex follow alternating paths, using unused edges forward and matched edges backward. No reached column is free, or the matching could be enlarged. The reached rows then outnumber their entire neighborhood because all reached columns have distinct matched partners among these rows and the starting row is additional.

### Choose compatible linear maps

For every $V$ of size at most $r$, let $`Y_V`$ consist of matchings on the rows $V$ saturating all of them, with no marks on other rows. Expansion and the matching criterion give $`Y_V\ne\varnothing`$. For a partial matching $P$, let $`X_P(M)=1_{P\subseteq M}`$. Fix a total order on all partial matchings, increasing in the number of edges with ties broken once globally.

On $`Y_V`$ scan the monomials $`X_P`$ on rows in $V$ in this order. Keep each whose evaluation is outside the span of earlier evaluations. They form a basis of all functions on $`Y_V`$ since the full matchings supply point indicators. The constant is kept first. Define $`\lambda_V`$ to read the coefficient of that first basis vector. This uses no division by a prescribed integer.

**Compatibility.** Let $`T\subseteq V`$ and suppose there is a fixed matching of the additional rows outside $`N(T)`$. Every basis vector kept on $`Y_T`$ remains kept on $`Y_V`$. Otherwise a dependence on earlier monomials on $`Y_V`$ would restrict, by adjoining that fixed matching to every member of $`Y_T`$, to a dependence on earlier monomials on $`Y_T`$. A monomial with an outside edge becomes zero or loses at least one edge. A monomial with no outside edge stays earlier in the same global order. Thus both kinds obey the required order after substitution.

Consequently $`\lambda_V`$ of any function pulled back from $`Y_T`$ is $`\lambda_T`$ of the original function. Expand it in the kept basis on $`Y_T`$ and pull back that expansion. This argument requires a fixed extension, not just some extension depending on the input.

### Use one map for the whole identity

On **all partial matchings** the $`X_P`$ form a basis, by triangularity of the containment matrix with diagonal ones. Define $`\Lambda(X_P)`$ for $`|P|\le t`$ by evaluating $`\lambda_T(X_P)`$ on a closure $T$ of the rows of $P$. Set the other basis values to zero. The value at the empty matching monomial is one.

For a function depending on $`|S|\le t`$ rows, expand it in the containment basis on those rows. This expansion pulls back unchanged to all partial matchings. For any monomial in it, take the union of the closure of its rows and the closure of $S$. The union has at most $r$ rows. Each closure admits a fixed extension to that union. Applying compatibility twice shows that the assigned basis value agrees with evaluation by $`\lambda_{T(S)}`$ on the closure of $S$. Thus $`\Lambda`$ of the function agrees with that same evaluation. It vanishes when the function vanishes on saturation of $S$, proving the claim.

In particular, an identity on $G$ made of empty-row terms must contain a term touching more than $t$ rows. It suffices to count the distinct rows of the surviving literals, including the chosen empty row.

## A random restriction with a uniform price per input cube

Put $`h=\lfloor n/2\rfloor`$ and $`k=n-h`$. Choose a partial matching of size $k$ by repeatedly marking a uniform remaining cell and removing both its row and column. Other cells in removed rows or columns are fixed to zero. This leaves $`n+h`$ rows and $h$ columns. For each remaining row choose six independent uniform remaining columns with replacement, independently between rows, and take the distinct edges as $G$. Fix all other remaining cells to zero. Every partial matching of $G$ together with the fixed marks is an input to the given identity.

### Expansion probability

Set $`r=\lfloor n/100\rfloor`$. For a bad set of $s$ rows, $`1\le s\le r`$, all its choices lie in some $`2s`$ columns. Since $`h\ge n/3`$, the union bound for this size is at most

```math
\begin{aligned}
\binom{n+h}{s}\binom{h}{2s}(2s/h)^{6s}
&\le \left(\frac{2e^3 n}{s}(2s/h)^4\right)^s\\[0pt]
&\le \left(2e^3\,6^4(s/n)^3\right)^s
\le (1/10)^s .
\end{aligned}
```

Here $`\binom ab\le(ea/b)^b`$ follows by inspecting the term of index $b$ in $`(1+b/a)^a\le e^b`$. The last numerical step even holds with $`e\lt3`$. Summing gives failure probability at most $`1/9`$, so expansion holds with probability at least $`7/8`$. When $`r=0`$ the event is automatic.

### Surviving forbidden cells pay for the number of rows touched

Fix a single input cube, treating its chosen empty row as ordinary forbidden cells. A contradictory cube or one whose positive cells fail to match can be discarded on the original domain. Thus there are at most $n$ positive cells. Write $`z_j`$ for the number of forbidden cells still present after removing $j$ pairs of endpoints. Let $`I_j`$ indicate that no mark so far has hit a forbidden cell. We need not test the positives yet.

Conditionally on the first $j$ choices, the probability the next mark meets a forbidden cell is $`z_j/((2n-j)(n-j))\ge z_j/(2n^2)`$. Also $`z_{j+1}\le z_j`$. Therefore

```math
\mathbb E\!\left[I_{j+1}\exp\!\left(\frac{(j+1)z_{j+1}}{2n^2}\right)
\ \middle|\ \text{first }j\text{ marks}\right]
\le I_j\exp\!\left(\frac{jz_j}{2n^2}\right).
```

Indeed $`(1-x)e^x\le1`$ for $`x=z_j/(2n^2)`$. The initial weight is one. Since $`k\ge n/2`$, iteration gives $`\mathbb E[I_k\exp(z_k/(4n))]\le1`$.

Now condition on the fixed matching. For a residual row $i$ let $`b_i`$ count all still present literals there, positive or negative. Let $H$ be the number of rows in which $G$ samples at least one such literal. Count a row only once even on repeated hits. The row events are independent given the fixed matching and their probabilities $`p_i`$ are at most $`6 b_i/h`$. With $`q=73/72`$ we have

```math
\begin{aligned}
\mathbb E[q^H\mid\text{fixed matching}]
&=\prod_i(1+p_i/72)
 \le\exp\left(\frac{6}{72h}\sum_i b_i\right)\\[0pt]
&\le\exp\left(\frac{z_k+n}{4n}\right).
\end{aligned}
```

This uses $`\sum_i b_i\le z_k+n`$ and $`h\ge n/3`$. The weight bound thus gives $`\mathbb E[I_k q^H]\le e^{1/4}`$ without any independence assumption between survival and the number of remaining forbidden cells.

If a cube survives, its named row was never marked, and on $G$ the term has only the sampled literals. Its named row is counted in $H$ since that entire row was forbidden and every residual row makes at least one choice. If any required cell was destroyed the cube is simply zero. Hence the probability of survival **and** more than $t$ touched rows is at most $`e^{1/4}q^{-(t+1)}`$.

### Finish

On every expanding outcome some input cube survives with more than $`t=\lfloor r/10\rfloor=\lfloor n/1000\rfloor`$ touched rows, by the linear obstruction applied to the restricted identity. Take a union bound over the original $L$ cubes. It gives

```math
7/8\le L e^{1/4} q^{-(t+1)} .
```

This proves the statement. No term is split, no cost is discounted for further coincidences of restricted masks, and we never union bound over all choices of a label. The argument uses one list fixed before sampling. Choosing coefficients after seeing a restriction would change the quantifiers.

## Results of the frozen test

[adverse.py](adverse.py) uses only integer arithmetic. It enumerates all 229 partial matchings on six rows and three columns, including all 120 column-saturating injections. For symmetric sums of indicators that $j$ specified rows are empty, use coefficient $`c_j`$ on each of the $`\binom6j`$ choices. With $u$ empty rows the sum is $`\sum_{j=1}^6 c_j\binom uj`$. The program checks $`3\le u\le6`$ and retests every solution on the actual boards.

| Field | Solutions in this family | Least support here | One minimizing vector in order from one to six |
|---|---:|---:|---|
| $`\mathbf F_2`$ | 4 | 27 | $`(1,0,0,1,1,0)`$ |
| $`\mathbf F_3`$ | 9 | 21 | $`(0,0,1,0,0,2)`$ |

These are restricted minima. The sum of single empty rows alone has values $`(0,1,0,1)`$ and $`(0,2,1,0)`$ respectively in increasing order of mark count. Thus it suffices on the three-mark slice over the first field, and fails on the blank input in both.

For each injection $Q$, evaluate the alternating sum of a cube $W$ on all eight submatchings of $Q$, with weight $`(-1)^{3-|X|}`$ at $X$. If its positives are $P$ and its zeros $Z$ **including** the named row, the result is $`(-1)^{3-|P|}`$ when $`P\subseteq Q\subseteq P\cup Z`$, zero otherwise. A missing required positive kills every summand and a free edge pairs opposite summands. The constant itself has alternating sum zero.

* Two full empty rows alone give zero on every injection. Fixing the whole board to zero gives $`-1`$ on all 120 injections, with sum zero in both fields. Many labels can describe the very same dense mask.
* Name row zero empty and fix cells $`(1,0),(2,1),(3,2)`$. Taking successively zero, one, two or three positive cells in that order and making the rest negative gives integer totals $`-4,3,-2,1`$. The totals over the 60 injections avoiding row zero are $`-1,1,-1,1`$. The two sums test different sets of injections.
* If only the first two cells are fixed negative in addition to the named row, one injection still contributes, using that row in the third column. None avoiding it contributes. Requiring a second empty row and a positive in a third row gives two contributing injections in the full test.

This explains two failed shortcuts. Summing over injections may cancel in small characteristic, and an individual dense mask can touch all the tests. The proof above uses a linear map normalized at one on expanding restrictions and pays the survival cost of each dense mask before the union bound.
