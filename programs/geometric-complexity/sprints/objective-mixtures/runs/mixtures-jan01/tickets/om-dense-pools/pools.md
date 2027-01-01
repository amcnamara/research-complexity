# One body pays arbitrary weights on an unknown core plus one more mask

DENSE · [faces](../../../../../../OBLIGATIONS.md) · [direct model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` · Author proof.

**Yes, at total cost $`O(D)`$, even with two varying labels.** Put $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`D=n(n+1)/2`$. For $`r\ge2`$ one polytope $Q$ and one nonnegative dictionary work on the union of all rows

```math
 \lambda=\beta\delta_B+\sum_{e\in\binom{[k]\setminus C}2}w_e\delta_{C\cup e},
 \qquad |C|=r-2,\quad |B|=r,\quad
 \beta,w_e\ge0,\quad \beta+\sum_e w_e=1 .                            \qquad (1)
```

Every word and every vertex of $Q$ is included. For a core of size $`r-1`$, move any one core label into every pair. For $`r=1`$ use a point and the $k$ pure rows. Neither the core, the last mask, nor any weight is fixed in the dictionary. Coefficients are real. There is no minimum gap or precision hypothesis.

The key is that at most **four** distinct masks can dominate the laws conditioned on one missing label. When the last mask omits a core label, one such law is exactly that mask. After separating its contribution, the gaps of the remaining label frequencies suffice, including at ties.

## 1. What the lift has to supply

Write $p_i,p_{ij}$ for the single and pair probabilities, with $`p_{ii}=p_i`$. They and the constant one are pure linear readings averaged under the mixture, using respectively $`e_{tv_i},-e_{v_iv_j},-e_t`$ for singles, distinct pairs and the constant. For a word $x$ with modes $s,t$ and bits $`v_i`$, substitution gives

```math
 H_x(A)=f_x\left(\sum_{i\in A}v_i\right),\qquad
 f_x(j)=t(1-s)+(s-t)j+\binom j2=g(j+s+1-t),
 \qquad g(l)=(l-1)(l-2)/2 .
```

This is nonnegative at all nonnegative integer hit counts. The zero word wins everywhere.

We will give a fixed list of at most 259 slots $`(L,T_1,\ldots,T_k)`$, where $`0\le T_i\le L`$. Each entry is a linear combination of the given readings and earlier scalar maxima. Count the total number of alternatives in these maxima. Minima, absolute values and positive parts are allowed by sign changes and maxima. The count will be $`O(k^2)`$.

A slot can be used at a given row if $`T=L b`$ for a bit vector $b$ and $`L\gt0`$. We assign the mass in (1) to used slots. Within a slot the masks must be the support of $b$ with a disjoint set $R$ of at most two more labels. Write $`w_R'`$ for their assigned weights and $`W=\sum_R w_R'`$. The required bound is

```math
                              W\le27L .                             \qquad (2)
```

The assignment can use any representation (1) of the row. Only the fixed slot expressions enter the lift. Sections 4–5 turn this condition into the actual support loss and nonnegative factors, including wrong column predictions.

## 2. Slots for the last mask

If $`C\subseteq B`$, absorb its mass into its pair and use the no-exception case below. Otherwise some label in $C$ is absent from $B$.

For each label $h$ set

```math
 \begin{aligned}
 t_h&=1-p_h,\qquad m_{hi}=p_i-p_{hi},\\[0pt]
 q_h&=\left(t_h-2\sum_i\min(m_{hi},t_h-m_{hi})\right)_+,\qquad
 y_{hi}=\min(q_h,(2m_{hi}-t_h)_+).
 \end{aligned}                                                     \qquad (3)
```

Here $`m_{hi}`$ is the mass containing $i$ while missing $h$. For $`q_h\gt0`$, $`y_h=q_h b_h`$ for the vector of strict majorities on this restricted list. Indeed $`|2m_{hi}-t_h|\ge q_h`$. The union bound on disagreements shows that the mask $`b_h`$ itself has mass greater than $`t_h/2`$ there.

At most four different such masks occur. Besides $B$, a strict majority must be a heaviest pair extension avoiding $h$. Fix a heaviest pair in the whole pool. If $h$ is outside it and outside $C$, that pair remains available. If $h$ is one of its two endpoints, fix a heaviest avoiding pair for that endpoint whenever any are available. An absent core label leaves no pool masks. Ties between different heaviest available pairs cannot give a strict majority for one of them. Zero pool mass poses no problem. In particular for $`h\in C\setminus B`$ and $`\beta\gt0`$, (3) gives exactly $`(\beta,\beta\mathbf1_B)`$.

### Combining repeated copies without a factor of $k$

Suppose a list of at most $k$ entries $`(q_h,y_h)`$ has $`y_h=q_h b_h`$ with at most $m$ different positive-weight bit patterns. There is a fixed list of slots that includes each such pattern at scale at least its largest weight. Start with $`m=4`$. At one level put $`L=\max_h q_h`$. If zero, nothing needs covering. For each $`j=0,\ldots,m-1`$ use the following expressions, with $`c(v)=\min(L,(mv-jL)_+)`$.

```math
 R_h=c(q_h)+\sum_{i=1}^k 2^{i-1}c(y_{hi}),\qquad
 T_i=\max_h(R_h+c(y_{hi}))-\max_h R_h .                              \qquad (4)
```

Always $`0\le T_i\le L`$. At least one interval $`(jL/m,(j+1)L/m)`$ contains no maximum weight of a pattern. There are at most $`m-1`$ such maxima below $L$. For this choice each pattern surviving the clipping has a copy clipped to full weight $L$. Both maxima in (4) can be taken on full copies since every coefficient is nonnegative. Their different pattern scores $`R_h`$ are separated by at least $L$. Thus $T$ is exactly $L$ times the highest scoring pattern, even if a runner-up ties after adding a bit.

Include this slot for every $j$. For each branch continue on

```math
 q'_h=\max_i\{\min(y_{hi},L-T_i),\ \min(q_h-y_{hi},T_i)\},\qquad
 y'_{hi}=\min(q'_h,y_{hi}) .
```

On a successful branch this removes every copy of the chosen pattern and retains every other entry unchanged. Repeat with $`m-1`$, ending after $`m=1`$. Only existence of one successful path matters. Even unused branches have nonnegative $`q'_h\le q_h`$ and bounded slot entries. The tree has $`4+12+24+24=64`$ slots, each level using $`O(k^2)`$ alternatives per branch. No comparison requires a lower bound on the separation of the weights.

## 3. Three gaps pay the pair distribution

Use every slot from section 2 also as a possible last-mask slot. Include a zero slot for the no-exception case. For each of these 65 possibilities put

```math
 \widehat\beta=\min\left(L,\min_i(1-p_i+T_i)\right),\qquad
 a=1-\widehat\beta,\qquad
 u_i=\min\left(a,(p_i-\min(T_i,\widehat\beta))_+\right).
                                                                    \qquad (5)
```

When the last mask is needed, choose a successful slot $`T=L\mathbf1_B`$ with $`L\ge\beta`$. For $`i\notin B`$ the probability $`p_i`$ is at most $`1-\beta`$, with equality for a missing core label. For $`i\in B`$ the addition of $L$ suffices. Thus $`\widehat\beta=\beta`$ exactly. Assign that mask to the chosen slot with $`R=\varnothing`$. If it was absorbed or had zero weight use the zero slot in (5). In either case $u$ is now the vector of true pool marginals, of total mask mass $a$. No identification of a core from the original marginals was assumed.

Let $`M_1\ge\cdots\ge M_k`$ be the decreasing rearrangement of $u$, with $`M_0=a`$. It uses at most $`\binom k2`$ comparisons, each a minimum and maximum, by successive insertion. Put $`c=r-2`$. For $`j=0,1,2`$ include the slot

```math
 \gamma_j=M_{c+j}-M_{c+j+1},\qquad
 L_j=\gamma_j,\qquad T_{ji}=\min(\gamma_j,(u_i-M_{c+j+1})_+).
                                                                    \qquad (6)
```

Order the labels outside $C$ as $`i_1,i_2,\ldots`$ by decreasing pool marginal. The core can be placed first among equal entries at $a$. At a positive gap, (6) represents exactly $`C\cup\{i_1,\ldots,i_j\}`$. No tail with a tied frequency is split.

Group each pair $e$ by the longest prefix of the ordered outsiders that it contains, of length $`l=0,1,2`$. For $`l\lt2`$ the total weight of the group is at most the mass missing $`i_{l+1}`$, namely $`a-M_{c+l+1}=\sum_{j=0}^l\gamma_j`$. For $`l=2`$ it is at most $`a\le3(a-M_{c+3})`$ since all outside marginals sum to $2a$. Assign each positive group to a largest gap with $`j\le l`$. It has weight at most $`9\gamma_j`$. The mask then has at most two remaining labels, disjoint from the represented prefix. Even if all groups use one slot, (2) follows. This includes a pool of mass zero and labels that are mandatory despite being outside $C$.

## 4. One bounded lift, with all projected vertices

Use the [triangular mass equations](../om-descent/profiles.md#3-one-lifted-body-pays-for-all-the-tests) at `82679b11ed95c501163d89990f42e3d558935f40`. Express the preceding scalar maxima in dependency order as

```math
 F_j=\max_h\left(u_\lambda(q_{jh})+\sum_{i\lt j}c_{jhi}F_i\right).
```

Substitution of linear combinations gives this form using the direct readings in section 1. For each of the $`64+3\cdot65`$ slots and each label append a terminal maximum with alternatives $`L-T_i,T_i`$, indexed by $`0,1`$. No terminal feeds another expression. Let $P$ count **all** alternatives, including terminals. Then $`P=O(k^2)`$.

At terminals put $`B_i=U_i=K=27(k+2)`$. At other positions define backwards $`S_i=\sum_{j\gt i}U_j\max_h|c_{jhi}|`$, $`B_i=1+S_i`$, $`U_i=1+2S_i`$. The lift has just $P$ inequalities and free equations, with image $Q$ given by

```math
 z_{ih}\ge0,\qquad
 \sum_h z_{ih}=B_i+\sum_{j\gt i,h}c_{jhi}z_{jh},\qquad
 q(z)=\sum_{i,h}z_{ih}q_{ih}.                                      \qquad (7)
```

Backward induction puts each total between one and $`U_i`$. The lift is nonempty and bounded. Set $`D_{jh}=F_j-u_\lambda(q_{jh})-\sum_{i\lt j}c_{jhi}F_i`$. These numbers are nonnegative. The equations give

```math
 \sum_{j,h}z_{jh}D_{jh}=\sum_i B_i F_i-u_\lambda(q(z)).
```

Putting every prescribed total on a maximizing alternative, starting at the end, attains zero. Hence this is the actual support loss, including at ties. Fix **any** preimage for each projected vertex. At a terminal its two fractions $`z_{i0}/K,z_{i1}/K`$ specify a distribution on predicted bits. Take the product over the terminals to interpolate the column formulas below. These weights are fixed per column, independent of the mixture. The terminal contributions above are linear in the fractions, so no feasibility of the rounded predictions in a fiber is needed. This covers every new projected vertex and every losing column.

## 5. Paying the whole table

Consider a used slot and one such list of predicted bits $y$. Write $`e_j=|b_j-y_j|`$, $`\Delta_j=b_j-y_j`$, $`\Delta_{jl}=b_jb_l-y_jy_l`$. The terminal contribution for this list is $`KL\sum_j e_j`$. For the assigned weights put

```math
 d_i=\sum_{R\ni i}w'_R,\qquad
 \ell_R=\sum_{i\in R}v_i,\qquad
 P_x(y,R)=f_x\left(\sum_j y_jv_j+\ell_R\right).
```

This column function is nonnegative even when a predicted bit duplicates a remaining label. For the true mask $`P_x(b,R)`$ is its actual loss. Expansion of $f_x$ gives

```math
 \begin{aligned}
 &\sum_R w'_R P_x(b,R)+\left(kW+\sum_i d_i\right)\sum_j e_j\\[0pt]
 &=\sum_R w'_R P_x(y,R)\\[0pt]
 &\quad+W\sum_j\big(e_j+(s-t)v_j\Delta_j\big)\\[0pt]
 &\quad+W\sum_{j\lt l}\big(e_j+e_l+v_jv_l\Delta_{jl}\big)\\[0pt]
 &\quad+\sum_{i,j} d_i\big(e_j+v_iv_j\Delta_j\big).                   \qquad (8)
 \end{aligned}
```

In fact adding $`\ell_R`$ to both hit counts changes the difference of the two losses by $`\ell_R\sum_j v_j\Delta_j`$. Thus only the **single** incidences $`d_i`$ are needed for the last correction. All brackets are nonnegative since $`|\Delta_{jl}|\le e_j+e_l`$. Also $`\sum_i d_i\le2W`$, so (2) ensures $`kW+\sum_i d_i\le KL`$.

Use the following fixed column functions per slot.

* The $`1+k+\binom k2`$ functions $`P_x(y,R)`$ for remaining sets of size at most two.
* Two versions per single bracket, four per pair bracket and two per ordered pair in the last sum, one for each relevant value of the **true** bits in that bracket. This uses $`2k+4\binom k2+2k^2`$ factors with column values indexed by the word and predicted list. In a row, give the matching version the displayed coefficient and the other versions zero.

Use zero coefficients for these functions in unused slots. Keep all $P$ terms of (7) with their slack coefficients, except at used terminals. There the wrong alternative has coefficient $L$. Reduce it by $`(kW+\sum_i d_i)/K`$, leaving the right alternative at zero. This pays exactly the terminal amount left over after (8). Interpolate as in section 4. Summing now gives the complete joint entry. In particular the width is at most

```math
        P+259\left(1+3k+5\binom k2+2k^2\right).
```

All choices of the core, last mask, conditional masses, tied orders, successful branches and optimal alternatives are free to vary with the row. None changes the lift or its column vectors.

## Boundaries and comparisons

* The same-support weight changes in [DENSE](../om-dense/repair.md#a-small-weight-change-restores-a-common-negative-optimizer) at `9e50589c39af2a7ebf3a599c8d320eb132e7b60e` are covered, as are all changes of those weights and of the last mask. The earlier six frequencies need not distinguish anything here. Even when a core label and an outside label have identical original marginals, (3) uses joint probabilities. If both are certain after subtraction, the zero gap between them carries no charge.
* [Private labels](../om-descent/private-labels.md) at `abb900ed47f5547cba61e619585c1980a80d116f` allows arbitrary supports with the stated private labels on a grid. Neither premise holds in general here. [Bounded patterns](../om-descent/profiles.md) and [bounded moment rank](../om-glue/patterns.md) use other restrictions. The number of membership patterns and the moment rank can both grow linearly here, already by using all single extensions. Equation (8) extends the [earlier bit correction](../om-dense/segments.md#one-set-of-factors-including-inconsistent-columns) at `ba570853c34418fbcf763174913c108e2cc76a42`. [Minimum rows](../../reports/2027-01-01-minimum-rows.md) at `6050b72e139ad5ed39761d60174f63620822a4f7` instead fixes the row functions and support. Equation (7) specifies the physical lift and supplies columns afresh for its entire image.
* Two varying labels break the simple count by a single remaining index, but leave the cost quadratic by (8). The direct list of predicted losses would have cubic size for three arbitrary remaining labels. That is a limitation of the displayed list. There is no lower bound here after redesign.
* As in the [direct comparison](../om-dense/directions.md#scope-and-earlier-results), $`B(n)\le V(C_n)`$ follows by fixing preimages of sums and using supporting multipliers, valid also with unbounded fibers and free equations. No lower bound on $B$ is inherited. For one specified [padded order](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices), both reading images comprise layer quadratics by the prescribed extension and differences of second-part words. A linear section transports $Q$ and fixed interpolation transports columns. The reverse comparison costs one extra factor for the first-part losses. This says nothing about several orders at once. The [interval control](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md) changes the target to test width. Here the zero winner and the target words are unchanged. There is no assumption on hidden width or permissible signed corrections, and no verdict for the full simplex or the unrestricted pair price.
