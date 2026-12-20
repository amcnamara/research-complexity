# Entropy on the balanced pair level and a limit of separate mask tests

MIX · `j20-mix-central-exponent` · start `0d02ecf6b` · 20 December 2026. Hand proof, finite checks and partial Lean. Independent review and priority open.

## Claim changed

Keep the [balanced-pairs model](j20-mix-balanced-pairs.md) at `c420cd26b9`. For even $m$ the target is uniform on the sign words $`w=(x_i,y_i)_{i=1}^m`$ with $`T(w)=\sum_i x_i y_i=0`$. Draw one hidden label, then one entire visible quadratic Gibbs word. Fields, all pairwise coefficients across and within sites, strengths, weights and limiting components are free. The design has the exact target. Price the number $`M_m`$ of labels for whole-word TV at most $`1/8`$. There is no efficiency claim about finding or sampling the components. Logs are base two.

The new lower bound and the earlier upper bound are

```math
 \log\frac4{1+\sqrt5} \le\liminf_m m^{-1}\log M_m \le\limsup_m m^{-1}\log M_m \le\log(4/3). \qquad (1)
```

The interval is about $`[0.30576,0.41504]`$ bits per pair. Both bounds apply at every fixed TV tolerance strictly between zero and one. The upper construction makes $T$ affine on a product of three-letter restrictions and ties its central level by one quadratic penalty. The lower bound allows arbitrary leakage and different interactions for every label.

**The optimal exponent remains open.** There is a precise barrier to optimizing the entropy recursion below by counting each mask separately. True sets larger than $`3^m`$ simultaneously pass all its nontrivial per-mask capacity tests. Even for typical masks with the true conditional entropy and asymptotic single-site tables prescribed, separate quadratic laws on the two sides can realize the data. The issue is whether one parent score can realize the conditionals together.

## Orthogonal crossings with bounded mean information

Here is the input from [Rao and Yehudayoff, Theorem 1, arXiv 1811.06510](https://arxiv.org/pdf/1811.06510#page=2), also used in the [band comparison](j20-mix-band.md#a-separate-transfer-for-the-intersection-count). For two independent uniform sign vectors on sets $`A,B`$ in dimension $r$ with $`|A||B|\ge 2^{(1+\eta)r}`$, the probability of any given dot product is $`o_\eta(1)`$ uniformly as $r$ grows. Indeed for $`|B|=2^{\beta r}`$ the theorem bounds the point probability by $`C_{\beta,\delta}/\sqrt r`$ outside at most $`2^{(1-\beta+\delta)r}`$ directions. To use only finitely many fixed exponents, take a mesh $`1/K\lt\eta/8`$, pad both sets by ones to dimension $`r'`$ divisible by $K$ with $`r'-r\lt K`$, and round $`\log |B|/r'`$ down to $`\beta`$ on that mesh. For large $r$, $`\beta\gt0`$ and $`\log |A|/r'+\beta\ge 1+\eta/2`$. Average over uniform subsets of $B$ of size $`2^{\beta r'}`$ and use $`\delta=\eta/4`$. Padding shifts the desired dot product by a constant.

In a family of experiments indexed by a random record $Z$, suppose conditionally $`U,V`$ are sign vectors of the same length $`r=r(Z)\le m`$ satisfying $`U\cdot V=0`$. They can be dependent and nonuniform. Then

```math
 I(U;V\mid Z)=O(1)\quad\Longrightarrow\quad H(U,V\mid Z)\le \mathbb E r+o(m). \qquad (2)
```

Here and below bounds are uniform at fixed information budget. To prove (2), fix the record and bin each marginal by integer part of surprisal up to $2r$, pooling the remaining tail, of probability at most $`2^{-r}`$ per side. The two bin labels cost $`O(\log(m+2))`$ bits. On each ordinary bin the corresponding marginal restricted to the bin and normalized is bounded by twice the uniform mass. Use as reference the product of the two marginals. In a bin pair of sizes with product at least $`2^{(1+\eta)r}`$, excluding tails, the reference conditioned on the bins gives the orthogonality event probability $`o_\eta(1)`$ by the preceding paragraph. The actual conditional divergence from that reference is at least the negative log of this probability. By the divergence chain rule the average charge is bounded by the mutual information budget. Thus among records with $`r\ge\sqrt m`$, the total actual mass of such large bin pairs tends to zero. On the rest of the ordinary bins the log cardinality is at most $`(1+\eta)r`$. Small records cost at most $`2\sqrt m`$, exceptional bins at most $2m$ times their mass. Send $m$ to infinity then $`\eta`$ to zero.

## Iterating on the two internal levels

In a random environment let the number of sites $n$ vary from zero to $m$. In each environment take a true law $R$ supported on any one exact level of the sign product sum on those sites, and a quadratic reference $q$. Assume $`\mathbb E D(R\Vert q)=O(1)`$. At fixed depth $j$ we claim

```math
 \mathbb E H(R)\le h_j\,\mathbb E n+o(m),\qquad h_0=2,\quad h_{j+1}=\tfrac12\log(4+2\cdot 2^{h_j}). \qquad (3)
```

The starting bound is immediate. Work within an environment. Draw two independent words from $R$. Let $S$ be the mask of spins where they differ. The first word and the mask specify both words. For fixed $s$, split the first word into $A$ on unchanged spins and $B$ on changed spins. Call a site crossed if exactly one of its spins changed. Write $`U,V`$ for the vectors on the crossed sites in $`A,B`$, respectively. Denote their length by $r$ and the two counts of wholly internal sites by $`k,l`$.

Under two independent draws from $q$ the law given $s$ is a product $`q_A q_B`$ of quadratic laws because every interaction between sides cancels. This is the [replica split of `a0babd4f1`](j20-mix-level.md#a-common-label-and-two-copies). Under the true conditional law $`R_s`$, subtraction and addition of the two level equations give

```math
 U\cdot V=0,\qquad T_A+T_B=t ,
```

where $`T_A,T_B`$ sum only internal products and $t$ is the original level. Thus $`J=T_A`$ is determined by either side. Write $`d_A,d_B`$ for the marginal divergences to the two conditional references. With $`I_s`$ the mutual information of the sides,

```math
 H_s(J)\le I_s,\qquad c_s=D(R_s\Vert q_A q_B)=d_A+d_B+I_s, \qquad\mathbb E_s c_s\le2D(R\Vert q).
```

For child $A$ use the internal true law given $`U,J`$ and the quadratic reference obtained by **pinning only** $U$ in $`q_A`$. Its mean divergence is $`d_A-D((R_s)_U\Vert(q_A)_U)+H_s(J\mid U)`$ by the chain rule. Child $B$ uses $`V,J`$, with the same estimate. The total is at most $`2c_s`$. The entropy charge is

```math
 H(R_s)\le H_s(U,V)+H_s(J) + H_s(A\mid U,J)+H_s(B\mid V,J).
```

This adapts the shared-index step of [`b9ff2916a`, (3)](j20-depend-linear-support.md#entropy-with-a-divergence-penalty) to the two internal levels. Averaging over environments and masks, (2) prices the crossed vectors at $`\mathbb E r+o(m)`$. The index costs $`O(1)`$. The bounds at depth $j$ on the children cost $`h_j\mathbb E(k+l)+o(m)`$. No loss depending on the number of different environments occurs. For each environment the bijection of ordered draws and the entropy bound against normalized mask weights give

```math
 2 H(R)=H(S)+\mathbb E_s H(R_s),\qquad H(S)+\mathbb E_s[r+h_j(k+l)]\le n\log(4+2\cdot 2^{h_j}).
```

Indeed there are two crossing choices each of weight two and two internal choices each of weight $`2^{h_j}`$ per site. This proves (3). Limiting components follow by positive approximation in finite dimension on the true support. The iteration $`b_j=2^{h_j}`$ decreases from four to the positive root of $`b^2=4+2b`$.

Normalize the pointwise minimum of target and mixture by its mass $z$ and retain the mixture posterior on labels. The mean conditional divergence to the given components is at most $`\log(1/z)`$ by the chain rule. The retained word entropy is at least $`\log(2^m\binom m{m/2})+\log z`$ by the pointwise cap. Charge at most $`\log M_m`$ bits for the label, apply (3) and take the limits in order, first $m$ then $j$. This gives (1).

## Finite face tests

For each $n$ let $`f_n`$ be the maximum size of a set of global maximizers of a quadratic score contained in any exact level of $T$. Let $`g_n`$ also allow adding an arbitrary affine function to the measured $T$. The exposing score and the measured function are distinct. Start both at one for $`n=0`$.

For a face $F$ and fixed mask $s$ write $`F_s=F\cap(F\oplus s)`$, using $`\oplus`$ for sign flipping. A nonempty $`F_s`$ is exactly a Cartesian product of two quadratic faces on the sides, by adding the exposing scores. The changed side has zero field. If the measured level has a linear part, the difference equation is $`U\cdot V`$ plus a function of $B$ equal to zero. Subtract across two choices on each side. The difference spans of the projected $`U,V`$ sets are orthogonal. Their total dimension is at most $r$, so the product of set sizes is at most $`2^r`$ by projecting each affine span onto independent coordinates. With no linear part, $r$ must also be even. The sum equation separates the two internal levels with the linear term retained only on the unchanged side, since changing every spin in $B$ cancels its linear terms. At fixed crossed spins the remaining sections are still quadratic faces. Hence $`|F_s|\le 2^r f_k f_l`$ in the first problem and $`|F_s|\le 2^r g_k f_l`$ in the second.

Sum over masks to count $`|F|^2`$. For $`n\ge1`$ set

```math
 L_n(a,b;d)=\sum_{k+l+r=n,\ \max(k,l)\lt n,\ d\mid r} \binom{n}{r}\binom{n-r}{k}4^r a_k b_l .
```

Writing $`a,b`$ for integer upper bounds on $`f,g`$ respectively, take $`a_0=b_0=1`$. The two omitted terms are the zero mask and the all-changed mask. The latter costs at most $`f_n`$ even in the second problem. Thus we can take

```math
 a_n=\left\lfloor 1+\sqrt{1+L_n(a,a;2)}\right\rfloor,\qquad b_n=\left\lfloor\frac{1+\sqrt{1+4(a_n+L_n(b,a;1))}}{2}\right\rfloor .
```

The exact calculation excludes $`f_n\gt3^n`$ through $`n=14`$ and $`g_n\gt3^n`$ through $`n=3`$. At the next sizes the bounds are $`a_{15}=14784787`$ and $`b_4=86`$, already too large to decide. These are search exclusions only. A single $`g_n\gt3^n`$ would improve (1)'s upper rate along multiples. Repeat its face on two equal lists of blocks, flipping all second spins in the second list. The total $T$ is the difference of two sums of the original block statistic and is affine on the repeated face. Tie zero with the squared affine penalty. The two independent sums under uniform face sampling agree with probability at least reciprocal polynomial in the list length by Cauchy–Schwarz on their integer range. Apply the earlier transitive sampling argument.

## A barrier even with actual mask counts

Here is a precise relaxation that cannot force the conjectured $`3^m`$. For a set $F$ on the central level, use its actual autocorrelations $`|F_s|`$, including the diagonal $`|F_0|=|F|`$. For each nonzero mask separately, require $`|F_s|`$ at most the largest size of a product of two quadratic faces on the cut, with zero field on the changed side, on which **both** level equations hold. Every true quadratic face passes these tests. The masks are subject to all identities obeyed by actual set autocorrelations.

For $m$ divisible by six there are sets passing all these tests with

```math
 |F|=2^{(8/5+o(1))m}\gt 3^m .\qquad (4)
```

They pass a further entropy test described below. The test does not require the split product face to be the actual section, or the scores at different masks to be restrictions of a common score.

First, every mask with even $r$ has available capacity at least $`2^r 3^{m-r}/\mathrm{poly}(m)`$. Pair the crossed sites arbitrarily. On each such pair require equality of the two $U$ signs and opposition of the two $V$ signs. These are separate quadratic constraints, giving $`2^r`$ words and exact orthogonality. When $`k,l`$ are odd, fix one internal product on each side to opposite values. On either side with a positive even remainder, fix two products to opposite values and use one of their spins as an anchor $z$. Use the [balanced three-word face](j20-mix-balanced-pairs.md#a-face-using-three-words-per-site) on the rest in relative coordinates $`zx_i,zy_i`$. Its count on $d$ remaining sites is at least $`3^d/(d+1)`$ by the binomial collision formula. Substitution into a quadratic score yields a zero-field quadratic since $`z^2=1`$. This works also with empty remainders and proves the capacity claim.

Fix a balanced pattern $`d^0`$ of products. Let $W$ contain the words whose products differ from $`d^0`$ at exactly one third of the sites of each of its two sign classes. All are central. Equivalently take independent product flips with probability $`1/3`$, independent fair first spins, then condition on both counts. The conditioning costs a polynomial factor since the two counts are modes. Thus $`|W|=2^{(1+H_2(1/3)+o(1))m}`$, where $`H_2`$ denotes binary entropy.

Thin $W$ independently at retention probability $`\theta=2^{8m/5}/|W|`$. For $`s\ne0`$, the edges $`\{w,w\oplus s\}`$ inside $W$ form a matching, so $`|F_s|`$ is twice a binomial count. The mean is

```math
 2^{16m/5}\frac{|W_s|}{|W|^2} \le \mathrm{poly}(m)\,2^{16m/5-m}(4/9)^r(5/9)^{m-r}.
```

Indeed under the unconditioned two-draw model the first-spin mask is fair independently, and the product changes independently with probability $`4/9`$. Nonempty masks have $`r\le 2m/3`$ from the two types and even $r$ by balance. Divide by $`2^r 3^{m-r}`$. Up to the polynomial, the ratio is bounded by

```math
 \left(2^{11/5}\frac5{27}(6/5)^{2/3}\right)^m\lt .961^m.
```

The capacity lower bound grows at least exponentially. The binomial upper tail above this threshold is doubly exponentially small, so a union bound covers all $`4^m`$ masks simultaneously. The size of $F$ concentrates at its mean. This proves (4). The exceptional diagonal is charged exactly once as usual, since bounding it by the unknown original face size is tautological.

## Preserving typical single-site data and conditional entropy

For two independent uniform draws from this same $F$, with probability tending to one over the mask, there exists a product of two limiting quadratic laws on that cut satisfying both level equations exactly, with zero field on the changed side, that has the **same entropy** as the true first word given the mask and matches every conditional single-site table to $`o(1)`$ in TV uniformly. Both words at one site are also matched since the mask is given.

To see which masks are typical, first take two independent uniform draws from $W$. Within each of the two original classes of $`d^0`$, the fractions that cross, remain in $A$, remain in $B$ tend to $`4/9,5/18,5/18`$, respectively. Deviations larger than $`m^{-1/4}`$ in any fraction have vanishing probability by independent concentration before count conditioning and its polynomial cost. On each such mask of positive probability, with $`r_c`$ crossings in original class $c$, exactly half these crossings are flips relative to $`d^0`$ in the first word. Of the $`m/2-r_c`$ internal sites in the class, exactly $`m/6-r_c/2`$ are flips. Choices are uniform within both groups and all first spins are independently fair. This follows by counting, since the mask determines the other word. Thus the relative flip probabilities are $`1/2`$ on crossings and $`1/5+o(1)`$ internally. The size of $`W_s`$ is $`2^m`$ times the product over classes of

```math
 \binom{r_c}{r_c/2}\binom{m/2-r_c}{m/6-r_c/2}.
```

It follows uniformly on these masks that

```math
 m^{-1}\log(\theta^2 |W_s|) =1+4/9+(5/9)H_2(1/5)+16/5-2(1+H_2(1/3))+o(1) =:e+o(1),\qquad e\simeq1.20892 .
```

Thinning preserves all these conclusions on typical masks. Each site table count is a sum over matching edges of independent variables bounded by two, with the corresponding expectation multiplied by $`\theta^2`$. The four cell means are bounded below by a constant times $`2^{(e+o(1))m}`$, so binomial concentration on the edges of each weight, or a bounded multiplicative Chernoff bound after dividing by two, gives simultaneous relative error $`o(1)`$ even after union over masks and sites. In particular $`m^{-1}\log |F_s|=e+o(1)`$, the normalized conditional entropy for uniform draws from $F$. The atypical nonzero masks have expected total count $`o(2^{16m/5})`$ by the matching formula, and the diagonal also does. Markov's inequality gives the claimed typicality jointly with (4).

Construct the separate laws as follows. Pair the crossed sites with the equality and opposition rules above, uniformly and independently on the two sides. This contributes $r$ bits and gives the fair joint table at each crossing. Use one such sign on each side as that side's fair anchor. Partition internal sites by side and original class into four groups. Prescribe a number of flips in each group within $`o(m)`$ of one fifth of its size so that the remaining products sum to zero over all internal sites. This is possible since the internal sizes of the two original classes differ by $`o(m)`$ and each group has linear size. In detail, for internal sizes $`n_+,n_-`$ the numbers of flips must differ by $`(n_+-n_-)/2`$, an integer. Round all four counts first and adjust one group by $`o(m)`$.

In relative coordinates at each internal site keep both orientations with product $`d_i^0`$ and just one with opposite product. The flip count in a group is affine on the retained rectangle. Thus the omissions and the squared discrepancy for each count are zero-field quadratic penalties after substituting the anchor. Give the two unflipped orientations conditional weights $`t,1-t`$, $`0\lt t\le1/2`$, using a one-site score in relative coordinates. It is quadratic after substitution as well. The limit $`t=0`$ is allowed. Every subset of flipped positions of the required size has the same total weight, since the unflipped weights sum to one and the flipped word has weight one. The orientation parameter leaves single-site tables unchanged because of the fair anchor. At every site the product probabilities differ from the prescribed true ones by $`o(1)`$ uniformly. Conditional on the crossed signs, the internal entropy is the sum of log binomial counts plus $`H_2(t)`$ per unflipped site. The total divided by $m$ runs continuously between endpoints tending to

```math
 4/9+(5/9)H_2(1/5)\simeq0.84552,\qquad 4/9+(5/9)(H_2(1/5)+4/5)\simeq1.28996 .
```

They strictly bracket $e$, so one may match the exact entropy for each typical mask. All descendants of these substitutes are honest quadratic conditionals under subsequent splits. What fails to follow is that the actual joint law of the original words can be replaced by the substitutes. Neither the KL divergence of the actual sections to these products nor consistency of the different masks has been established. In particular (4) provides **no** upper bound on label cost.

## Comparison and reopening condition

[Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) uses facial covers for inclusion between model families. [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) gives a random list upper bound for a specified channel. Neither prices the best unrestricted leaking component for this single global TV task. Rao–Yehudayoff supplies the independent uniform anti-concentration theorem. The conditional entropy transfer (2), exact internal recursion and failure test for separate capacities address a different operation. The [earlier level lower bound](j20-mix-level.md) implied a positive exponent with no such numerical comparison. Searches of the archive and primary literature on mask entropy, orthogonality and Hamming levels found no direct optimal-rate theorem. Historical priority remains open.

The barrier isolates a missing use of the common quadratic score, or of the full conditional word laws across masks. Reopen for a way to enforce that consistency beyond separate sizes and conditional entropy with local frequencies, or for an exposed affine tile as above. A failure of a sufficient entropy bound at some bounded divergence would not by itself improve the upper rate at TV $`1/8`$.

## Verification

[Python](j20-mix-central-exponent.py) computes the integer roots, checks the mask formula on all 331,776 ordered pairs of a six-site type and all 4,096 masks, and verifies both level equations and rational single-site tables on 51,300 weighted words with crossed anchors. It evaluates the entropy endpoints numerically. The strict margins can also be checked by clearing denominators in the logs and comparing integer powers.

[Lean](j20-mix-central-exponent.lean) checks the scalar child divergence charge, one-step contraction to the root, mixed difference identity and strict thinning inequality after taking fifteenth powers. The pinned toolchain with `--trust=0` reports only `propext`, `Classical.choice` and `Quot.sound` for these four lemmas. The information identities, anti-concentration transfer, geometry and asymptotics remain hand arguments.
