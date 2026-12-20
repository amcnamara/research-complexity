# Fixed extra TV still leaves the number of shared branches unbounded

**VALUE · j20-value · 20 December 2026 · seat 3.** Starting at `e27decdfb`. For some fixed $`\delta\in(0,1/10)`$ and every $k$ there are finite experiments with constant baseline and decoder-only observations such that **at the original operational price for TV $`2/5`$, a lottery of at most $k$ branches cannot attain TV $`2/5+\delta`$**, even with arbitrarily small further rate and TV slacks.

Use [announced pairs (1)](../information-dec20/i20-value-subsets.md) at `028c60768`, [checked](../information-dec20/i20-check-subsets.md) at `445f7a961`. Alice sees an arbitrary state word. She sends one fixed-length advance message. Bob alone sees independent observation rows. On any two distinct announced positions he must approximate the product of their two alternative rows, returning a constant elsewhere. Test worst word and pair, marginal TV after randomization, with unlimited independent shared bits and private coins. Logs are binary. No success flag, feedback, sequential consistency or joint accuracy with observations is requested.

At each full-support prior the formula permits a shared lottery independent of the states. In every branch Alice's one-site channel $U$ from state $X$ is independent of observation $Y$ conditional on $X$. It pays $`I(X;U\mid Y)`$ in that branch. The pair decoder can be any stochastic rule on two independently sampled records $`(U,Y)`$ in the common branch. Test the mixed answer law at every state pair. The least cap with arbitrarily small slacks at every prior is the operational price. We restrict only the number of branches in this criterion, with full redesign of all channels and decoders.

[`4148b2148`](../information-dec20/i20-value-relative.md) treated fixed fractional price slack at unchanged TV. [`4e8cb61a1`](j20-value-recommendations.md) compresses paired recommendations at fixed extra TV if each output identifies a short list of recommendations. Here an observation allows one of several projections of a common index. The identity projection forces the index to exist in an arbitrary low-cost design. The other projections each omit much of it. Thus the bound for disclosed tags does not apply. Both report support and observation capacity can grow, outside [`5a91e0659`](../information-dec20/i20-value-slack-lists.md).

## Order of quantifiers

Use integers $`D\to\infty`$ and put

```math
\epsilon=D^{-10},\qquad \delta_D=\epsilon^2/D .
```

Suppose on an unbounded sequence of such $D$ that some finite $`k=k(D)\ge1`$ suffices universally with extra TV $`\delta_D`$. We will choose a finite example after $D,k$ and contradict this for large $D$. Thus each sufficiently large **fixed** $D$ gives a fixed extra tolerance for which no uniform bound works. The proof does not claim a practical value of the tolerance. All limits below are along the supposed sequence. Estimates tending to zero must hold even for very fast growth of $k$.

## Finite index with several projections

Take a complete rooted binary tree with $n$ vertices, large enough that $`n\ge D k`$. Color its edges with three colors so each color is a matching, by using two colors different from the parent edge at each vertex. Let $`Z=(Z_v)`$ have independent standard normal coordinates on the vertices. For each edge $`e=(u,v)`$ directed away from the root set

```math
A_e(Z)=(Z_u+Z_v)/\sqrt2,\qquad B_e(Z)=(Z_u-Z_v)/\sqrt2 .
```

For fixed color $j$ all the sums and differences in that matching are independent standard normals. Quantize each by the same finite partition of the line with conditional-mean reconstruction of root mean square error at most $`1/n`$. Such a partition follows by truncating the tails in second moment and meshing the remaining interval.

The finite index $`\theta`$ consists of the root sign and all quantized results. Write $`\Omega`$ for its positive-probability range, $`\pi`$ for its law and define projections

- $`f_I`$ is the identity on $`\Omega`$ and $`f_R`$ is the root sign.
- For $`j=1,2,3`$, $`f_j`$ gives the vector of quantized sums of color $j$, and $`f_{-j}`$ the vector of quantized differences.

Use $`\pi_i`$ for each projected law. In particular $`(f_j,f_{-j})`$ has law $`\pi_j\otimes\pi_{-j}`$ under a single index. The normals define a finite table and will also facilitate the proof. All experiment alphabets are finite.

## Observation and target

There are observation types $`\mathcal I=\{B,I,R,\pm1,\pm2,\pm3\}`$. Type $B$ is a plain report. Add a target-only type $F$. Let $`q_i`$ be observation probabilities, and $`a_i`$ target probabilities. For a number $`b\in[.77,.78]`$ to be chosen, set

```math
\begin{array}{c|c|c}
i & q_i & a_i\\[0pt]\hline
\pm1,\pm2,\pm3 & \epsilon D^{-i} & q_i\,100^i\\[0pt]
R & \epsilon & .74\epsilon\\[0pt]
I & \epsilon^{3/2} & q_I/b\\[0pt]
B & 1-\sum_{i\ne B,F} q_i & b q_B\\[0pt]
F & 0 & 1-\sum_{i\ne F}a_i
\end{array}
```

All entries other than the prescribed zero are positive for large $D$. Define the total overlap available from matching observation and report types by

```math
H(b)=\sum_{i,j\in\mathcal I}\min(q_i q_j,a_i a_j).
```

Choose $b$ so that

```math
H(b)=3/5+\epsilon^2/\sqrt D. \qquad (1)
```

Indeed $H$ is continuous and tends uniformly to $`b^2`$ on this interval. The extra amount in (1) accommodates a few unused cells in the upper bound.

Take an integer string length $`L=D`$, an anchor length $`K=D^{30}`$ and number of blocks $`N=D^4`$. A state $X$ consists of all the following fields, with every combination allowed.

- A list $`W=(W_\theta)_{\theta\in\Omega}`$ of $L$-bit strings.
- For each block $`s\in[N]`$, a table $`T_s`$ containing one $K$-bit anchor $`H_{i,s}`$ for each type including $F$, and one $L$-bit field $`V_{i,s,z}`$ per type $`i\in\mathcal I\setminus\{B\}`$ and label $`z\in f_i(\Omega)`$.

The observation independently chooses type $i$ with law $q$ and block $s$ uniformly. It gives $`i,s,H_{i,s}`$ and, except at $B$, the entire array

```math
\left(W_\theta\oplus V_{i,s,f_i(\theta)}\right)_{\theta\in\Omega}. \qquad (2)
```

Here $`\oplus`$ is coordinatewise binary addition. The target alternative independently chooses type with law $a$ and block uniformly. It reports $`i,s,H_{i,s}`$, and except at $B,F$ also a label $z$ and the correct $`V_{i,s,z}`$. Its label law is $`\pi_i`$ except at $R$, where the **unconditional** masses of the two signs are $`.64\epsilon,.10\epsilon`$.

## An attainable cap at every prior

With probability $`.64`$ share one index of law $`\pi`$, otherwise choose independent indices of law $`\pi`$ at the two sites. This is a finite lottery with one branch per shared index and one additional branch. A site record includes its index and the corresponding $`W_\theta`$, which costs at most $L$ bits of conditional information since the index is independent of the state and observation. Use the observed type, block and anchor and, where required, recover the correct projected label's field via (2).

For each state pair the only overlap calculation left is on types and labels. Every name is correct and the blocks have the prescribed independent law. For both index choices mixed together, the following cells attain their entire contribution to $H$.

- Every pair with $B$ does so. Against $R$ use $`.64 b\lt1/2`$ and $`.10 b\lt1/2`$. Against $I$ the two type masses are equal.
- On $`R,R`$ the normalized sign law in order $`++,+-,-+,--`$ is $`(.41,.09,.09,.41)`$. It covers the full target after multiplying by $`\epsilon^2`$, since the target coefficients are $`.4096,.064,.064,.01`$.
- Signed integer pairs summing to zero have exactly independent projected labels by the matching construction. On signed integers with negative sum, the target mass is at most $`.01`$ times supply with the same product label law as in the independent part of weight $`.36`$.
- Against $R$ a negative integer again has the full target covered by the independent part, since $`.64/100\lt .36/2`$. A positive integer has the entire supply covered by the target, since $`.10\cdot100\gt1`$ and each sign's joint mass at an integer label is bounded by that label's marginal.

The remaining signed pairs with positive sum have combined supply $`O(\epsilon^2/D)`$. Pairs touching $I$ without $B$ have total supply $`O(\epsilon^{3/2}\epsilon D^3+\epsilon^3)=o(\epsilon^2/\sqrt D)`$. Even dropping all these cells leaves overlap at least $`3/5`$ by (1). This is an upper bound on the original price, independent of any prior.

## Every near-cap design reveals one index

Use the full-support prior of independent uniform binary fields. Suppose at most $k$ branches achieve cap $`L+1`$ and TV at most $`2/5+2\delta_D`$. This is enough slack for the supposed universal bound. All conclusions here include arbitrary joint decoders. For analysis feed two independent states to the common lottery. Write information quantities within a branch unless averaging is indicated.

### No useful change of type or block

The probability that a site correctly names an anchor at a different type or block is at most $`(L+2)/K`$. Indeed resample that site's $U$ from its conditional law given $Y$, at divergence cost at most $`L+1`$. Under resampling every unobserved anchor is independent uniform given the records and decoder coins, since (2) contains no other anchor. Even an adaptively selected different anchor is guessed with probability at most $`2^{-K}`$. Binary data processing gives the claim, using $`D_{\rm Ber}(a\Vert b)\ge a\log(1/b)-1`$. This is the [selected-field bound](../information-dec20/i20-check-branches.md) from `92b80dc81`.

Take the common submeasure of actual and target laws in each state pair by entrywise minima. Lift it by thinning actual draws conditional on the inputs and reported letters. Drop all cases with any change of type or block. All remaining mass has correct anchors and reported fields, as it is dominated by the target. Averaged over inputs and coins the loss is at most $`2(L+2)/K=o(\epsilon^2)`$. Denote the retained mass in type pair $`i,j`$ by $`m_{ij}`$. It is at most both $`q_iq_j`$ and $`a_i a_j`$. Therefore

```math
\sum_{i,j\in\mathcal I}\big(\min(q_iq_j,a_i a_j)-m_{ij}\big)
\le H(b)-3/5+2\delta_D+2(L+2)/K=o(\epsilon^2). \qquad (3)
```

The thinning uses the states only for analysis. In particular no conditional validity requirement was added to the task.

### Fresh table calculation

Write $`T=(T_1,\ldots,T_N)`$. The following uniform estimates separate the record from the selected block, as in [the earlier test of observable correctness](../information-dec20/i20-value-slack-mark.md) at `261fef64e`. Put $`J_*=I(X;U)`$. Independence of the tables conditional on $W$ gives

```math
N^{-1}\sum_s I(T_s;U\mid W)\le J_*/N .
```

Given type and block, $Y$ uses just $W$ and the indicated table. For $B$ and $I$ it is independent of $W$, since the identity uses a different independent uniform field for each entry of (2). Consequently for those types $`I(Y;U\mid i,s)\le I(T_s;U\mid W)`$, by adding $W$ to the record. For other types the upper bound increases by at most $`I(W;U)`$ by adding $W$ to the observation instead. Type and block were drawn independently of $`(W,T,U)`$. The conditional information cap hence gives

```math
(q_B+q_I-1/N)J_*\le J_*-I(Y;U)\le L+1,\qquad
J_*\le L+o(L). \qquad (4)
```

At any prescribed type, including a rare one, replacing the selected table by a fresh independent copy while retaining $`(U,W,s)`$ costs at most $`\sqrt{(\ln 2)J_*/(2N)}=o(1)`$ in TV by Pinsker. This comparison keeps the observed array and all correctness checks at that block by recomputing both from the replacement. It applies independently on both sites. It will only be used **after** normalizing (3) by the relevant type mass.

### The identity observation

Since $`q_I q_B=a_I a_B`$ and $`\epsilon^2/(q_I q_B)=o(1)`$, (3) on $`I,B`$ shows that conditional on these observation types the first site correctly supplies a label and field at the observed block with probability $`1-o(1)`$. Under fresh tables the same holds. Giving a correct field at label $`\theta`$ there is equivalent to guessing $`W_\theta`$ by (2). At the identity type the fresh observation is independent of $`(U,W)`$. The other site's record gives no additional information in the branch.

For each $U$ choose a deterministic pair $`J(U),w(U)`$ maximizing the posterior chance of $`W_{J(U)}=w(U)`$, with fixed tie breaking, allowing dependence on the branch. Let $E$ indicate that equality. By the previous paragraph

```math
\Pr(E=1)=1-o(1) \qquad\text{averaged over branches}. \qquad (5)
```

### Why the selected index constrains every projection

We now show that any correct output at any fixed nonplain observation type must use the projected label $`f_i(J(U))`$ except with probability $`o(1)`$ in the experiment conditional on that pair of types. The claim concerns the probability of being **both** correct at the observed block and different in label. No conditioning on successful thinning is involved.

Use fresh tables. Compare the true joint law on $`U,E,W`$ to the following reference. Keep $`U,E`$ unchanged. If $`E=1`$, set the selected string to $`w(U)`$ and draw all others independently uniformly. If $`E=0`$, draw the entire list independently uniformly. The divergence to this reference in a branch is exactly

```math
|\Omega|L-L\Pr(E=1)-H(W\mid U,E)
= I(W;U)+H(E\mid U)-L\Pr(E=1).
```

This follows because $E$ is determined by $`U,W`$. By (4) and (5) the branch average is $`o(L)`$. Extend by the same fresh tables and observation rules, keeping the other site unchanged given the branch.

Under the reference, given $`U,E`$, every label other than $`f_i(J(U))`$ has a uniform field even after seeing (2). In that label's entire group every $`W_\theta`$ is independent uniform. Conditional on its field the corresponding array entries are independent uniform, with no entry used by another group. The second record and decoder coins cannot break this property. Thus a decoder-selected different label with correct field has probability at most $`2^{-L}`$ in the reference. Applying the binary divergence bound including the branch, then restoring the real tables, proves the claim. This proof handles arbitrarily many labels with no union bound.

## The necessary coupling

Let $M$ be the law of the two selected indices under the independent inputs and shared lottery. It does not depend on the prescribed pair of observation types. It is symmetric and a mixture of at most $k$ products of a probability vector with itself. With $`M_1`$ its marginal, (3) and the preceding extraction imply

```math
\begin{aligned}
\mathrm{TV}(M_1,\pi)&=o(1),\\[0pt]
\mathrm{TV}((f_j,f_{-j})_* M,\pi_j\otimes\pi_{-j})&=o(1)\quad(1\le j\le3),\\[0pt]
M(f_R=+,f_R'=+)&\ge .4096-o(1).
\end{aligned} \qquad (6)
```

Here the two functions act at the respective sites. For the first line use $`I,B`$ and for the second use $`j,-j`$ where both available and target cell masses are $`\epsilon^2`$. In each case normalize the retained submeasure by the available mass, then drop the $`o(1)`$ fraction of draws violating the projected labels. This is a common submeasure of the two distributions with mass $`1-o(1)`$. For the last line use $`R,R`$ whose entire target mass is covered up to $`o(\epsilon^2)`$ by (3), including the two-plus cell. Its mass divided by $`q_R^2`$ is $`.64^2`$. By symmetry the projection comparison also holds with either order.

The next argument rules out (6) regardless of how fast $k$ grows relative to $D$.

## A bounded mixture cannot meet the projections

Write $`\nu`$ for the standard product normal law on the tree. Lift $M$ to a measure $`\lambda`$ on pairs $`Z,Z'`$ by drawing the two Gaussian vectors independently conditional on their respective finite indices. Thus $`\lambda`$ remains a mixture of at most $k$ identical-factor products and its marginal has TV $`o(1)`$ to $`\nu`$.

### Two trimmings

First multiply by the same one-site weight on each coordinate, namely $`\min(1,\pi(\theta)/M_1(\theta))`$ on positive marginal atoms. The resulting submeasure $`\lambda_0`$ loses $`o(1)`$ mass, has marginals bounded by $`\nu`$, and remains a sum of at most $k$ nonnegative multiples of identical-factor products. Its density $`K_0`$ relative to $`\nu\otimes\nu`$ is a finite step kernel whose operator has rank at most $k$ and norm at most one. Indeed for functions $a,b$, Cauchy gives

```math
\left|\int a(Z)b(Z')\,d\lambda_0\right|\le\|a\|_{L^2(\nu)}\|b\|_{L^2(\nu)} .
```

Thus $`\|K_0\|_2^2\le k`$ by summing squared singular values. Compare [Calmon et al. v1, Theorem 1 (2)](https://arxiv.org/pdf/1704.00820v1#page=9) for the normalized conditional expectation operator of a probability law. Here we need domination for a submeasure and must keep the bound even after losing the rank property.

For each of the six ordered matching projections in (6), trim within each projected cell until its mass is at most the product reference mass. Each step removes at most the initial positive excess, hence $`o(1)`$ in total. Symmetrize by averaging with the transpose. The resulting $`\lambda_1\le\lambda_0`$ has mass $`1-o(1)`$ and satisfies all six upper bounds since both orders were included. Its density $`K_1`$ is between zero and $`K_0`$, so $`\|K_1\|_2^2\le k`$. We will use positivity as a quadratic form only **before** this second trimming.

Define

```math
d_v=\int Z_v Z'_v\,d\lambda_1 .
```

The functions $`Z_v Z'_v`$ are orthonormal under $`\nu\otimes\nu`$. Bessel gives

```math
\sum_v d_v^2\le k. \qquad (7)
```

### The root stays positive

Let $o$ be the root and $`S(Z)=\mathrm{sign}(Z_o)`$. By (6) and marginal domination,

```math
\int S(Z) S(Z')\,d\lambda_0\ge 4\cdot .4096-1-o(1)=.6384-o(1).
```

Indeed the mass of each positive marginal is at most $`1/2`$ and the total mass tends to one. The square root of $`\int a(Z)a(Z')\,d\lambda_0`$ is a seminorm bounded by $`\|a\|_{L^2(\nu)}`$, by the product decomposition and the norm bound. Moreover $`\|S-Z_o\|_{L^2(\nu)}^2=2-2\sqrt{2/\pi_{\rm circ}}\lt .41`$, with $`\pi_{\rm circ}`$ the circle constant. The triangle inequality implies $`\int Z_o Z'_o\,d\lambda_0\gt .02`$ for large $D$. The second trimming changes this by $`o(1)`$ since $`\int Z_o^2(Z'_o)^2\,d\lambda_0\le3`$ by Cauchy, marginal domination and the Gaussian fourth moment. In particular

```math
d_o\ge .01 . \qquad (8)
```

### Each matching controls a whole vector of differences

Fix one color $j$. Under $`\lambda_1`$ the joint distribution of the two binned vectors of sums on the first site and differences on the second has density $`0\le h\le1`$ relative to $`\pi_j\otimes\pi_{-j}`$. Thus $`\|h-1\|_2^2\le1-\lambda_1(\text{all})=o(1)`$.

For each edge of this color use the corresponding bin reconstructions $`\bar A_e,\bar B_e`$. Under the product reference the functions $`\bar A_e(Z)\bar B_e(Z')`$ are centered, mutually orthogonal and have norms at most one, by independence within each matching and conditional averaging. Applying Bessel to $`h-1`$ gives

```math
\sum_{e\text{ of color }j}
\left(\int\bar A_e(Z)\bar B_e(Z')\,d\lambda_1\right)^2=o(1).
```

Replacing both reconstructions by their actual coordinates changes each integral by at most $`2/n`$, by Cauchy and marginal domination. The total squared change is at most $`4/n`$. Symmetry cancels the two off-diagonal terms in

```math
\int A_e(Z)B_e(Z')\,d\lambda_1=(d_u-d_v)/2 .
```

Summing across the three colors yields $`\sum_{e=(u,v)}(d_u-d_v)^2=o(1)`$. This uses **joint** TV on the entire reported vector of one matching. Separate small errors per coordinate would not give this sum.

### The tree contradiction

Write $`a_l`$ for the average of $`d_v`$ at depth $l$. By averaging edge differences between consecutive levels and then applying Cauchy with geometric weights,

```math
\begin{aligned}
\sum_{l\ge1}2^l(a_l-a_{l-1})^2&\le\sum_{e=(u,v)}(d_u-d_v)^2=o(1),\\[0pt]
|a_l-a_0|^2&\le\left(\sum_{i=1}^l2^{-i}\right)
              \sum_{i=1}^l2^i(a_i-a_{i-1})^2=o(1).
\end{aligned}
```

The bounds are uniform over existing levels. By (8) every level average is at least $`.005`$ for large $D$. Jensen then gives $`\sum_v d_v^2\ge n(.005)^2`$, contradicting (7) since $`n\ge Dk`$.

This proves the claimed failure of a uniform support bound. For each sufficiently large $D$ it rules out every finite $k$ as a universal bound, even with the margin between the stated tolerance and the tested $`2/5+2\delta_D`$. The proof is about shared branch count in the operational formula. It makes no lower bound claim on the total seed of arbitrary block codes or on instances without observations.

## Verification and remaining scope

[Python](j20-value.py) via `python3.13 -B metrics/information-dec20b/j20-value.py` checks the 81 ordered type pairs at three choices of $D$ by rational arithmetic. The controls use two correlated bits with independent opposite projections, maximal dependence on some other cells, and a rational bracket for (1). They compare the two index laws on these tables only. They also test 3,840 conditional field laws including repeated labels, and the matching and gradient calculations on trees with 14, 510 and 8,190 edges. They do not enumerate the Gaussian quantization or certify the asymptotic threshold.

[Lean](j20-value.lean) with pinned project Mathlib, `--trust=0 -DwarningAsError=true`, checks `telescope`, `children`, `rotation`, `projection`, `root` and `trim`. They print only `propext`, `Classical.choice` and `Quot.sound`. The probability construction, information inequalities, limit, operator and tree arguments remain by hand. Author verification only. No priority claim.
