# How many tables survive at half the address length?

**Candidate bound on ambiguity.** Write $`m=2^a`$, $`w=a^2`$, $`k=\lfloor a/2\rfloor`$. Let $`\mathcal F`$ be any nonempty family of binary tables on all $m$ named addresses with the same pattern counts on every set of at most $k$ columns among the $a$ address digits and the $w$ data columns. Then
```math
\log_2|\mathcal F|
= O\!\left(m a^{26/27}(\log a)^2\right)
= o(ma). \qquad (1)
```
The constants are absolute. No independence among the columns, typicality of the profile or repeated member is assumed. We can allow coincident data columns for this upper bound.

In particular (1) holds for the [full signed profile](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile), including the zero, complements, doubled population and all other observations. It precludes the $`\Omega(ma)`$ bits of choice used in the [earlier layout count](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#one-sequence-for-all-layouts-slices-and-radii). It gives no upper bound on the movement needed to interpret an index.

**Idea.** Reveal the data columns of a random member in a fixed order. The earlier columns give linear measurements of the next column. After a column is revealed, its products with digit functions give additional measurements for later columns. Count how much dimension disappears. Two estimates on the central Walsh levels make that count effective even when the remaining uncertainty is spread over many addresses.

## The projections and their losses

Use real Euclidean coordinates indexed by $`x\in\{0,1\}^a`$. Write $`D_f`$ for the diagonal matrix of a vector $f$, $`\circ`$ for entrywise multiplication and $`\preceq`$ for positive semidefinite order. We use that entrywise products preserve positivity, since the product of two Gram matrices entry by entry is the Gram matrix of the corresponding tensor products. In particular either factor can be increased in this order when the other is positive semidefinite. For $`A,B\succeq0`$ the trace of $AB$ is nonnegative by inserting the square root of $A$ and cycling the trace.

Choose a uniform table from $`\mathcal F`$. Fix any prefix of revealed data columns having positive probability. In the next steps all expectations are conditional on this prefix. Let $f$ be the next data column as a zero-one vector, $`\mu`$ its conditional mean and $`\Sigma`$ its conditional covariance. Let $V$ be the span of products of at most $`k-1`$ distinct earlier columns and digit columns together, including the empty product. Let $Q$ project orthogonally onto $`V^\perp`$. Use $`Q'`$ for the new such projection after adjoining $f$.

For each spanning product $v$, the inner product $`v^\top f`$ is the common count with all those bits and the next bit equal to one. Thus $`Q(f-\mu)=f-\mu`$ and $`Q\Sigma Q=\Sigma`$. This step uses simultaneous constraints involving earlier data columns. Also $`Q'\preceq Q`$ for every outcome.

For a digit subset $S$, put $`\chi_S(x)=(-1)^{\sum_{i\in S}x_i}`$. Use the fixed projection
```math
P=\frac1m\sum_{|S|\le k-2}\chi_S\chi_S^\top .
```
Indeed all $m$ characters are orthogonal with squared norm $m$, by pairing addresses differing at a digit where the characters disagree. Each $`\chi_S`$ is a product of $`1-2x_i`$ over its digits. Thus $`Q'D_fP=0`$, since the additional factor $f$ raises the degree to at most $`k-1`$.

Write $`L=\mathbb E[Q-Q']`$ and $`\Delta=\mathrm{tr}\,L`$. For any fixed $`0\preceq H\preceq\Sigma`$,
```math
L\succeq Q(P\circ H)Q. \qquad (2)
```
In fact $`PD_f Q=PD_f(Q-Q')`$. The left side of this identity applied to any vector has norm at most the norm of its projection by $`Q-Q'`$, since $`D_f`$ and $P$ are contractions. Square and average to get (2) using
```math
\mathbb E[D_f P D_f]=P\circ(\Sigma+\mu\mu^\top).
```
In particular, when also $`H\preceq I`$ we have $`H\preceq Q`$ by the support of $`\Sigma`$, so
```math
\mathrm{tr}\big(H(P\circ H)\big)\le \Delta. \qquad (3)
```
Along each sample path the actual projection losses telescope. Hence the sum of the unconditional expectations of $`\Delta`$ over all $w$ stages is at most $m$.

## Two estimates near the middle level

In this section $`0\preceq H\preceq I`$. Write $`h_x=H_{xx}`$ and $`q_x=Q_{xx}`$.

### Squared diagonal entries

We first show, without any covariance assumption, that for all sufficiently large $a$,
```math
\sum_x h_x^2
\le C\log a\ \mathrm{tr}\big(H(P\circ H)\big)+O(m a^{-19}). \qquad (4)
```

Draw $S$ uniformly among **all** subsets of the $a$ digits. Only in this calculation do expectations refer to the random subset. Write $`Z=a-2|S|`$, $`D=\sum_x h_x^2`$ and
```math
F(S)=\mathrm{tr}(H D_{\chi_S}H D_{\chi_S})
=\sum_{x,y}H_{xy}^2\chi_S(x)\chi_S(y).
```
We have $`0\le F\le m`$, since the conjugated matrix is another positive contraction. Each summand on the right is a character of $S$ with a nonnegative coefficient. Orthogonality gives $`\mathbb E F=D`$. The function $Z$ is the sum of the singleton characters of $S$. Thus $`\mathbb E ZF\ge0`$ and $`\mathbb E Z^2 F\ge aD`$, using the $a$ diagonal terms in $`Z^2`$. Also $`\mathbb E[F\,\mathbf1_{|S|\le k-2}]=\mathrm{tr}(H(P\circ H))`$.

Take $`B=\sqrt{40a\ln a}`$. The bound $`\Pr(|Z|\gt B)\le2a^{-20}`$ follows by applying the exponential moment bound $`\mathbb E e^{tZ}=(\cosh t)^a\le e^{at^2/2}`$ with $`t=\pm B/a`$. Since $`|Z|\le a`$, and $`Z\le3`$ on $`|S|\gt k-2`$ for either parity of $a$, we have
```math
\begin{aligned}
aD &\le B\,\mathbb E|Z|F+2ma^{-18}\\[0pt]
   &\le 2B\,\mathbb E[\max(Z,0)F]+2ma^{-18}\\[0pt]
   &\le 2B\big(3D+B\,\mathrm{tr}(H(P\circ H))+2ma^{-19}\big)+2ma^{-18}.
\end{aligned}
```
The last step splits off $`Z\gt B`$ once more. Absorb $`6BD`$ for large $a$ and divide by $a$ to obtain (4).

### Overlap with the remaining projection

When $`H\preceq\Sigma`$ as well, we claim
```math
J=\sum_x h_xq_x
\le C\big(a^{1/3}\Delta + m a^{-5/3}\big). \qquad (5)
```

Take an **even** integer $`b\asymp a^{1/6}`$. Draw a size $s$ uniformly among the $b$ successive integers ending at $`k-2`$, then $S$ uniformly on that layer. Write $`K=\mathbb E[\chi_S\chi_S^\top]`$ for this experiment. We have
```math
K_{xx}=1,\qquad K\preceq C a^{1/3}P,\qquad
\max_{x\ne y}|K_{xy}|\le C a^{-5/6}. \qquad (6)
```

For the middle inequality, $`\binom as\ge c\,m/\sqrt a`$ throughout the band for an absolute $`c\gt0`$. Indeed the central coefficient has this lower bound by Chebyshev applied to a fair binomial with variance $`a/4`$, since a constant mass lies in $`O(\sqrt a)`$ central positions. Each of the $`O(b)`$ successive ratios going out to the band is at least $`1-O(b/a)`$, whose product stays bounded below. Compare each coefficient $`1/(b\binom as)`$ with $`1/m`$ in $P$.

For the last inequality, fix $s$ and let $`u_j`$ be the expected sign on two addresses at Hamming distance $j$. We have $`u_{a-j}=(-1)^s u_j`$,
```math
u_1=\frac{a-2s}{a},\qquad
u_2=\frac{(a-2s)^2-a}{a(a-1)}.
```
These are the averages of one sign and the product of two distinct signs from $s$ negatives and $`a-s`$ positives. Thus $`|u_1|=O(b/a)`$ and $`|u_2|=O(1/a)`$. By taking the squared norm of the average character on this layer,
```math
\sum_{j=0}^a\binom aj u_j^2=\frac{m}{\binom as}=O(\sqrt a).
```
For $`3\le j\le a-3`$ this gives $`|u_j|=O(a^{-5/4})`$. At distance $a$ the signs $`(-1)^s`$ cancel exactly under the equal weighting of an even number of layers. This proves (6).

By (2), $`\mathrm{tr}(Q(K\circ H))\le C a^{1/3}\Delta`$. The diagonal contribution to the left side is $J$. For the off-diagonal contribution use (6) and
```math
\sum_{x,y}|H_{xy}Q_{xy}|
\le\sum_x\sqrt{(H^2)_{xx}(Q^2)_{xx}}
\le\sum_x\sqrt{h_xq_x}
\le\sqrt{mJ}.
```
Consequently $`J\le C a^{1/3}\Delta+C a^{-5/6}\sqrt{mJ}`$. Absorbing half of $J$ gives (5).

## Paying for all the columns together

At each prefix take $H$ to be $`\Sigma`$ with each eigenvalue above one replaced by one. In particular (2) to (5) apply. For any stage quantity $X$, write $`\mathcal T(X)`$ for the sum of its expectations over the $w$ stages, averaging over the corresponding prefixes. So $`\mathcal T(1)=a^2`$ and $`\mathcal T(\Delta)\le m`$. The preceding estimates yield
```math
\mathcal T\left(\sum_x h_x^2\right)=O(m\log a),\qquad
\mathcal T(J)=O(m a^{1/3}). \qquad (7)
```
The first bound alone, by Cauchy-Schwarz over the $`ma^2`$ entries, would still lose the desired saving.

**Trim large diagonal entries.** Set $`\tau=a^{-13/27}`$. Let $U$ be the orthogonal projection onto the span of $`H^{1/2}e_x`$ over coordinates with $`h_x\gt\tau`$, for coordinate vectors $`e_x`$. Put
```math
G=H^{1/2}(I-U)H^{1/2}.
```
Then $`0\preceq G\preceq H`$ and all diagonal entries of $G$ are at most $`\tau`$, since they vanish at the selected coordinates. The trace removed is $`\mathrm{tr}(UH)\le\mathrm{rank}(U)\le\tau^{-2}\sum_x h_x^2`$. Hence
```math
\mathcal T(\mathrm{tr}(H-G))=O(m a^{26/27}\log a). \qquad (8)
```

**Weight the actual loss.** Set $`\eta=a^{-2/27}`$. Let $M$ be the diagonal projection onto coordinates with $`q_x\le\eta`$ at this prefix, $`N=I-M`$, and $`\Delta_M=\mathrm{tr}(ML)`$. Along each path each $`q_x`$ is nonincreasing. Starting with the first time it is at most $`\eta`$, its remaining total decrease is at most $`\eta`$. The mask for the current step is known before revealing the column. Taking expectations gives
```math
\mathcal T(\Delta_M)\le m\eta,\qquad
\mathcal T(\mathrm{tr}(NG))\le\eta^{-1}\mathcal T(J). \qquad (9)
```
For the second inequality sum $`G_{xx}\le h_x\le h_xq_x/\eta`$ on the other coordinates.

Put $`A=P\circ G`$. By positivity, $`0\preceq A\preceq I\circ G\preceq\tau I`$. We also have $`QG^{1/2}=G^{1/2}`$. Insert $`M+N`$ **after** $Q$ and apply the squared Frobenius norm inequality below.
```math
\begin{aligned}
\mathrm{tr}(GA)
&=\lVert A^{1/2} Q(M+N) G^{1/2}\rVert_F^2\\[0pt]
&\le 2\lVert A^{1/2}QM\rVert_F^2
      +2\tau\lVert NG^{1/2}\rVert_F^2\\[0pt]
&=2\,\mathrm{tr}(MQAQ)+2\tau\,\mathrm{tr}(NG)\\[0pt]
&\le 2\Delta_M+2\tau\,\mathrm{tr}(NG).
\end{aligned} \qquad (10)
```
The first term uses that $`G^{1/2}`$ is a contraction, the second that the squared operator norm of $`A^{1/2}Q`$ is at most $`\tau`$. The last step is (2) for $G$. The masks need not commute with $Q$.

Equations (7), (9) and (10) imply
```math
\mathcal T\big(\mathrm{tr}(G(P\circ G))\big)
=O\big(m\eta+\tau\eta^{-1}m a^{1/3}\big)=O(m a^{-2/27}).
```
Apply (4) to $G$ and use Cauchy-Schwarz over stages, prefixes with their probabilities, and addresses. This gives
```math
\begin{aligned}
\mathcal T(\mathrm{tr}\,G)
&\le \sqrt{a^2m\,\mathcal T\left(\sum_x G_{xx}^2\right)}
=O\big(m a^{26/27}\sqrt{\log a}\big),\\[0pt]
\mathcal T(\mathrm{tr}\,H)
&=O\big(m a^{26/27}\log a\big)
\end{aligned} \qquad (11)
```
where the second line adds (8).

## From covariance to bits

Here is the needed entropy bound for one binary vector $f$ of length $m$ under an arbitrary distribution. Write $`h=\mathrm{tr}\,H`$ for its clipped covariance trace and $`\mathsf H`$ for Shannon entropy in bits. Then
```math
\mathsf H(f)\le C\big(h\log a +m a^{-3}\big) \qquad (a\ge2). \qquad (12)
```

To see this, project $`f-\mu`$ onto the eigenspace sum for covariance eigenvalues above one. Its dimension is at most $h$. The residual has expected squared norm at most $h$. In that subspace the projection lies in the ball of radius $`\sqrt m`$. Use a net at distance $`\rho=\sqrt{m/a^4}`$ with at most $`(1+2\sqrt m/\rho)^h`$ points, by packing disjoint balls of radius $`\rho/2`$ around a maximal separated subset. The zero-dimensional case takes one point. The distribution, mean and net are fixed at the given prefix.

Record the nearest point. Add the mean and threshold each coordinate at one half. The two squared errors before thresholding add by orthogonality, so the expected number of wrong bits is at most $`4(h+\rho^2)`$. To bound the entropy of the error mask, compare its law with independent bits of probability $`a^{-3}`$ of error. Nonnegativity of relative entropy gives at most
```math
12(h+\rho^2)\log_2 a + m\log_2(1/(1-a^{-3}))
```
bits. The net index costs $`O(h\log a)`$ bits. The index and error mask recover the word exactly, and $`\rho^2\log a=O(m a^{-3})`$, proving (12).

The chain rule sums (12) over conditional column distributions. Since the whole table is uniform in the family, (11) gives
```math
\log_2|\mathcal F|\le C\log a\,\mathcal T(\mathrm{tr}\,H)+O(m/a)
=O(m a^{26/27}(\log a)^2).
```
This proves (1). The conditioning order is an analytical choice. It imposes no physical query order on an implementation.
