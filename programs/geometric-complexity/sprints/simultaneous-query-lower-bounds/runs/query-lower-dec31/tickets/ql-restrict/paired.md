# What an opposite restriction pays for

**RESTRICT · author result for the signed obligation.** With independent uniform frozen words, (4) below lower-bounds the expected number of new indices that support independent rows. The pivot estimate for fresh rank is sharp on antipodal sign blocks. With a coupling giving even *linearly independent* frozen words, a second pair can use exactly the first pair's indices and repeat **every** free singleton row. This persists for a growing number of pairs at the scale $`s=\Theta(u^2/\log u)`$. It defeats adding the local ranks. Both lower targets for unrestricted dictionaries remain open.

## The common set comes first

Work with a list of $L$ arbitrary real vector functions on $m$ signs, with $j$ outputs. Write $A(x)$ for the $`j\times L`$ table at $x$, with rows $`A_c(x)`$. Pay $`s=\sum_i p_i`$, where $`p_i=\Pr_x[A(x)_{:,i}\ne0]`$ under uniform signs. The list is exact on **all** real matrices, so there is a single linear map

```math
 \pi:\mathbb R^L\longrightarrow\mathbb R^{m\times j},\qquad \pi A_c(x)=x e_c^\top .
```

In fact $`\pi e_i=D_i`$ is the stored matrix. This is exactly the full intersection case $`\Delta=mj`$ by the [sprint reduction, A–C](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md). We need no norm control, access outside the list or randomness at query time. The arguments concern arbitrary real common decoders. In particular the original grid gives such tables by subtracting the two complementary binary queries. They use $`m=j=u`$, $`L\le u^3`$ and $`s\le2T(u)`$ for an optimal dictionary.

Choose a nonempty free set $F$, fix its complement $G$ to $y$ and to $-y$, and allow every $`z\in\{-1,1\}^F`$. Let $`S(y)`$ be the **union** of nonzero column indices over the entire pair, before forming any linear combinations. For $`r\in F`$ take the following $j$ rows. Hats denote uniform Fourier coefficients in the full cube, and $`y^B`$ is the product of the signs indexed by $B$.

```math
 E_{r,c}(y) =\mathbb E_z z_r\,\frac{A_c(z,y)+A_c(z,-y)}{2} =\sum_{\substack{B\subseteq G\\ |B|\ {\rm even}}}y^B\widehat A_c(\{r\}\cup B). \qquad (1)
```

This follows by expanding in signs, as in [O'Donnell, Analysis of Boolean Functions, section 3.3, Proposition 3.21](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=76) (2021 revision). The opposite average removes odd frozen degrees. The cubic $`x_r x_p x_q`$ with distinct $`p,q\in G`$ contributes $`y_p y_q`$ in both restrictions. Such aliases can cancel among columns. Under $`\pi`$ all terms with $`B\ne\varnothing`$ vanish and all $`d=j|F|`$ displayed rows map to distinct matrix units. Denote their span by $`E(y)`$.

## Fresh rank, including the previously unused capacity

At step $t$, put $`E=E(y_t)`$, let $P$ span the earlier singleton rows, let $B$ be the union of the earlier active sets and let $`C=\mathbb R^B`$ denote the coordinate space supported there. Put $`Q=\mathbb R^{B\cup S(y_t)}`$. The number of independent rows after erasing the old coordinates is $`h_t=\dim E-\dim(E\cap C)`$. Then

```math
 \begin{aligned}
 h_t &\le \dim(P+E)-\dim P\le h_t+|B|-\dim P,\\[0pt]
 h_t &\le |S(y_t)\setminus B|.
 \end{aligned}
 \qquad (2)
```

Indeed $`P\subseteq C`$, so passing to the quotient by $P$ loses at most as much rank as passing to the quotient by $C$. Use $`P+E\subseteq C+E\subseteq Q`$ for the upper bounds. The same inequalities apply to whole row spaces. For singletons after the first pair, $`\pi(P+E)=\pi P`$, so the entire rank increment is in $`\ker\pi`$. More explicitly, writing $`E_t`$ for the matrix in (1), the stacked rank at time $T$ is

```math
 d+\mathrm{rank}\begin{bmatrix} E_2-E_1\\[0pt] \vdots\\[0pt] E_T-E_1\end{bmatrix}. \qquad (3)
```

Subtract the first rows from their counterparts, then use injectivity of $`\pi`$ on the first row space. The full rows over all these subcubes have image dimension $`j(|F|+\mathrm{rank}\{y_1,\ldots,y_T\})`$, by taking differences in a free coordinate and averages over all free signs. A larger image need not require new indices if $`|B|-\dim P`$ is positive.

For each $y$ fix any $d$ pivot columns of (1). Conditional on $F$, sample $`y_1,\ldots,y_T`$ independently and uniformly. Let $`b_i`$ be the probability of choosing pivot $i$ in one draw and $`q_i=\Pr[i\in S(y)]`$. The new pivots are still independent after erasing old coordinates. Thus

```math
 \mathbb E\,|S(y_t)\setminus B| \ge \mathbb E h_t \ge \sum_i b_i(1-q_i)^{t-1} \ge d(1-\max_i q_i)^{t-1}. \qquad (4)
```

The first draw contributes $d$, with zeroth powers taken as one. Here $`b_i\le q_i\le\min(1,2^{|F|+1}p_i)`$ by the union bound. Independence in (4) is across draws only. For arbitrary couplings use the joint probability of a pivot now and no earlier use. The sum of the middle lower bounds through time $T$ is $`\sum_{q_i\gt 0}(b_i/q_i)(1-(1-q_i)^T)`$. Replacing it by $Td$ discards exactly the collisions of these pivots with old activity.

## A second linearly independent fixing that pays zero new indices

Let $`h\ge3`$, $`b=2^{2h}`$, $`m=j=u=hb`$. In each of $b$ disjoint blocks of $h$ signs, keep one label per antipodal pair $`\{a,-a\}`$ and output $c$. Use $`a_1=1`$ as representative, let the stored matrix be $`a e_c^\top`$ extended by zero outside the block, and use the vector function

```math
 e_c\big(\mathbf1_{x_{\rm block}=a}-\mathbf1_{x_{\rm block}=-a}\big).
```

Summing gives every $`xe_c^\top`$ exactly with $`s=bj`$ and $`L=bj2^{h-1}\le u^3`$. This folds the sprint's sign example in half. It is only a sign example. Freeze two coordinates in each block, leaving $`f=h-2`$ free there.

In a block the paired union consists of the $`2^f`$ antipodal classes per output with the designated product of the two frozen signs. Reversing both frozen signs leaves every singleton row unchanged by (1), since the decoder for that block depends only on its own signs. Rows testing another block have zero entries there. Changing just one frozen sign gives disjoint supports. This is a genuine nonzero cubic alias. For a free coordinate $r$ in that block its row is the sum of the singleton and the cubic row multiplied by the frozen product. Both products occur, and the two nonzero resulting rows have disjoint supports.

Start with a uniform frozen word $y$. Multiply the two entries in block $i$ by the same $`\epsilon_{ti}`$ in trial $t$, where the rows of $`(\epsilon_{ti})`$ are the rows of the all-ones matrix minus twice the identity of order $b$. It is invertible since $`b\gt 2`$. Every trial is marginally uniform, and the frozen words are linearly independent by projecting to one coordinate per block. For any first $`1\le T\le b`$ pairs we have

```math
 \begin{array}{ll}
 \text{union size}&bj2^f,\\[0pt]
 \text{stacked singleton rank}&bjf,\\[0pt]
 \text{whole row rank}&j\big(b(2^f-1)+T\big),\\[0pt]
 \text{whole image rank}&j(bf+T).
 \end{array}
 \qquad (5)
```

To see the third line, orient the labels within each block according to the initial frozen word. In trial $t$ with positive global orientation exactly one entry per block has coefficient $`\epsilon_{ti}`$. Varying that block alone gives all differences of its unit vectors. Modulo the direct sum of the blockwise zero-sum spaces, only the $T$ independent rows of signs remain. Reversing the global orientation negates a row for another choice of free signs. Outputs have disjoint coordinates.

Thus the **second** pair adds $j$ data directions but no new columns and no new singleton rows. The whole rank increases exactly by using up old capacity. Even $`Td/|\bigcup_t S(y_t)|=Tf/2^f`$ is unbounded at $`T=b`$. More strongly, $`Td/L=Tf/2^{h-1}`$ is then unbounded. With that many pairs, no change of basis or redecoding within the storage cap **of this example** could supply $Td$ distinct labels. The rank formulas themselves persist under any invertible mixing with the decoder transported inversely. The active sets need not be preserved by mixing.

### Independent words and random free sets

With any fixed $F$, in block $i$ put $`f_i=|F\cap\text{block }i|`$, $`g_i=h-f_i`$ and $`n_i=2^{\max(g_i-1,0)}`$. Uniform frozen words give $`n_i`$ equally likely local antipodal classes. The singleton rows of one class have rank $`jf_i`$ and different classes have disjoint support. All labels of the class are active somewhere in its paired cubes. The rows vanish when $`f_i=0`$. Consequently the middle inequality in (4) is exact and

```math
 \mathbb E h_t=j\sum_i f_i(1-1/n_i)^{t-1},\qquad \mathbb E\,\mathrm{rank}\begin{bmatrix}E_1\\[0pt]\vdots\\[0pt] E_T\end{bmatrix} =j\sum_i f_i n_i\big(1-(1-1/n_i)^T\big). \qquad (6)
```

In particular, with two frozen bits per block the mean second gain is $`d/2`$ and the total rank is always at most $2d$. Even if the $`2b`$ frozen positions are sampled uniformly without replacement, the expected total singleton rank is at most $`e^2mj`$ for **any** number of trials. Expand $`2^{g_i}`$ as the number of subsets of frozen positions in that block. Each specified $k$-subset is frozen with probability at most $`(2/h)^k`$, giving $`\mathbb E n_i\le (1+2/h)^h\le e^2`$. In both experiments the first $b$ independent uniform draws of $y$ are linearly independent with probability at least $`1-2^{-b}`$. Indeed a real space of dimension $k$ contains at most $`2^k`$ sign words by pivot projection. Sum $`2^{k-2b}`$ for $`0\le k\lt b`$. Independence of the **requests** thus does not resolve the repeats in (1).

### Optimizing the basis of these functions

The decoder space here is the direct sum of the spaces of odd vector functions of each block. Oddness gives mean zero and hence directness by conditioning on a single block. The displayed $L$ functions form a basis. Every nonzero vector function in this space is active with probability at least $`2^{1-h}`$. Condition on all but one nonzero block summand. An odd nonzero function of that block has zero atom at most $`1-2^{1-h}`$, and every nonzero atom has mass at most $`1/2`$ by symmetry. Equality in the activation bound requires zero shift for every fixing, hence all other summands vanish, and support in one antipodal class. Every generating list therefore has mean at least $bj$. At equality there are exactly $j$ nonzero basis elements on each block class, giving the same activities and ranks up to invertible changes within the class. This argument optimizes generators of the indicated space. It does not constrain cheaper realizations in other spaces.

## A cost bound for disjoint free sets

There is a different issue when the free sets are disjoint. Their data images really are independent. The same **kernel** can nevertheless be charged repeatedly. The following inequality measures that loss without testing individual output coordinates separately.

For a row space $U$ in $`\mathbb R^L`$, let $`\lambda(U)`$ be the minimum sum of the $`p_i`$ on a set of pivot columns of $U$. Put $`C_t=\mathbb R^{\{i:p_i\ge t\}}`$. Then

```math
 \lambda(U)=\int_0^1\dim(U\cap C_t)\,dt . \qquad (7)
```

In fact, processing the columns in increasing weight order gives full possible rank on every prefix of columns with $`p_i\lt t`$. Every pivot set needs at least $`\dim(U\cap C_t)`$ other columns, by projecting away $`C_t`$. The greedy set attains these minima simultaneously. Integrate the number at or above each threshold.

Take $H$ to be the span of all odd Fourier rows of $A$ and $K$ to be the span of those of odd degree at least three. Thus $`H\cap\ker\pi=K`$ since the degree-one rows have independent images. For each nonempty $F$ let $`U_F`$ be the span of (1) over **all** frozen words. Fourier inversion in $y$ shows that it consists of the span of the odd rows whose index meets $F$ exactly once. Write $`K_F=U_F\cap K`$, precisely the span from such indices of degree at least three. For any family $`\mathcal P`$ of pairwise disjoint nonempty free sets,

```math
 \sum_{F\in\mathcal P}\frac{j|F|}{a\,2^{|F|}} \le \sum_{F\in\mathcal P}\lambda(U_F) \le \lambda(H)+\sum_{F\in\mathcal P}\lambda(K_F)-\lambda(K), \qquad (8)
```

where $`a=2`$, improved to $`a=1`$ if $`A(-x)=-A(x)`$. Here $`\lambda(H)\le s`$.

For the first inequality, retaining **any** pivot set of $`U_F`$ preserves the rank $`j|F|`$ for each $`E(y)`$. At least this many of those indices must be in the paired union. Take expectations and use $`q_i\le a2^{|F|}p_i`$. In the odd case either half of the pair has the same union by reversing the free signs. For the second inequality, at each threshold the spaces $`\pi(U_F\cap C_t)`$ are independent in $`\pi(H\cap C_t)`$ since they have disjoint data rows. Their dimensions are $`\dim(U_F\cap C_t)-\dim(K_F\cap C_t)`$. Sum and integrate by (7).

For singleton free sets (8) is exact both on the folded example and on the sprint's original sign indicators with equal block sizes. In both cases $`\dim H=bj2^{h-1}`$, $`\dim K=\dim H-mj`$ and $`\dim K_{\{r\}}=j(2^{h-2}-1)`$ by enumerating odd subsets in the block. Every column has probability $`2^{1-h}`$ in the folded table and $`2^{-h}`$ in the original. Substitution gives equality throughout. Equation (1) uses only the odd part. Any constant and even levels in the original table still affect the price through its activity probabilities.

A sufficient estimate for the milestone at $`m=j=u`$ would be $`\sum_r\lambda(K_{\{r\}})-\lambda(K)=O(\sqrt u\,s)`$ on a suitable realization at comparable cost. The matching estimate would use $`O(s\log(2L))`$. Equation (8) alone does not supply either one. As a consistency test, apply (1)–(8) to the [checked full-grid design](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md). The difference of complementary binary decoders is odd, has $`s=O(u^2/\log u)`$ and uses the same stored labels. Therefore (8) actually **requires** $`\sum_r\lambda(K_{\{r\}})-\lambda(K)\ge u^2/2-s`$ in that table. The loss cannot generally be $O(s)$. This argument uses just the reviewed decoder identity and count, including its shared addresses. Dense changes of basis preserve the row-space arguments with the corresponding map $`\pi`$ and changed weights. The small cost estimate for the original scheme need not persist after such a change.

## Coverage and context

* [Fresh.lean](Fresh.lean) proves (2) for arbitrary subspaces, the kernel increment for equal images, and the two-subspace inequality for independent images modulo a kernel used pointwise in (8). For the last result take the old sum and a new summand already intersected with the threshold space, inside their common upper space. The Fourier, sampling, integration and example arguments are by hand. Lean 4.19.0 printed only `propext`, `Classical.choice` and `Quot.sound` for all three.
* [blocks.py](blocks.py) uses exact integer elimination. Three blocks of four signs and two outputs give union 24, singleton rank 12 and full ranks 20, 22, 24. Mixing by the identity plus the all-ones matrix gives union 48 and the same ranks. All 256 ordered pairs of frozen words for two blocks of size three give mean fresh rank 2 out of 4. The program checks (8) on both indicator conventions and their dense mixtures. These are small checks of the proof, with no independent review.
* The [earlier partial capture bound](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sample.md) prices a basis of captured requests. The [expanding list example](https://github.com/amcnamara/research-complexity/blob/9f3669ce76f3295c44b743025d90d49d561f3682/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-rigidity/boundary.md) separates union tests from actual common realization. Here the tables are realized, and the increment test also sees the signed coefficients. Equation (1) is standard restriction calculus. The remaining arguments are author deductions. Priority is open.

From the repository root use

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-restrict
python3 -B "$D/blocks.py"
node graph/github_math.cjs "$D/paired.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Fresh.lean"
)
```
