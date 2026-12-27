# A cost for every choice of false anchors

How much can the [restriction argument (3)–(7)](axes.md) gain by optimizing the anchors? For the method below, even allowing **all** choices together, a growing exponent is unavoidable. The example has a cheap positive redesign.

## The method being tested

A query puts the same variable input $x$ in any nonempty group of blocks and fixes all others to arbitrary false words. Allow any number of queries. Give the method all of the following observations.

* The weights of the resulting label word and its complement, and the number of new labels compared with setting the varying blocks to zero. The same counts can use unions of separate axes.
* The values of the left pruning on that word and of the right pruning on the complement, to any depth strictly below $`h=\lfloor d/r\rfloor`$. One may dualize. For the right test one may restrict to the labels outside the fixed prefix as in the last step.
* Any functions of these numerical and Boolean observations.

Now list conjunctions of literals of the original inputs or individual bank outputs at those queries, allowing either polarity, and enable each conjunction by any condition on the observations. Take their OR to describe the ones, or describe the zeros this way. This includes the threshold and positive list in (7) as well as both shallow endpoint tests. We bound the number of terms. Factoring a list into new shared computations on the varying bits is outside this method. That distinction matters even on the example.

## Instance

Take $`k\ge2`$ and put

```math
r=k+3,\quad d=(r+1)k-1,\quad m=2^d,\quad
L=\left\lfloor\frac{m}{4r}\right\rfloor,\quad n=2L .
\qquad (8)
```

Since $`(k+1)^2\lt d+1\le(k+2)^2`$, this satisfies (1) and $`h=k`$. Split a block into two halves of $L$ positions each. In each half index positions from zero. On the $k$-sets of a half choose a most frequent residue $`\rho`$ of the sum of indices modulo $L$. The class $`\mathcal C`$ has at least $`\binom Lk/L`$ words. Replacing one present position by a different absent position changes the residue. This is [Graham and Sloane, Theorem 1](https://fanchunggraham.ucsd.edu/ron/papers/80_05_constant_weight.pdf#page=1).

Set $f$ to zero below weight $k$ and one above. On layer $k$ prescribe as follows.

| Positions of the word | Answer |
| --- | --- |
| Entirely in the first half | One just for $`\mathcal C`$ |
| Entirely in the second half | Zero just for $`\mathcal C`$ |
| Meeting both halves | Zero |

The function is increasing. A positive circuit of polynomial size tests for a $k$-subset of either half with any specified residue. Maintain bits for the existence of a subset of each size through $k$ and residue after each prefix. At position $i$ retain the old bit or AND the new input with the bit for one fewer element and the residue decreased by $i$. The empty set initializes residue zero. This uses $`O(kL^2)`$ gates. OR the accepted subset tests with the high threshold. A source of size $`O(kL^2+n^2)`$ using one NOT is also available. With $G$ the corresponding positive test for a rejected $k$-set, use

```math
[|x|\ge k+1]\ \lor\ ([|x|\ge k]\land\neg G(x)).
```

For mixed $k$-sets use the two nonempty halves and the weight threshold. All layer words are sensitive for that source. Each rejected word of smaller weight can be filled to a mixed $k$-set, since $`k\ge2`$ and $`L\ge k`$.

## Proof system

Use the $r$ raw blocks, one marker per block testing weight greater than $k$, then $`p=m/4`$ constant ones and $`q=m-r(n+1)-p\ge k`$ constant zeros. Use the dual bank on the right. Take

```math
a=p,\qquad b=r(n-k)+r+q-k,\qquad a+b+1+d=m.
```

The left circuit accepts any marker. It also accepts an accepted $k$-set in any raw block together with a fixed $`p-k`$ of the constant ones. The right circuit requires every marker, a fixed $`q-k`$ of the last group, and in each block at least $`n-k`$ positions passing the following test. At weight exactly $`n-k`$ they must complement a rejected $k$-set. Use the threshold of $`n-k`$ on the other raw positions of that block for each complementary bit, then apply $G$. This is positive and exact on the stated layer. **Additionally let each circuit accept every set larger than its own budget.**

On a short right proof all counts are tight. A left marker intersects it. Otherwise an accepted $k$-set cannot be contained in a rejected $k$-set of that block and so meets the right proof. This proves global intersection. A true block enables its marker or its accepted $k$-set with the fixed ones. On false inputs, pad each raw block to a rejected $k$-set and use its complement, together with the required markers and filler. This proves both coverages. The tests are blockwise and both budgets have order $m$. All gates, labels and $`rn`$ input positions together cost polynomial in $m$.

## Indistinguishable counts and distinct terms

At $`|x|=k`$ a varying block contributes exactly $k$ raw labels and no marker. A fixed false block contributes at most $k$. Hence the total weight $w$ in **every** query satisfies

```math
a+k\le w\le a+rk,\qquad m-w\ge b+k .
```

All counts are constant on this layer for each query. Both prunings at any depth below $k$ return one, since even after that many deletions the relevant word is strictly oversized. Restricting the right bank to the outside positions leaves the available complement unchanged in size. The summary bits and their duals therefore distinguish no layer words. The same is true if queries are chosen adaptively using these summaries. Every individual bank literal on this layer is constant or a signed bit of $x$.

An enabled signed term accepting two distinct first-half members $X,Y$ of $`\mathcal C`$ accepts every word between $`X\cap Y`$ and $`X\cup Y`$. Swap any position of $`X\setminus Y`$ for any position of $`Y\setminus X`$. This gives a rejected layer word in that interval, impossible. Thus at least one term per member is needed. For a list of zeros use the second half and the same swap. Either choice costs at least

```math
\frac{1}{L}\binom Lk\ \ge\ \frac1L\left(\frac Lk\right)^k
    =m^{k-1-o(1)} .
\qquad (9)
```

Indeed $`L=\Theta(m/r)`$ and $`k\log k=o(\log m)`$. Distinct indispensable terms also require at least their number minus one binary OR gates when combined as a list. The bound is superpolynomial even in $`rn+s+m+c+1`$. The exponent in (2) on $m$ is therefore close to necessary for the stated alternatives of shallow pruning and explicit listing. Higher pruning, a general ordinary decision on the layer, or a new positive circuit can use other information. The subset recurrence above is already such a positive circuit.

## Checks

[Layer.lean](Layer.lean) imports the pinned pruning recurrence via [formal.py](formal.py). It checks that a deletion drops at most one label, persistence of the oversized shortcut, the two weight inequalities and floor computation given the budget identities, and the interval obstruction to reusing a signed term given the swap property. The checksum construction and asymptotics are hand arguments.

[The finite control](layer.py) uses $`k=2,3,4`$ with $`L=6`$ and the same padding rule for $q$. It compares both implementations on 12,288 words, checks 11,965 local opposing support pairs, 96 swaps and 567 choices of the number of varying blocks, fixed contribution and shallow depth. For the latter it runs the threshold recurrence on the oversized shortcut alone, grouping deletions by whether the position is present. It also checks the boundary where that shortcut ceases to suffice.
