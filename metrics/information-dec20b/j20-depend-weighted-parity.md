# Information cost of biased four-bit parity under arbitrary pair interactions

DEPEND · j20-depend-weighted-parity · 20 December 2026 · start `247fe24f4`. Hand proof with partial Lean and finite checks. Independent verification and priority open.

## Decision

**The one-block mutual information cost is the private message rate, including at whole-word TV $`1/8`$.** Every component can couple every pair of visible bits, use arbitrarily large fields and put mass on illegal words. The upper bound uses products of one-block conditionals. We also obtain a finite-length replacement at fixed extra error.

Use a fixed bit flip to make the legal letters $E$ the **odd** words of length four. Permutations and bit flips preserve quadratic degree. A known request specifies independent letters with laws $`p_i`$ strictly positive on $E$, usually all equal to $p$. The encoder privately draws and sends a label from a list of size $M$. The decoder sees the label alone and draws a word from the corresponding law in the closure of real quadratic Gibbs laws on all $`4n`$ bits. No hidden sites, common seed or sample access. Computation, precision, parameter storage and private coins are free. The list and a mixture correspond in either direction by using mixture weights as message probabilities. Charge $`\lceil\log_2 M\rceil`$ fixed-length bits. All entropies and divergences use base two. Write $`\ln`$ for natural log.

The maximal legal faces are the following sets.

- Omit one of the four antipodal pairs, retaining six letters.
- Take the four neighbors of one of the eight even vertices. Call each such set a star.

Let $K$ be the convex hull of incidence vectors of these faces and their subsets. Define

```math
 h(p)=\min_{x\in K}\sum_{y\in E} p_y\log_2(1/x_y),\qquad  B(w)=\max_{F\ \mathrm{face}}\sum_{y\in F}w_y. \qquad (1)
```

For iid $p$ and fixed $`0\lt \epsilon\lt 1`$ the minimum message length is $`nh(p)+o(n)`$ with exponentially small overlap below the rate by any fixed gap. For exact synthesis the minimum mutual information between label and word is $`\sum_i h(p_i)`$. This does not specify the smallest exact list.

Before testing, the checkpoint predicted this equality and proposed a strict gain in information cost from a joint legal decoder as falsifier. Prior exposure included [weighted triples](j20-depend-weighted-face.md) `264ff6fc9`, [linear supports](j20-depend-linear-support.md) `b9ff2916a` and the corner and soft-covering benchmarks below. The one-site quantity is invariant under legal bit flips and permutations. Independent product lists multiply counts and add at most their errors. Our converse allows new interactions upon concatenation. The key is a weighted bound on entropy after allowing some extra parity preference in the three-bit problem.

## The entropy inequality to prove

For positive row weights $`w_i`$ put $`W(u)=\prod_i w_i(u_i)`$. If $R$ is **any** law on $`E^n`$, and $q$ a single dense component, we prove

```math
 H(R)+\mathbb E_R\log_2 W  \le \sum_i\log_2 B(w_i)+\frac85 D(R\Vert q). \qquad (2)
```

We first prove the three-bit input to (2), then the geometric and probability construction that reduces four bits to three.

## A robust three-bit bound

For this section only use $m$ triples of bits with **even** parity legal, by flipping a bit if necessary. For any real quadratic $L$ on the full cube write

```math
 q_\beta(x)\ \propto\ 2^{L(x)-\beta N(x)},\qquad  0\le\beta\le 1/16,
```

where $N$ counts illegal triples. For $R$ supported on legal words we claim

```math
 H(R)\le m\log_2 3+\frac85 D(R\Vert q_\beta). \qquad (3)
```

The extra parity field matters. For some four-bit weights the conditional probabilities needed below cannot all be assigned by the symmetric quadratic marking used for three-bit letters.

### Comparing histories

Draw $`X,Y`$ independently from $R$. Let $`S=X\oplus Y`$ be their bitwise difference, $T$ the set of changed triples and $`d=|T|`$. At each changed triple two bits differ. Let $J$ record the one shared bit in every changed triple. Given $S$, these bits also equal the parities of the corresponding pairs of changed bits in $X$. Thus $`S,J`$ identify the unordered pair of legal letters at every change. Let $O$ record which letter was first at each change, using a fixed ordering. There are no entries in $`J,O`$ at unchanged sites. Define

```math
 h=H(J\mid S),\qquad e=\mathbb E d-H(O\mid S,J).
```

We will prove two estimates,

```math
 \frac53(H(R)-m\log_2 3)\le h-\frac13 e,  \qquad h\le\frac13 e+\frac83 D(R\Vert q_\beta). \qquad (4)
```

The first is purely entropic. The second uses two successive splittings of quadratic scores. Together they give (3).

### A scalar inequality for the first estimate

For a random probability vector $P$ on four letters with mean $r$ and an independent copy $Q$, write $`u=\sum_j r_j^2`$, and use $`\mathrm{JS}`$ for the average divergence of two laws to their midpoint. With zero terms interpreted by continuity,

```math
 \sum_j r_j\mathbb E[-P_j\log_2 P_j]
 \le u\log_2 3+\frac13(\mathbb E H(P)-\log_2 3)        +\frac23\mathbb E\,\mathrm{JS}(P,Q). \qquad (5)
```

Subtract the first two terms on the right. The difference is $`\sum_j(1/3-r_j)\mathbb E[P_j\log_2(3P_j)]`$. A term with $`r_j\ge1/3`$ is nonpositive by convexity. Otherwise independence bounds it above by

```math
 \mathbb E\left[(1/3-Q_j)_+\,(P_j\log_2(3P_j))_+\right].
```

For $`1/3\le x\le1`$ and $`0\le y\le1/3`$ we have, in natural logs,

```math
 (1/3-y)x\ln(3x)  \le \frac23\left(x\ln\frac{2x}{x+y}+y\ln\frac{2y}{x+y}\right). \qquad (6)
```

Indeed set $`v=\sqrt{3x}`$ and $`t=y/x`$. After division the assertion is

```math
 \ln\frac2{1+t}+t\ln\frac{2t}{1+t}+t v^2\ln v\ge\ln v.
```

The left side has minimum $`\ln(2-v^{-v^2})`$ on $`t\ge0`$, by differentiation at $`t=v^{-v^2}/(2-v^{-v^2})`$. It suffices that $`g(v)=v^2\ln v+\ln(2-v)`$ be nonnegative on $`[1,\sqrt3]`$. Its derivative starts at zero and is concave since $`g'''(v)=2/v-2/(2-v)^3\le0`$. Thus the minimum of $g$ occurs at an endpoint. There $`g(1)=0`$ and $`g(\sqrt3)=\ln(3\sqrt3(2-\sqrt3))\gt 0`$.

Apply (6) on the crossing event $`P_j\gt 1/3\gt Q_j`$. The bracket on the right is symmetric and nonnegative, and the reverse crossing has the same expectation. Thus only half the unconditional bracket is needed. After conversion to bits and summation this proves (5).

### Accounting for unchanged letters and order

At site $i$, condition on the two full histories up to but excluding $i$. The conditional laws $`P,Q`$ of $`X_i,Y_i`$ are independent copies as random vectors, with common mean $r$ equal to the one-site marginal. Conditional on these histories the letters are independent. Here $u$ is the probability of an unchanged site. The entropy of $`S_i`$ satisfies

```math
 H(S_i)+1-u\le(2-u)\log_2 3 .
```

For example compare to a distribution giving mass $`1/3`$ to zero and $`2/9`$ to each other mask, using nonnegative divergence.

Let $`U_i`$ denote the mean entropy of the common letter given the histories and equality, multiplied by the probability of equality. The conditional weights are proportional to $`P_j Q_j`$. Bounding their entropy by the cross entropy against $P$ gives $`U_i\le\sum_j r_j\mathbb E[-P_j\log_2 P_j]`$. Skip any conditioning event of probability zero.

For each site let $`O_i`$ be the order bit if changed and a constant otherwise, and let $`Z_i=(X_{\lt i},Y_{\lt i})`$ denote the two histories. Define $`e_*=\mathbb E d-\sum_i H(O_i\mid S,J,Z_i)`$. Then $`e_*\ge e`$, since the histories and $`S,J`$ include the earlier order bits. Moreover,

```math
 e_*\ge\sum_i\mathbb E\,\mathrm{JS}(P,Q).
```

To see this, retain only the histories and the unordered pair at the changed site. For fixed histories, the order loss weighted by the probability of change is exactly $`\mathrm{JS}(P\otimes Q,Q\otimes P)`$. At equal letters the two ordered distributions agree. At distinct letters the swapped probabilities give the binary entropy deficit in each unordered pair. Project to the first letter and use data processing.

Reveal $`S,J`$, then the ordered letters site by site. At an unchanged site bound the remaining entropy using only the histories and equality. At a changed site pay the order cost defining $`e_*`$. Hence

```math
 2H(R)\le h+\sum_i\left(H(S_i)+1-u+U_i\right)-e_* .
```

Insert (5) and the mask bound, with the site-specific $`u,P,Q`$. The sum of $`\mathbb E H(P)`$ is $`H(R)`$ by the chain rule. The resulting right side is at most $`h+2m\log_2 3+(H(R)-m\log_2 3)/3-e_*/3`$. This proves the first estimate in (4).

### Two splittings for the second estimate

Fix a positive-probability mask $`S=s`$. Under the pair of independent proposal draws the conditional law of the first word has weight proportional to $`q_\beta(x)q_\beta(x\oplus s)`$. Let $A$ denote its agreeing bits and $B$ its disagreeing bits. The quadratic score splits into separate terms on $`A,B`$ because in sign coordinates every edge between them cancels. All intact triples are in $A$. Each changed triple is illegal in both words precisely when its single bit $`J(A)`$ differs from the parity of its pair in $B$. Write $`\pi(B)`$ for the vector of these parities. The conditional proposal thus has the form

```math
 Q_s(A,B)\ \propto\ a(A)b(B)\,2^{-2\beta\,d_H(J(A),\pi(B))}. \qquad (7)
```

Here $`d_H`$ is Hamming distance. The function $a$ absorbs penalties on intact triples. Crucially $b$ has a quadratic log score without any such penalties.

Write $`R_s`$ for the true conditional law of the first word, $`D_s=D(R_s\Vert Q_s)`$, $`h_s=H(J\mid S=s)`$ and $`e_s=d-H(O\mid S=s,J)`$. Take $`j,j'`$ independently from the conditional law of $J$ at this mask. Set $`\ell=\mathbb E\,d_H(j,j')`$. Then

```math
 h_s\le D_s+2\beta\ell,\qquad  (1-4\beta)\ell\le 2e_s+2D_s. \qquad (8)
```

For the first bound, $J$ is shared by $A$ and $B$ under $`R_s`$. Replacing $`R_s`$ by its product of marginals increases entropy by $`I(A;B)\ge h_s`$, keeps the averages of the separate scores, and increases the expected penalty in (7) from zero to $`2\beta\ell`$. Nonnegative divergence of the product to $`Q_s`$ proves the inequality.

For the second bound, let $`P_j`$ be the true conditional law of $B$ given $`J=j`$ at this mask. Let $`b_j`$ be proportional to $`b(B)2^{-2\beta d_H(j,\pi(B))}`$. It is the proposal conditional given $A$ whenever $`J(A)=j`$, hence $`\mathbb E_j D(P_j\Vert b_j)\le D_s`$ by the chain rule and convexity. Under $`P_j`$ every pair has prescribed parity $j$, and $`\mathbb E_j H(P_j)=d-e_s`$ because its one free bit per pair is equivalent to the order.

Given $`j,j'`$, draw $`B,B'`$ independently from $`P_j,P_{j'}`$. Use $`b_j,b_{j'}`$ as comparison laws. Reveal their bitwise difference $t$. Each pair of $t$ has prescribed parity $`j\oplus j'`$ at that position, so $`H(t\mid j,j')\le d`$. The conditional divergence of the first word to the comparison conditional, averaged over $`j,j',t`$, is at most $`2D_s`$ by the bijection and the chain rule. Call the divergence at fixed data $`D'`$.

Split the first word again by agreement and disagreement in $t$. The two copies of the common log score of $b$ cancel across the split. The combined field penalty at fixed $t$ is $`4\beta d_H(j,\pi(B))`$ because the two parity discrepancies coincide. For each of the $`r=d_H(j,j')`$ positions where the labels differ, exactly one bit of the pair lies on each side of this second split. On all other pairs the penalty stays entirely on one side. Under the true conditional law the $r$ split pairs have fixed parities, so the vector of their $r$ bits on one side is determined by the other side. Its entropy is bounded by the mutual information between the two sides.

Replace the true conditional by the product of those two marginals. The separate score averages stay unchanged and the added penalty is at most $`4\beta r`$. As in the first split, the mutual information is at most $`D'+4\beta r`$. Thus the conditional entropy of $B$ is at most $`d-r+D'+4\beta r`$, since the other pairs each have only one free bit. After adding the entropy of $t$ and averaging,

```math
 2(d-e_s)\le d+d-(1-4\beta)\ell+2D_s .
```

This proves (8). In particular $`h_s\le e_s/3+4D_s/3`$ since $`\beta\le1/16`$. Finally $`\mathbb E_s D_s\le2D(R\Vert q_\beta)`$ by the first difference decomposition. Averaging proves (4) and hence (3). Only the second split needs the penalty-free common quadratic on the changed pairs. No recursion through increasing penalties on intact triples is used.

## Geometry of the four-bit faces

The support of each closure component is the full maximizer set of a quadratic. For a direct check, on positive approximants subtract the score at one support point. The restrictions to the support now converge to finite log ratios. Subtract a bounded lift of each restriction back to quadratic scores using a fixed right inverse on the restriction image. The scores vanish on the support and tend to minus infinity off it. A sufficiently late score exposes exactly the support.

Index the four antipodal pairs by the location of the one in their weight-one member. A transversal chooses one member per pair. If it switches from the weight-one choices to their complements in an even number of pairs, it is a star. For two switches the center has ones precisely at the switched positions. A transversal with one or three switches consists of all four legal words with a fixed bit prescribed, called a pin below. No legal maximizer set contains a pin. At the fixed bit, the remaining three bits give the same sum of every quadratic over the four even and the four odd completions. Tying all four legal completions for the global maximum would also tie the illegal ones. A set meeting all pairs and doubling one contains two transversals differing in a single choice, one of which is a pin. This proves necessity of the face list.

Conversely, given $`y\in E`$, the score $`-(d_H(z,y)-2)^2`$ exposes the six letters outside its antipodal pair. The negative squared deviation from distance one to an even center exposes its star. Every table on a listed face is attainable in closure. On $E$ the functions $`(d_H(z,y)-2)(d_H(z,y)-4)/8`$ interpolate the individual indicators of $`y\in E`$. Add the desired finite log weights using these quadratics, then increase the exposing coefficient and take limits for zeros.

### Decomposing the weights

For every strictly positive $w$ on $E$ there are nonnegative coefficients $`c_r`$ on the eight pins $r$ and excesses $`v_y`$ such that

```math
 w_y=v_y+\sum_{r:\,y\in r}c_r,\qquad  B(w)=\sum_y v_y+3\sum_r c_r. \qquad (9)
```

To see this, put $`b=\sum_y w_y-B(w)\gt 0`$. This is the smallest weight of an antipodal pair or star, since complements of stars are stars. Below $`w/b`$ choose a coordinatewise minimal nonnegative vector covering each pair and star to weight at least one, for example by minimizing the sum. Every pair has weight exactly one. If a pair had surplus, both entries would have to be positive and each would be in a tight star by minimality. Indeed an entry greater than one cannot be necessary. Those stars differ at that pair and at least one other, so their combined weight exceeds two, impossible.

With pair sums one the remaining constraints describe the odd parity polytope on four transversal choices, the canonical cut construction of [Jeroslow](https://doi.org/10.1016/0012-365X(75)90003-5). Here is a direct vertex argument. At an integral point the chosen transversal must be a pin, since a star misses its opposite star. With exactly one fractional pair we could pick zero entries on the other pairs and extend to a star of weight less than one. With two or more fractional pairs, every tight star picks zeros on all integral pairs. Two distinct tight stars must differ on exactly two pairs, since their combined weight is two. Every fractional pair must then be among those two. In this case the two tight equations are dependent on the fractional coordinates and there are no others. With at most one tight star there is also a nonzero perturbation preserving all equalities. Thus no fractional point is a vertex. Write the minimal cover as a convex combination of pins and multiply by $b$. Its total mass is $`4b`$ and $`\sum_r c_r=b`$, proving (9).

## Allocating probabilities on illegal letters

Apply a mark to a legal input $y$. Report the full letter as a singleton with probability $`v_y/w_y`$, or report a containing pin $r$ with probability $`c_r/w_y`$. On illegal inputs allow either a compatible pin or failure. We now show one can set these probabilities so that after pinning the reported bit, the log likelihood of reporting $r$ on its remaining three bits is a quadratic **minus $`1/16`$ bit per illegal word**. A purely quadratic extension for the symmetric pin probabilities is too restrictive.

Let $`L_r`$ and $`I_r`$ be the four legal and four illegal completions of pin $r$. Ignore pins of zero coefficient. For each compatible illegal completion $z$ seek positive numbers $`b_{rz}`$ with column sums at most one and

```math
 \sum_{z\in I_r}\log_2 b_{rz}  \ge \sum_{y\in L_r}\log_2(c_r/w_y)-1/4 . \qquad (10)
```

Any excess can be removed row by row by scaling down. Use the remaining column mass for failure. With equality, adding $`1/16`$ to the log likelihood on the four illegal completions gives equal sums on the two parities. In the binary polynomial basis on three bits this is exactly vanishing of the cubic coefficient.

To prove feasibility, the set of finite vectors of row log sums and their coordinatewise lower bounds is convex by concavity of log. It is closed by compactness of the probability arrays, since a finite lower bound on a row sum of nonpositive logs bounds every entry in that row away from zero. Hence it suffices to compare weighted sums for every nonnegative multiplier vector $`\lambda_r`$, by separation and downward closure.

Define $`s_z=\sum_{r:\,z\ \mathrm{matches}\ r}\lambda_r`$ for every cube word, and $`f(s)=s\log_2 s`$, with $`f(0)=0`$. On the illegal columns the supremum of the weighted log sum equals

```math
 4\sum_r f(\lambda_r)-\sum_{z\ \mathrm{illegal}}f(s_z).
```

Indeed optimize each column by normalizing the matching multipliers, taking limits for zeros. On legal columns the corresponding sum for the actual pin probabilities is at most the analogous expression with the legal sum, since these probabilities also have column sums at most one. Thus (10) follows from

```math
 \sum_{z\ \mathrm{illegal}}f(s_z)-\sum_{z\ \mathrm{legal}}f(s_z)  \le \log_2(32/27)\sum_r\lambda_r  \lt \frac14\sum_r\lambda_r \qquad (11)
```

for nonzero multipliers. The zero case is immediate.

For each bit, take the smaller of its two multipliers into a common base $a$ and write $`d_i`$ for their absolute difference, with absent entries zero. The signed sum on the left of (11) is up to sign the fourth finite difference $`\Delta_{d_1}\cdots\Delta_{d_4}f(a)`$, where $`\Delta_t f(x)=f(x+t)-f(x)`$. It is nonnegative before the possible sign and decreases in $a$. For positive arguments this follows by integrating $`f^{(4)}(x)=2/(x^3\ln2)`$ over the four increments, and then using continuity at zero. With total increment fixed it is largest at equal increments. Indeed $`\Delta_c\Delta_d f`$ is convex by the same derivative test, so replacing the other two increments by their average can only increase the fourth difference. Average two disjoint pairs, then the two cross pairs, to reach equality of all four.

Set $`a=0`$ and $`d_i=t`$ at that maximum for the given sum. Direct expansion gives $`4t\log_2(32/27)`$. Since $`4t\le\sum_r\lambda_r`$ and $`32^4\lt 2\cdot27^4`$, (11) follows. This constant explains the need to track the tolerance in (3). For weights three on all weight-one words and one on weight-three words, use the four zero pins with unit coefficients. The legal probabilities already optimize their columns for equal multipliers on these pins. The four equal increments attain the difference in (11), ruling out (10) with zero loss for this choice.

## Applying the marks

For a positive component $q$ use these kernels independently at all sites, under both $R$ and $q$. Denote the pattern by $Z$. Under $R$ there is no failure. For any positive true pattern $z$, write $`m_z`$ for the number of pins, and $`c(z)`$ for the product of the reported coefficients $`c_r`$ or $`v_y`$ at their respective sites. On compatible legal inputs $u$,

```math
 W(u)\Pr(Z=z\mid u)=c(z).
```

Under the proposal, singleton reports fix the whole block. A pin fixes one bit, and the log likelihood on its remaining bits is the quadratic plus parity penalty just proved. The conditional proposal therefore has exactly the form in (3), after bit flips if necessary. Its true conditional counterpart is supported on legal triples. By the chain rule the mean conditional divergence is at most $`D(R\Vert q)`$, since both laws use the same kernel. The entropy chain rule and the displayed identity give

```math
 H(R)+\mathbb E_R\log_2 W  = H_R(Z)+\mathbb E_R\left[H_R(X\mid Z=z)+\log_2 c(z)\right]
 \le H_R(Z)+\mathbb E_R\log_2(3^{m_z}c(z))+\frac85 D(R\Vert q).
```

Here $X$ denotes the input word. The first two terms in the upper bound are at most $`\log_2\sum_z3^{m_z}c(z)`$ by the log-sum inequality. Sum over all positive-coefficient patterns without failure. By (9) the sum is $`\prod_i B(w_i)`$. This proves (2), extending to closure by positive approximation for finite divergence and automatically for infinite divergence.

## Rate and finite-length replacement

For each $p$ choose a minimizer $x$ in (1), necessarily positive. With $`w_y=p_y/x_y`$, the first-order condition gives $`w\cdot v\le1`$ on $K$ and $`w\cdot x=1`$. Hence $`B(w)=1`$. Write $x$ as a convex combination of incidence vectors. Every positive choice in the combination is a face with total weight one. Draw the face and output $y$ with conditional probabilities $`w_y`$ on it. This is a legal quadratic component by the interpolation above, its output law is $p$, and its information density on the joint support is $`\log_2(1/x_y)`$.

Apply these choices independently. Write $`P=\bigotimes_i p_i`$, and $`J(u)=\log_2(W(u)/P(u))`$ on legal words. Then $J$ is the product channel information density and has mean $`\sum_i h(p_i)`$. For exact synthesis every positively used component is supported on legal words. Taking $`R=q`$ in (2) and averaging over labels gives the same lower bound on mutual information, since $`D(q\Vert P)\ge\mathbb E_q J`$. Thus the product construction is optimal in mutual information.

For $M$ labels let $`e_D(M),e_P(M)`$ denote the least whole-word TV errors under dense and block-product components. For any $`a\ge0`$,

```math
 \Pr_P[J\gt \log_2 M+a]-2^{-5a/13}  \le e_D(M)\le e_P(M)\le  \Pr_P[J\gt \log_2 M-2a]+2^{-a-1}. \qquad (12)
```

For the converse let $Q$ be a dense mixture and $z$ the mass of $`\min(P,Q)`$ on the event in the lower bound, namely $`J\gt \log_2 M+a`$. If positive, normalize this submass to a word law $R$ and use the posterior label of $Q$ on its support. The mean divergence of its conditional words to the corresponding proposals is at most $`D(R\Vert Q)\le\log_2(1/z)`$. The same density cap gives $`D(R\Vert P)\le\log_2(1/z)`$.

Apply (2) conditionally on the label, adding at most $`\log_2 M`$ bits of label entropy. Since $`H(R)+\mathbb E_R\log_2 W=\mathbb E_R J-D(R\Vert P)`$, this gives

```math
 \log_2 M+a\lt \mathbb E_R J\le\log_2 M+\frac{13}5\log_2(1/z).
```

Thus $`z\le2^{-5a/13}`$, also true for zero submass, which proves the left inequality of (12).

The product upper follows from [Cuff, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415#page=16). Draw $M$ independent channel inputs and mix the resulting product laws uniformly. At a fixed word the random conditional mass equals $`W(u)`$ with probability $`2^{-J(u)}`$ and zero otherwise. Off the upper bound's tail, half the standard deviation of the empirical mean is at most $`2^{-a-1}P(u)`$. On the tail its expected half absolute error is at most $`P(u)`$. A deterministic list attains the expected bound.

In particular replacing a dense list by a product list of size $`\lceil M2^{3a}\rceil`$ costs at most $`2^{-5a/13}+2^{-a-1}`$ in additional TV error for the same independent target, by lining up thresholds. No simulation of the individual dense conditional laws is required. For iid $p$ the concentration of the bounded sum $J$ proves the rate and exponential converse by choosing $a$ a sufficiently small positive multiple of length on either side of $`h(p)`$. The argument prices private messages at positive error and does not determine the minimum exact list size.

## Prior comparison and checks

The entropy in (1) is the established [convex corner entropy of Csiszár, Körner, Lovász, Marton and Simonyi, p. 28](https://www.renyi.hu/~simonyi/csklms.pdf#page=2), also [Simonyi, Definition 4](https://www.renyi.hu/~simonyi/perfhgp.pdf#page=4). The incidence-vector optimization and soft covering address the product channel. The [unweighted linear-support bound](j20-depend-linear-support.md) gives the rate $`\log_2(8/6)`$ at uniform input. Here the additional argument treats arbitrary weights and unrestricted dense alternatives with leakage. It uses a robust three-bit inequality (3) and the log probability allocation (10). The four-bit proof is self-contained apart from standard entropy and probability facts. Neither a general result for longer weighted parity blocks nor an extension to targets charging both parities is asserted. No inference about learning or computational efficiency follows. Priority and independent review remain open.

The [Python checks](j20-depend-weighted-parity.py) give exact integer tests of (11) on 65,535 nonzero multiplier arrays with entries zero through three, including 24 sharp equalities, and 49,977 positive cover levels for (9) on the same grid. Floating-point checks include 20,301 scalar crossings to tolerance $`10^{-14}`$ and 144 tilted laws through three triples with 4,030 positive masks to tolerance $`10^{-9}`$. They test the estimates in (4) and (8) separately. They do not replace the separation argument in (10).

The [Lean file](j20-depend-weighted-parity.lean) verifies (6) for positive $y$ by a second proof. It compares the two log terms to masses $`v/2,(2-v)/2`$ and proves the endpoint inequality via square-root tangents. The boundary follows by continuity by hand. The file also verifies the arithmetic in (4), (8), the strict power comparison in (11) and the tail exponent in (12). Lean 4.19.0 with trust zero reports only propositional extensionality, classical choice and quotient soundness. The probability decompositions, geometry, allocation, channel arguments and remaining analysis are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-weighted-parity.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-weighted-parity.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
