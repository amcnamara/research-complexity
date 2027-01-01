# Grid mixtures in which every mask has a private label

**DESCENT · [Faces](../../../../../../OBLIGATIONS.md) · [Direct family](../../../../MODEL.md) only.** Fix a positive integer $N$. Use every mixture of the masks of size $r$ with counts $`N\lambda_A`$ integral, in which each supported mask contains a label lying in **no other** supported mask. A label with that property is private to the mask. No label or group of labels is designated in advance. The fixed target winner is the zero word.

There is one negative polytope and one joint nonnegative factorization on this whole family with

```math
\mathrm{xc}(Q)+b=O\big(k^2\log_2(N+1)\big),\qquad k=3r . \qquad (1)
```

All words and all vertices are included. The price is $`O(D\log D)`$ for polynomial $N$. The support can be linear in $k$ and the number of different membership patterns can be linear too. In particular, **every** array in the [binary comparison](binary.md) at `3146f021e9bf2c1244c48dad8dbe1745f98e5361` has the item labels as private labels. At $`N=m`$ this includes all its uniform anchors. At arbitrary fixed $N$ this includes the whole corresponding grid on every one of those simplices at once. It does not include their arbitrary further restrictions.

Here is the issue with the count. Keeping a separate true pair probability for every mask would cost cubic width when there are linearly many masks. Instead one part of a column claims the aggregate counts and another claims the private-label data. If they disagree, a **single** quadratic evaluation supplies the missing constant, using terms supported on bit mismatches. The correction has either sign. An actual loss in the negative lift pays for the signs. This is an exact argument over the reals with no bound on magnitudes.

## The two sets of entries on a row

For one row write $`n_i=N\Pr(i\in A)`$, $`n_{ij}=N\Pr(i,j\in A)`$, $`n_{ii}=n_i`$. These counts and the constant are linear readings on this price family by the $`tv_i`$, $`v_i v_j`$ and $t$ coordinates, with the signs of the model. Use the symmetric matrix $P$ indexed by $`0,\ldots,k`$ with

```math
P_{00}=N,\quad P_{0i}=P_{i0}=P_{ii}=n_i,\quad P_{ij}=n_{ij}\quad(i,j\ne0).
```

The first set of bits consists of the counts on and above the diagonal with indices starting at one, in $`L=\lceil\log_2(N+1)\rceil`$ bits per count. Even on arbitrary bit lists always use the stated convention for index zero.

The second part has one position per possible private label. Within a mask use its least private label. The following scalar identities hold on the family, with all indices from one to $k$,

```math
\begin{aligned} q_i&=\max\left(0,\min(1,n_i)-\max_j\min(n_{ij},n_i-n_{ij})\right),\\[0pt] s_i&=\max\left(0,q_i-\sum_{j\lt i}\min(q_j,n_{ij})\right),\\[0pt] w_i&=\min(n_i,Ns_i),\qquad a_{ij}=\min(s_i,n_{ij}). \end{aligned} \qquad (2)
```

In fact $`q_i=1`$ exactly for a private label. At a present label, all the inner minima vanish exactly when every mask containing it has the same membership list. Otherwise some minimum is at least one by integrality. Thus for a private label the sum in the second line counts its earlier private companions. The bit $`s_i`$ selects precisely the least one in each supported mask. For that label, $`w_i`$ is its mask count and $`a_{ij}`$ the membership bit of $j$ there. Else both are zero. Include the $L$ bits of each $`w_i`$ and the bits $`a_{ij}`$ in the second part. Write $`a_i=(1,a_{i1},\ldots,a_{ik})^\top`$. Thus on the true bit list $`\alpha`$,

```math
P(\alpha)=\sum_i w_i(\alpha) a_i(\alpha)a_i(\alpha)^\top.                  \qquad (3)
```

All bits in both parts together number $`p=O(k^2 L)`$. To see that the bit values themselves require only this order of scalar maxima in addition to linear expressions, start at each count $z$ and use places $`d=2^{L-1},\ldots,1`$ in descending powers of two. At a place use $`\min(1,\max(0,z-d+1))`$ and replace $z$ by $z$ minus $d$ times this bit. The residual is an integer between zero and $`d-1`$. Maxima over $k$ arguments in (2) count $k$ alternatives, and minima use negated maxima. Counting alternatives over the list still gives $`O(k^2 L)`$. All of this concerns the linear readings of these specific mixtures.

## A polytope whose deficit contains every mismatch

Use the list of scalar maxima for (2) and the digits. For each of the $p$ bits append one separate terminal with two alternatives $`1-\alpha_l,\alpha_l`$, labeled zero and one respectively. Give it fixed mass $`K\gt0`$, chosen below. We recall the [triangular mass equations (5)–(7)](profiles.md#3-one-lifted-body-pays-for-all-the-tests) at `82679b11ed95c501163d89990f42e3d558935f40` to make the geometry precise.

Write the terms in their order as $`W_j=\max_h (u_\lambda(q_{jh})+\sum_{i\lt j}c_{jhi}W_i)`$, substituting linear combinations until earlier maxima are encountered. The vectors $`q_{jh}`$ are fixed by the displayed price coordinates. Constants use $`-u_\lambda(e_t)=1`$. At terminals put $`B_i=U_i=K`$. Else, working backwards, set

```math
S_i=\sum_{j\gt i}U_j\max_h|c_{jhi}|,\qquad B_i=1+S_i,\qquad U_i=1+2S_i.
```

Use the lift and output

```math
z_{ih}\ge0,\qquad \sum_h z_{ih}=B_i+\sum_{j\gt i,h}c_{jhi}z_{jh},\qquad q(z)=\sum_{i,h} z_{ih}q_{ih}.
```

Let $Q$ be this image. The total at each nonterminal lies in $`[1,U_i]`$ by backward induction. All totals are positive and bounded. Every image vertex has a lift vertex over it. There each terminal uses exactly one alternative, since a positive split could be perturbed both ways and earlier masses adjusted keeping their fractions fixed, averaging back to the original lift point. Fix such a preimage for each vertex once, giving a bit list $`\beta`$ of terminal choices.

Set $`D_{jh}=W_j-u_\lambda(q_{jh})-\sum_{i\lt j}c_{jhi}W_i`$. The mass equations telescope to $`\sum z_{jh}D_{jh}=\sum B_j W_j-u_\lambda(q(z))`$. The left side is nonnegative and zero is attained by placing every prescribed mass on an attaining alternative, starting at the end. This proves the actual support identity. A terminal pays $K$ exactly on a wrong bit. For the whole column we get

```math
T_\lambda(q)=\sum_{j\ \mathrm{nonterminal},h}z_{jh}D_{jh}+K\sum_{l=1}^p |\alpha_l-\beta_l|.   \qquad (4)
```

The first sum has one nonnegative factor per nonterminal alternative. This argument includes arbitrary ties elsewhere, zero weights and choices of losing columns. It does not assume that a bit list at a vertex is a possible row.

## Correcting even inconsistent columns

For a word $x$ with modes $`s,t`$ and bits $`v_j`$ put

```math
H_x(P)=t(1-s)P_{00}+(s-t)\sum_i v_i P_{ii}+\sum_{i\lt j}v_i v_j P_{ij}.
```

Thus $`H_x(P(\alpha))/N`$ is the actual target deficit. Write $`H_x(\gamma)`$ also for this **unscaled** form evaluated on either list $`\gamma`$. It is affine in the count bits, with fixed word-dependent coefficients $`h_l(x)`$, zero on the second part. If (3) holds for a column list $`\beta`$, its $`H_x(\beta)`$ is nonnegative. Indeed each $`a_i(\beta)`$ starts with one and supplies a binary membership list, whose loss is $`g(s+1-t+\sum_j v_j a_{ij}(\beta))\ge0`$ at any cardinality. The weights are nonnegative.

Choose once $`u\in\mathbb R^{k+1}`$ such that

```math
R(\gamma)=u^\top P(\gamma)u-\sum_i w_i(\gamma)\big(u^\top a_i(\gamma)\big)^2
```

vanishes exactly when (3) holds, on **every** bit list. This is possible since a nonzero symmetric matrix defines a nonzero quadratic polynomial and only finitely many matrices occur. Equivalently choose $`u_j=B^{2^j}`$ with an integer $B$ larger than one plus twice the maximum absolute entry of all the matrix differences. Distinct unordered pairs including diagonals have distinct sums of those powers of two. A leading term then dominates the rest. No precision cost is imposed. On every true list $`R(\alpha)=0`$.

Write $`A_i=u^\top a_i(\alpha)`$ and $`C_i=u^\top a_i(\beta)`$. The difference expands as

```math
\begin{aligned} -R(\beta) &= u^\top(P(\alpha)-P(\beta))u\\[0pt] &\quad-\sum_i (w_i(\alpha)-w_i(\beta))C_i^2\\[0pt] &\quad-\sum_{i,j\ge1} (a_{ij}(\alpha)-a_{ij}(\beta))u_j w_i(\alpha)(A_i+C_i)\\[0pt] &=\sum_l(\alpha_l-\beta_l)c_l(\alpha,\beta). \end{aligned} \qquad (5)
```

In the last line expand the binary counts by their place values. For each bit $l$, $`c_l`$ is affine in at most **two fixed row functions**, with coefficients depending only on the column. For count bits and weight bits it is constant on the rows. For a membership bit at $i$ the functions are $`w_i(\alpha)`$ and $`w_i(\alpha)A_i`$. Sharing these functions across the different words is the reason for using just one $u$.

Let $`m_x(\beta)=\min(H_x(\beta),0)`$ and $`\eta=m_x(\beta)/R(\beta)`$ when $`R(\beta)\ne0`$, zero otherwise. In the latter case $`m_x(\beta)=0`$. By (5) the desired remaining amount is

```math
\begin{aligned} \frac{H_x(\alpha)}{N}+K\sum_l|\alpha_l-\beta_l| &=\frac{\max(H_x(\beta),0)}{N}\\[0pt] &\quad+\sum_l\left(K|\alpha_l-\beta_l|+\frac{\alpha_l-\beta_l}{N}(h_l(x)-\eta c_l(\alpha,\beta))\right). \end{aligned} \qquad (6)
```

For each bit, normalize its at most two row functions to $`[0,1]`$ by fixed affine rescalings, taking constants into the intercept. For each possible column and wrong-bit sign, the bracket on a mismatch is $K$ plus an affine function of these normalized values. Take $K$ to be one plus the maximum absolute value of the affine parts at all corners of their unit squares over all signs, words, bit lists and positions. This choice is finite **before** fixing the lift, since no coefficient in (5) or the correction depends on $K$ or a preimage. So each of the four corner values of the whole bracket on a mismatch is nonnegative.

For each bit and each true value, use the four bilinear interpolation weights of its row functions on the unit square, switched off unless that bit has that true value. The column values are the four nonnegative corner values with that sign, switched off unless its bit is the opposite one. They give the entire bracket, including zero for agreement. Constant and one-function cases use dummy row functions. This takes at most $`8p`$ factors in total. The first term on the right of (6) takes one further column function. Together with the nonterminal terms in (4) the width is $`O(k^2 L)`$ on all columns, and the lift uses that many inequalities. This proves (1).

## Which descent tests remain

The [bounded-pattern control](profiles.md) treats arbitrarily disparate real weights, with exponential dependence on the number of label patterns in a row. Here the grid and the private labels permit linearly many patterns. For example the uniform binary arrays have $m$ distinct singleton item patterns. In this new control the initial array mixture alone, even if all the other arrays are also tested, need not yield any large charge. The [binary lower bound](binary.md) uses additional generic averages on the **whole** list of tight masks and perturbations to every padded subset. Their weights are unrestricted and private labels may disappear. For instance the three size-two masks on three labels have none.

A direct extension of (5) would need a short second description with nonnegative word loss and a cheap discrepancy identity on every other mixture. This proof supplies neither a continuum estimate nor an extension to arbitrary prices. In particular there is no claim of a small joint factorization on the full simplex. The present upper bound uses only the given common-winner family, with no assumptions on computation. The [independent check of the triangular geometry](../om-check-patterns/review.md) at `ed91402ecaccf0d4e955e51fd655cd6822818b95` concerns a different family of tests. The new argument awaits review.
