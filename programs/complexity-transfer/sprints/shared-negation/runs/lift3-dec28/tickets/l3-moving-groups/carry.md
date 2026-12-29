# One binary carry handles many long products

**Stronger countertest.** In [the same model](law.md), keep the unmarked band, arbitrary off-band receiver, positive all-mark decision $F$, and the six pair checks of [the full redesign](redesign.md). The mixed radix in [the earlier test](limits.md#defeating-a-degree-only-interpretation) encodes each long product separately. We can avoid reading out **any** individual product. This is important even for terms with unknown locations, changing orders of the two permission sites, and growing arity.

Suppose on legal inputs the answer is the XOR of

* a part represented as parity of a sum $p_0$ of at most $`K_0`$ local positive bits, for instance the kernel evaluations for a low binary degree part, and
* $m$ products of literals of the logical labels, of **arbitrary lengths**. Allow padding by zero, arbitrary overlap and repeated factors. The list of required literals for these $m$ products must be computable from the unmarked data with both polarities on the admitted band. Charge this step and the evaluator of the first part. In the applications below both fit $`O(P^4)`$ before replication. A constant flip can be included in $p_0$.

We give a transfer at $`m,K_0=O(P)`$, with **one possible crossing record** on both laws at each individual cut. For fixed bounded blocks containing each label's two sites, the score length is $`2T+O(m+K_0+1)`$, conflicts at most $`2R+O(m+K_0+1)`$ and joint positive size $`2s+O(P^5)`$. The cuts can have balance any fixed fraction **below one eighth**. For entirely arbitrary paired positions we give several separate prices below. In particular the same linear conflict overhead and constant records hold if score length up to $`O(P^2)`$ is allowed. The decoder in every case gets just the two unary tables. Uniform upper bounds on individual log range, conditional entropy, and table length are different restrictions.

## The second digit

Make two partial conjunctions $`x_{i0},x_{i1}`$ whose AND is product $i$. Assign every required literal to one of the two. Empty conjunctions are true. For an absent product use a fixed zero instead. With $`N=\sum_{i,\alpha}x_{i\alpha}`$,

```math
 \binom{N}{2}=\sum_i x_{i0}x_{i1}
              +\sum_{i\lt j}\sum_{\alpha,\beta=0}^1 x_{i\alpha}x_{j\beta}.     \qquad (11)
```

The parity of $`\binom N2`$ is the second lowest bit of $N$. Partition the mixed terms on the right into groups $g$, and let $`c_g`$ be the parity of the terms of group $g$. The second lowest bit of the **integer sum**

```math
                  p=N+2\left(p_0+\sum_g c_g\right)                    \qquad (12)
```

is the desired answer. In particular the mixed terms can be paid by a single bit each **per group** if one can compute that bit on its own cut. Carries from further additions are immaterial. No negative weights are used.

## Where the partial values live

Take an integer $D\ge2$ fixed once. Index the $m$ terms by distinct words of length $D$ over $`b=\max(2,\lceil m^{1/D}\rceil)`$ letters, padded to the whole grid of $`b^D=O_D(m+1)`$ terms. Use the natural lexicographic order. Associate a binary string $`s_i`$ on marked positions to word $i$ by the following table.

1. Give each marked position a row $`(r,\omega)`$ where $`1\le r\le D`$ and $`\omega`$ is one of a list of $O(b)$ binary strings on the $b$ letters. In the list each column is unbiased and each pair of distinct columns jointly uniform. For example use distinct nonzero binary vectors of dimension $`\lceil\log_2(b+1)\rceil`$ for the letters and evaluate their dot products against all vectors of that dimension. Use all rows evenly up to rounding. For the block version keep each whole block in one row, greedily balancing total sizes.
2. Set $`s_i=\omega(i_r)`$ on this row. Give a literal to partial $`\alpha`$ of term $i$ if the position of its **true rail** has $`s_i=\alpha`$. For a reversed literal this is the zero option of the label. Every $`x_{i\alpha}`$ is positive, since unmarked data determine the inclusion conditions on the band and the raw true rails themselves are used. No complements of marked inputs are needed. All its varying positions lie in that half. In the block version its opposite rail is available locally too, since both options are in the same block.
3. For $i\lt j$ take the first differing coordinate $r$ and the letters $`a=i_r`$, $`a'=j_r`$. Group by $`(r,a,a',\alpha,\beta)`$. All partials used in that group miss the positions in rows

```math
       (r,\omega)\quad\text{with}\quad
       \omega(a)=1-\alpha,\qquad \omega(a')=1-\beta .
```

These positions number $`n/(4D)+o(n)`$ independently of all actual layouts and of the number of terms. Indeed there are $`O_D(b)=o(P)`$ rows and block sizes are bounded. Put exactly those positions on the remote side of that group's cut. **All** mixed products assigned to the group can be processed together on the other side with all unmarked data. The omitted positions can be different for every group. Each unordered pair occurs once for each choice of its two partials. There are at most $`2Db(b-1)`$ groups.

In the block case compute each $`c_g`$ locally by AND and dual-rail XOR. For example use the opposite literal for a false factor, and an OR for the failure of a conjunction. On legal inputs these positive circuits give both polarities. Use $D=2$. Both the number of partials and the number of corrective bits are $`O(m+1)`$. Their individual records are constant, including corrections that involve many products. Implement (12) directly by repetitions. Replace $p$ in the [short score (8)](redesign.md#illegal-permissions-without-a-multiplication-of-lengths) by this sum, and $K$ by its maximum length. The last digit now uses the second bit. All other checks and masks stay unchanged. This proves the claimed length and conflict prices. Each group needs at most $`O(P^4)`$ gates even if the assignment circuit and the partials are recomputed separately before forming up to $`O(P^2)`$ mixed ANDs and folding their parity. All constants here are independent of the arities.

## Arbitrarily moving partners

Without blocks, the other rail of a literal may be remote in a correction group. Arbitrarily interchanging the polarity or order of paired sites can cause exactly this problem. The true rails forming $`x_{i\alpha}`$ are still local to that group. The following options expose the first missing resource.

**A positive list for a signed local bit.** Given $a$ locally available positive bits of weight $w$, and a signed function $G$ of those bits and unmarked data, use a positive simulation $`G_t`$ at each weight $`0\le t\le a`$. The other rail for a bit is threshold $t$ with that bit omitted at weight $t$. Maintain the two polarities of the signed computation. The $a+1$ bits

```math
             [w\ge t+1]\lor([w\ge t]\land G_t)
                    \qquad (0\le t\le a)
```

sum to $`w+G`$ on the band. The entries below $w$ are one, the one at $w$ is correct and the later entries are zero. The computation remains positive off the band.

1. **Constant record, short list for sparse terms.** For each group use this list on its participating partials and include those partials once more. Its new count has parity $`c_g`$ since it equals twice their weight plus the correction. At fixed $r,a,a'$ there are at most $`2b^{D-1}`$ distinct partials of the chosen polarities. Their assignment and the list are local. The total allowance for (12) and hence the overhead in both (7) quantities $T',R'$ is $`O_D(K_0+(m+1)^{1+1/D})`$. For $`m=O(P^{1-\delta})`$ with fixed $`0\lt\delta\lt1`$, choosing $`D\ge\max(2,2/\delta)`$ gives $`O_D(K_0+P^{1-\delta/2})`$. The fixed balance fraction can be anything below $`1/(4D)`$. There is no restriction on the order of the endpoints. The gate exponent stays fixed.
2. **Larger tables, constant record and linear conflict overhead.** Take $D=2$. For each group instead use the list on **all** its local marked positions with $G$ computing the correction by signed gates. Include each remote mark once as a separate local producer with its own bisection putting that mark on the output side. Let $d(u)$ be the number of legal labels, computed in unary from unmarked data. Append $`n-d(u)`$ unmarked bits by complementing these unary values in the unmarked simulation. On legal inputs the list plus these additions sums to $`n+c_g`$ because the total marked weight is $d(u)$. Use this whole sum in place of $`c_g`$ in (12). On legal inputs this adds the **same** offset $`2n\#\{g\}`$ every time, so subtract that fixed number analytically for defining the labels of the diagonal table. The table itself needs no free subtraction. Each included input bit and each auxiliary gate is counted. The score length is $`2T+O(K_0+P(m+1))`$, and every individual crossing record is constant.

   In (8) take $K$ large enough for the full list including illegal settings. Its first digits $`l,w,t`$ have only a constant number of possibilities. Within every illegal digit triple the entire sign is fixed by those digits. Cross-triple conflicts are hit at the start of the later digit range. Inside the unique legal triple all realized scores lie in an interval of length $`O(K_0+m+1)`$ after removing the common offset. Hence **even at this larger length** $`R'\le 2R+O(K_0+m+1)`$. The outer three ranges stay strictly separated with the full longer weights. This is an enlarged-table result, separate from $`T'=O(P)`$.
3. **Linear length and zero conditional information.** Take $D=2$ and compute the remote marked count in unary on its own side once per group. Send that count only, with no feedback. On legal inputs its value is determined exactly by $d(u)$ and the local mark count. Obtain the complement of each local marked input by testing total marked weight at least $d(u)$ after omitting just that input. Implement the variable threshold by its finitely many cases with unmarked indicators. Thus on legal words the correction is available locally with both rails. The linear overhead in $T',R'$ of the block version applies, with log range at most $`\log_2(n+1)`$ per record. The incoming conditional entropy given local raw data is **zero**, even after conditioning on any positive hit, and all other crossing records are constant. This version makes no claim of bounded unconditional log range.

For the three variants a common generous additional allowance is $`O(P^6)`$ positive gates. There are $`O_D(P)`$ groups and at most $P$ weight indices per group up to constant factors. Each index costs at most $`O(P^4)`$ including reconstruction of the list and unmarked data under the stated size assumption. All counts and their occurrences fit $`T'=O(P^2)`$ so that the extra tables and full selection cost at most $`O(P^4)`$ beyond the producer and regional computations. The [conversion](conflicts.md) uses triangular tables and depends on $T'$ quadratically for any length. In particular it does not need the polynomial-discrepancy assumption $`T'=O(P)`$ for this direction.

## All arities in a linear total budget

On the [actual tree laws](law.md) take any disjoint family of serial products described there, even **removing the upper bound on every tree size in the syntax**. This larger class is still recognized and evaluated by the same $`O(P^4)`$ computations. Split at $`d=\lfloor\ell/8\rfloor`$ labels per term. The short part has an evaluator on legal labels by the same unmarked routing and two-rail simulation, with long terms skipped. On its masks the supplied labels are legal, so this evaluation need only be positive and correct there. Use kernel colors of length $d+1$ with blocks and $2d+1$ for arbitrary pairing. Either price $`K_0=O(P^{1/4})`$ suffices. The number of larger products is $`m=O(P/\ell)`$ by the linear total incidence count. No sparsity of their successful evaluations is assumed. For overlapping products the same calculation needs just linear total incidence, the stated evaluator for the short part, and the separate positive bit for arbitrary permissions.

For all these fixed-block forests, allowing every ordering of the products and paired options, (7) now holds with overhead $`O(P/\ell)`$ in both length and conflicts and joint gate bound $`2s+O(P^5)`$. For arbitrary partners under the stated hypotheses, the larger-table and zero-conditional-information versions each keep this conflict overhead at $`2s+O(P^6)`$. At literal $`P^8`$ these fit with $`s=o(P^8)`$. At every other fixed degree compare with the displayed costs, in particular strictly above degree five or six respectively with little-oh slack. Costs for extracting an actual signed source are as in [the price calculation](limits.md#actual-gates-and-saving-at-growing-parameters).

The resulting NOT count is at most $`\log_2(P/\ell+R+1)+O(1)`$. Hence the entire class preserves the lower-cost receiver's prospective **upper midpoint, endpoint, or any smaller diverging saving**, including on any subsequence where supplied. It does not supply the original saving. For a real control insert the reviewed width seven decision. Even at $`O(P^7)`$ total gates the placements can look constant on the whole new pair of laws, with *one answer on both closures* after selection. This does not contradict the affine-readout lower bound (9). Taking just the next binary digit already changes the answer. The corresponding unrestricted lower obstruction at linear length with constant log range for unrelated placements and arbitrary moving partners remains open.
