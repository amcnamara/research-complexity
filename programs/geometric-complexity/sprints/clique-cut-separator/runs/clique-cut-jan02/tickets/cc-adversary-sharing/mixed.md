# Physical inequalities that must respond on both sides

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The [previous bound](../cc-adversary/slots.md) took differences between equivalent required encodings. Here take a second difference, between equivalent **forbidden** encodings as well. A physical inequality contributes nothing if either its slack or its multiplier is unchanged. Arbitrarily many products that change on just one side are allowed.

## Quantifiers and tradeoff

Use the [registered grid](../../../../MODEL.md#the-registered-test), $N=2dw$, $w=dJ$. Fix any lift with $s$ inequalities, affine projection, free equations, arbitrary real precision and possibly unbounded fibers. Choose one preimage per required corner $x$, with physical slacks $`p_i(x)`$. For every forbidden corner $y$ choose any affine reading $`H_y`$ nonnegative on the projected polyhedron and strictly negative at $y$. Choose any nonnegative Farkas multipliers $`q_i(y)`$. Thus on the chosen lifts

```math
                  H_y(x)=q_0(y)+\sum_{i=1}^s p_i(x)q_i(y),\qquad q_0\ge0.
```

No relationship between the readings for different names is assumed. In particular, no scale lower bound or fixed Hamming normals are imposed.

Use pairs $x,x'$ encoding the same required array and pairs $y,y'$ encoding the same forbidden array. On each side it suffices to use **one edge and two or three changed bits**. The edges on the two sides need not agree. Let $a$ be the ordinary rank of

```math
 M_{(x,x'),(y,y')}=
 H_y(x)-H_y(x')-H_{y'}(x)+H_{y'}(x')
 =\sum_{i=1}^s (p_i(x)-p_i(x'))(q_i(y)-q_i(y')).                     \qquad (1)
```

**Claim.** For absolute constants $`c,\eta\gt0`$, all sufficiently large $m$ and $`4m\le r`$,

```math
                  a\,m^3\log^3 m\le cN
             \quad\Longrightarrow\quad s+1\ge 2^{\eta m}.             \qquad (2)
```

In particular at polynomial total cost at least $`\Omega(N/(\log^3 k\,(\log\log k)^3))`$ **distinct physical inequalities** must have both changes somewhere. Indeed $a$ is at most their number. Use $`m=\lceil B\log k\rceil`$ with $B$ large enough for the polynomial, since $`N=\Theta(k^9)`$. Even without a cost limit on the one-sided terms, sufficiently few jointly changing products force exponential total cost for $m$ proportional to $r$. A given product counts once, even if it sees every digit, field and matching.

This does not give superpolynomial cost unconditionally. The [one-sided redesign](common.md) can put all such changes in just $4N$ transition slots at additive linear cost. Its invariant core is still charged. The [Hamming control](#sharp-control-on-what-is-counted) below attains the maximum mixed rank.

## Preparation from the earlier argument

Here are the geometric ingredients, with details of their prior construction in [the position proof](https://github.com/amcnamara/research-complexity/blob/9cd78648e89e0183a125fb7d30eaf6f0ab508d8a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary/slots.md). We use a longer list of disjoint families and a different choice of encodings. Put

```math
 \begin{aligned}
 g&=\binom{4m-1}2,\quad L=100m,\quad b=\lceil\log_2(1000(m+1)^2+1)\rceil,\\[0pt]
 t&=b+\lceil\log_2(4(g+4)L)\rceil,\quad T=2^{t-b},\\[0pt]
 W&=t+1+\lceil\log_2(2m+3)\rceil,\quad B_0=\lfloor w/W\rfloor .
 \end{aligned}
```

Use $`B_0`$ disjoint blocks of $W$ levels. A position is an edge in a block. With positive and negative bit units $`P_h,Q_h`$ at local level $h$, the physical switches are

```math
 E_h=P_h+Q_h,\qquad D_h=P_{h+1}+Q_h-P_h,\qquad b\le h\lt t .
```

At any fixed $`0\lt u\lt2^b`$ the endpoints are $`(u,0),(u+2^h,2^h)`$ and $`(2^h,2^h-u),(2^{h+1},2^{h+1}-u)`$ respectively. A unit clique realizes each difference on required names. Every switch uses two or three toggles. Its physical vector is independent of the small value being encoded.

Let $`h_y`$ denote the linear part of $`H_y`$. Associate to a switch $v$ the vector

```math
              \pi(v)=\big((h_y-h_{y'})(v)\big)_{(y,y')}.
```

These vectors lie in a space of dimension at most $a$ by (1). Put

```math
 J_0=2g(t-b),\qquad l=8\lceil\log_2(8J_0)\rceil,\qquad R=8lJ_0 .
```

In each of $R$ rounds choose independent vectors $`\pi(v_j)`$ from distinct remaining positions. Maximize cardinality first, then Euclidean volume. Remove just the chosen positions. Each round removes at most $a$. For any switch $v$ at a never-removed position, in **each** round one has

```math
          \pi(v)=\sum_j c_j\pi(v_j),\qquad |c_j|\le1 .                 \qquad (3)
```

Otherwise one can append $v$ or replace a selected vector to increase volume, using an available new position. An empty round forces $`\pi(v)=0`$.

In some block at most $`Ra/B_0`$ positions were removed. The graph of removed edges in that block has an independent set of size at least $`k^2/(k+2Ra/B_0)`$ by the random-order bound. This is at least $4m-1$, since $`R=O(m^2\log^2 m)`$, $`B_0=\Omega(w/\log m)`$ and $`Ra/B_0=O(c k^2/m)`$ by the budget in (2), with $`k\ge12m`$. Call the block active. All positions between the chosen $4m-1$ labels there are unused.

### Reference columns and the three neighboring arrays

As in [the compensated construction](../cc-adversary/slots.md#activate-a-small-table-and-fix-everything-else), take $3m$ of these labels as variables, arranged into $m$ pairs and $m$ neutral labels. Use one more as a marker and the remaining $m-2$ as helpers. A cut $S$ selects the marker and one from each variable pair. Let $G$ be the variable-variable edges and the edges from a variable to the marker or helpers. Choose $r-m$ padding labels outside the independent set.

For an $m$-subset $A$ of the variables let $`U_A`$ be the sum of the mask on $A$ and the padding, and for each variable outside $A$ one mask on that variable, the marker, all helpers and the padding. Every variable occurs once. Entries on $G$ are binary, and all others are fixed independently of $A$. The unnormalized loss on $S$ is $(j-1)(j-2)/2$ for $`j=|A\cap S|`$ because every extra mask has one or two hits. Fix a common tight $`A_0`$ using a full pair and $m-2$ neutral variables.

Use in every block a common integral sum $C$ of masks tight for all these cuts with $`1\le C_e\lt2^b`$. To recall its construction, partition labels other than paired labels and the marker into at most 12 groups of size at most $`\lfloor(r-3)/2\rfloor`$. Cover one or two groups by a mask with the marker, a group and each paired label by a mask with the marker, and every two paired labels by a mask with one full pair and no marker. Complete by unpaired labels other than the marker. Fewer than $`1000(m+1)^2`$ masks suffice.

In the active block add $`T U_A`$ in units of bit $b$ for each reference column. For the negative row of a given cut take a maximum-volume basis of the augmented tight vectors $`(1,U_A|_G)`$. From a disjoint variable mask $D$ make two swaps $`f\to u,h\to v`$ into selected variables. Use subscripts for the swaps and the trade

```math
     \Delta=U_D-U_{D_1}-U_{D_2}+U_{D_{12}}
           =e_{uv}+e_{fh}-e_{uh}-e_{vf}.
```

Add the three swapped masks and a one-hit mask containing $f,h$ to the basis list. All are tight. With $`q\le g+5`$ the resulting length, use the negative increment

```math
                Y=(T-qL)U_{A_0}+L\sum_{A\ \mathrm{listed}}U_A-\Delta.
```

This has loss minus one in active units. Omitting the trade gives a genuine tie and changing its sign gives a genuine positive array, since the two single swaps are paid in the list. On $G$ the negative increment lies in $[0,T]$. The positive entries of $`\Delta`$ are covered in the list, and $`D_{12}`$ misses both negative edges. Off $G$ every increment is the same fixed multiple of $T$ as for the reference columns. On these fixed positions preserve all reserved switches using the [higher-bit addition](../cc-adversary/slots.md#positions-and-exact-switches). For a contribution $`j2^t`$ use $`(j+z)2^t,z2^t`$ in the two fields with $`z=j\bmod 2`$. The positive bit $t$ and all negative bits below $t$ remain available for the switches.

## Average active digits before testing a row

At each active position on $G$ and increment $`0\le u\le T`$ put

```math
             (p,n)=(u+Q,Q),\qquad Q\text{ uniform on }\{0,\ldots,T-1\},
```

in units of bit $b$, above the disjoint low background digits. The lower $t-b$ bits of **each** field have means $1/2$ and the positive top bit has mean $u/T$. Take these choices independently. All other positions will be fixed at shared starting endpoints. Thus the mean string $z(u)$, with vector argument over $G$, is affine in the increments. For each $A$ fix one preimage per actual reference name and average. These common lifted columns project to $`z(TU_A|_G)`$, written $`z_A`$. Convexity is used only on required points.

At a given cut let $y$ be the actual forbidden string from $Y$ with the indicated random encoding. Its mean is $`\bar y=z(Y|_G)`$. For each active switch $v$ on $G$ there is a coefficient $`\gamma_v(y)`$ with

```math
         y-\bar y=\sum_v \gamma_v(y)v,\qquad
         \mathbb E\gamma_v=0,\qquad |\gamma_v|\le2.                    \qquad (4)
```

Indeed for $`b\le h\lt t`$ write $`p_h,n_h`$ for centered digits, and $`r_b=0`$, $`2r_{h+1}=r_h+p_h-n_h`$. The coefficients of $`E_h,D_h`$ are $`n_h+r_{h+1},-r_{h+1}`$. Expanding that pair of switches gives the two centered lower digit terms plus $`r_h P_h-r_{h+1}P_{h+1}`$. The final carry cancels the decoded lower difference, so the top digit is $`-r_t`$. Equivalently the switch sum equals the lower digit terms **minus** $`r_t P_t`$. Each $`|r_h|\le1`$ and all have mean zero.

Any two such forbidden names are connected within their decoding by elementary changes in (1). On one pair of unsigned strings with nonnegative difference, remove the top negative bit together with the positive bit there if present. Otherwise some higher positive bit exists. Advance the top negative bit through empty places using $`-2^j=2^j-2^{j+1}`$ and merge against the first higher positive bit by $`2^{j+1}-2^j=2^j`$. These moves use at most three toggles. Repeat until the negative field is zero. Apply this inside the active window, since its signed value is nonnegative. It follows that (3) makes

```math
         \sum_j c_j h_y(v_j)=h_y(v)+K                               \qquad (5)
```

for an offset $K$ independent of the name at this forbidden array. Crucially $K$ can be computed on a single fixed name **before** choosing any reserved starting endpoints. For endpoint variations themselves the connecting changes are already elementary.

## Pairing two expansions absorbs arbitrary offsets

For each active switch $v$ on $G$ use four groups of $l$ disjoint pairs of rounds, never reusing a round. This fits since there are at most $`J_0`$ such switches. For each round independently toss a fair sign $`\sigma`$. Choose the starting endpoints so their reading minus the opposite reading on position $j$ is $`\sigma\,\mathrm{sign}(c_j)h_y(v_j)`$. Zero coefficients can use either orientation. Use the canonical background at unassigned positions. These are common starting corners for every row and column.

At the anchor column $`A_0`$, for **each** realization of $y$, one may switch to the cheaper endpoint independently at every reserved position. All resulting names are required. On this round the available decrease is at least

```math
              \max(0,\sigma(h_y(v)+K))
```

by (5) and the coefficient bound. In a pair of rounds call the signs favorable if the larger offset $`K_+`$ gets plus and the smaller $`K_-`$ gets minus, breaking ties in advance. The two decreases sum to at least

```math
                 |h_y(v)+(K_++K_-)/2|.
```

This holds for every choice of $`h_y(v)`$, even depending on the selected endpoints. Simply taking signs relative to a mean reading chosen **after** the endpoints would not justify the probability estimate.

For a fixed cut each pair is favorable with probability $1/4$, independently over disjoint pairs. The probability that some group misses is at most $`4J_0(3/4)^l\le1/2`$. For the row family used below there is therefore a single choice good on at least half the rows. Fix it once. For each good row take one favorable pair per group. Since $`\mathbb E\gamma_v=0`$, any one of the four corresponding midpoints $K'$ satisfies

```math
       |\mathbb E\,\gamma_v h_y(v)|
          \le 2\mathbb E\,|h_y(v)+K'|.
```

Sum the four discounts and then sum over $v$. Nonnegativity on all switched anchor names and (4) imply

```math
                \alpha:=\mathbb E H_y(z_{A_0})
                      \ \ge\ 2|\mathbb E h_y(y-\bar y)| .            \qquad (6)
```

The anchor reading is averaged over actual preimages, independently of $y$. A favorable change may depend on $y$ because it only proves a bound on a valid inequality.

## Price the same physical inequalities once

For a good row take the affine reading $`\mathcal H=\mathbb E H_y`$ and write $`s_A=\mathcal H(z_A)`$. Every actual $`H_y(y)`$ is strictly negative. Consequently (6) gives

```math
                   \mathcal H(\bar y)\lt \alpha/2 .
```

The mean bit section is affine. Denote the linear part of $`V\mapsto\mathcal H(z(TV))`$ by $F$. Thus

```math
       (T/2-qL)\alpha+L\sum_{A\ \mathrm{listed}}s_A\lt F(\Delta).
```

Normalize by the largest reading on the disjoint and tight columns. This is positive by the four-term expression for $`F(\Delta)`$, which after normalization is at most two. Since $`T/2-qL\ge L`$, the listed sum is below $2/L$. Every augmented tight column has expansion coefficients bounded by one in the chosen basis. Thus every tight reading is below $2/L$. A single swap between masks disjoint from the cut changes the reading by at most $12/L$. Indeed take two more common labels of those masks and swap them independently for two distinct selected variables. The reading is quadratic in the resulting three swap bits. Its third difference is zero and the other six terms are tight. At most $m$ steps connect any two disjoint masks, so every disjoint reading is at least $1-12m/L$.

Let $`4l'-1\le m`$ be largest possible. Index rows by $l'$-subsets of those pairs, selecting the first member on the subset and the second elsewhere. Use columns taking the first members on an $l'$-subset and padding to $m$ by neutral variables. The variable hit is the intersection size. Choose the common orientation above for this family. Zero out the bad rows. Farkas on the **same** lifted columns, averaging the multipliers before row scaling, gives at most $s+1$ nonnegative products. Setting a row to zero also zeroes its left multipliers.

By [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957v3#page=10), at parameter $1/2$ the difference between half the disjoint mean and the one-hit mean on uniform pairs of the given sizes is at most $`2^{-\Omega(l')}`$ per product, since each product is at most one on these cells. Both distributions have uniform row marginal. Thus

```math
                (1-12m/L)/4-2/L\le(s+1)2^{-\Omega(l')}.
```

The left side stays positive. This proves (2) with no independence assumption on the physical products.

## Sharp control on what is counted

For $`H_y(x)=H(x,y)-\epsilon`$, (1) is $`-2(x-x')\cdot(y-y')`$. Both sets of differences span the decoder kernel. On the required side use the [unit-clique changes](contrast.md#first-test-on-the-actual-strings), decomposed into the elementary steps above. On the forbidden side keep a different edge negative and use the same changes. The mixed rank is $N-d$ for every shift. The [shared digit construction](common.md) realizes that full rank with at most $4N$ jointly changing inequalities plus invariant or one-sided terms. Hence a lower argument cannot repeatedly add the price of (1) for different active blocks. The canonical part of the price remains unresolved.

## Replay

[Mixed.lean](Mixed.lean) proves the paired offset inequality, centering, a contribution estimate, the signed carry step and the anchor implication. Use the [pinned command](contrast.md#checks-and-scope) with `Mixed.lean`. Only `propext`, `Classical.choice` and `Quot.sound` occur. [mixed.py](mixed.py) checks the Gram ranks through width nine, 22,098 centered encodings, 2,500 discount tests, 148,672 elementary steps on eight-bit fields and five budgets. Run `python3 -B mixed.py`. The all-size realization, common choice, asymptotic estimate and use of the external lemma are by hand. The [review of the earlier result](../cc-check-dimension/review.md) at `9e6269f1dd4ebb3900026e54c5b1d29103d9796e` covers a different rank assumption. Neither this claim nor the position proof receives a verdict from it. Priority remains open.
