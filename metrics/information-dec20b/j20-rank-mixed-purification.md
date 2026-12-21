# Fixed operator Schmidt rank can require stretched exponential approximate purification

RANK · `j20-rank-mixed-purification` · 21 December 2026 UTC · start `5f7fea49d`. Hand proof with partial formal and finite checks. Independent review and priority open.

## Statement

For arbitrarily large $N$ there are density operators $`\rho_N`$ on ordered chains of $N$ qubits with **operator Schmidt rank at most 256 at every prefix cut**, for which

```math
 \inf_{\sigma}\tfrac12\|\rho_N-\sigma\|_1\ \longrightarrow\ 1,
 \qquad \dim(\text{persistent memory})\le 2^{cN^{1/22}}
 \qquad (1)
```

for an absolute $`c\gt0`$. The infimum is over sequential generators of $`\sigma`$ in that order. Thus a polynomial in length fails at trace distance $`1/8`$. We allow knowledge of the entire target, arbitrary precision and different channels at every position and horizon. All persistent classical control counts by direct sum. Fresh local environments may be arbitrarily large. There is no external shared seed or reuse of emitted systems.

Equivalently the competitor admits a pure extension by one extra register per qubit, with Schmidt ranks across the enlarged prefix cuts bounded by the stated dimension. Indeed locally dilate each channel with an environment left at that site. Absorb initialization at the first site and leave the final memory at the last. Conversely the right Schmidt supports of such a vector embed isometrically into the next enlarged site tensored with the next support, giving the successive channels. This is the open-chain construction of [Schön et al., Section II B](https://arxiv.org/pdf/quant-ph/0612101v1#page=3), also used in the [local flag analysis](../information-dec20/i20-synth-realization.md). The operator Schmidt rank is the least number of arbitrary product **operators** adding to the given density across a cut. No positivity of the summands is imposed. Successive exact matrix factorizations give the corresponding open-boundary matrix product operator.

The obstruction already holds on a single cut of a block of size $`O(m)`$ at inverse polynomial accuracy, with required purification Schmidt rank above $`2^{m/32}`$. It uses the entire purifying vector, including the environments. It does not lower bound the Schmidt number of a mixed state, which would allow a mixture of many separately low-rank vectors. We repeat independent blocks to obtain (1).

## A phase estimate

Write $`H=2^h`$. On two registers of $h$ qubits each put the diagonal unitary

```math
 C_h |x,y\rangle=(-1)^{x\cdot y}|x,y\rangle .
```

Each party also holds arbitrary private registers. For a vector $v$ of Schmidt rank at most $d$, let $`p_x,q_y`$ be its two marginal squared masses on the designated registers. Use parameters $`K\ge0`$, $`w\ge0`$ and let

```math
 e=\sum_x(p_x-Kw/H)_+ + \sum_y(q_y-Kw/H)_+ .
```

For any orthogonal projection $P$ of rank at most $b$ on one whole party, with identity on the other,

```math
 \|P C_h v\|\le \sqrt e+
 \sqrt w\left(\sqrt d\,H^{-1/8}+\sqrt b\,d K H^{-3/8}\right).
 \qquad (2)
```

First apply diagonal local contractions scaling each row and column down to its cap whenever needed, using the original masses. The lost squared norm is at most $e$ by $`1-a^2b^2\le(1-a^2)+(1-b^2)`$ for contraction factors. The squared norm of the difference is no larger, and Schmidt rank does not increase. The case $`w=0`$ follows already. Divide the clipped vector by $`\sqrt w`$.

In a Schmidt decomposition drop coefficients $`s\lt H^{-1/8}`$ at vector cost at most $`\sqrt d H^{-1/8}`$. For each remaining term $`s\,a\otimes b'`$ the slices of both unit vectors at any one letter have norm at most $`\sqrt{K/H}/s`$ by the marginal bounds and orthogonality on the other side. Its coefficient matrix after applying $`C_h`$ factors as the sign matrix sandwiched between maps with these slices as disjoint columns and rows, times $s$. Its operator norm is at most

```math
 s\cdot\frac{K}{Hs^2}\sqrt H\le K H^{-3/8}
```

by orthogonality of the sign rows. Sum over the terms and use that the Frobenius norm of the projected matrix is at most $`\sqrt b`$ times its operator norm. This proves (2), including complex private registers. Local unitaries **after** the phase are allowed by rotating $P$.

## The block

Put $`L=9m+1`$, $`\alpha=1/(4L)`$. There are two arms $`a\in\{l,r\}`$ with clock positions $`t=0,\ldots,L-1`$ on each. The two zero positions are joined, so the graph is a path with $`2L`$ vertices. Use a one-hot clock on $`2L`$ qubits in path order, on Alice's side. Operators specified on the legal clock space are extended by zero elsewhere. Alice also holds a selector qubit and three registers, two scratch registers of $m$ bits each and one data register of $`8m`$ bits. Bob holds the corresponding three registers. Use contiguous registers, with all Alice sites first. Write $`D=2^{20m+1}`$ for the nonclock dimension. Let $X$ be the selector bit flip and put

```math
 Z=X C_{8m},
```

using the data pair for the phase. Denote the projections for an involution $B$ by $`\Pi_s(B)=(I+sB)/2`$ for $`s=\pm1`$. Use signs $`s_l=1,s_r=-1`$.

In common coordinates at the central edge take the graph Laplacian tensored with identity. At each outer endpoint add the diagonal clock block

```math
 -\alpha\Pi_{s_a}(Z)+\Pi_{-s_a}(Z).
 \qquad (3)
```

Call the resulting operator $`H_0`$. It is positive. In each sign sector the path difference energy plus the squared norm at the positive endpoint bounds the squared norm at the other endpoint divided by $`2L`$, by telescoping and Cauchy–Schwarz. This pays the negative endpoint. The trace is $`D W`$, with $`W=4L-2+1-\alpha`$.

The physical operator is $`H=U^\dagger H_0 U`$ for a clock-controlled unitary with blocks $`U_{a,t}`$ taking physical coordinates to the common ones. These blocks are specified so that the **edge** updates remain simple. Start with $`U_{a,0}=I`$ and multiply on the right at each outward step.

1. For the first $m$ edges use the same gate on scratch pair $a$. It cyclically shifts each of those two registers by one place and applies a controlled sign on the two first bits. After $m$ steps this is $`C_m`$ on that pair.
2. For the next $`8m`$ edges shift the data pair in the same way, applying the first-bit phase only for selector value one. After a full cycle this is the selector-controlled $`C_{8m}`$.

Thus $`U_{a,L-1}^\dagger Z U_{a,L-1}=X`$. The endpoint blocks now act on the selector alone. Each outward off-diagonal block equals minus the single gate for that edge, with its adjoint in reverse. The central link uses identity. The target block is $`\rho=H/(DW)`$.

**All cuts.** The legal-clock identity has operator Schmidt rank at most two. Write the diagonal as twice this identity tensored with identity plus two endpoint corrections, each a product across sites. The central link and its reverse are two products. For each of four outward gate types and each orientation, the sum of the clock matrix units has rank at most three across any cut. The edges entirely on one side have vacuum on the other and at most one edge crosses. A cyclic shift of a contiguous register has rank at most four since one bit travels in each direction across an internal split. Only one register can be split. The diagonal sign gate is identity minus twice a product projector, including with the selector control. Multiplying the bounds and adding the types gives at most $`2+2+2+8\cdot3\cdot4\cdot2\le256`$. This prices cuts inside the clock and data as well as the central Alice–Bob cut.

## Two sums in any purification

Suppose $`\sigma`$ is within trace distance $`L^{-10}`$ of $`\rho`$ and has a purification of Schmidt rank $`d\le2^{m/32}`$ across Alice and Bob with their respective local environments. Scale this vector by $`\sqrt W`$, and take its clock slices $`f_{a,t}`$ at legal positions, each still of rank at most $d$. We do not require the illegal part to vanish. The scaled reduced operator differs from $`H/D`$ in trace norm by at most

```math
 \eta=2W L^{-10}\le 8L^{-9}.
```

All subsequent identities on the physical systems have identity on the environments. Set

```math
 v_{a,t}=U_{a,t} f_{a,t},\qquad v_a=\sum_t v_{a,t}.
```

Taking one slice is a contraction. The map taking the sum on one arm has norm $`\sqrt L`$. Consequently $`\|f_{a,t}\|^2\le 2+\eta`$ and

```math
 \left|\langle v_l,v_r\rangle+1\right|\le L\eta,
 \qquad
 \left|\|\Pi_{s_a}(Z)v_a\|^2-\frac{1-\alpha}{2}\right|\le L\eta .
 \qquad (4)
```

Indeed in common coordinates the only connecting edge gives $`-I`$. Summing an arm against itself cancels every interior edge, leaves one identity from the central link and adds (3). Both sign projections have trace $`D/2`$. These tests are on the scaled reduced operator, so the error follows by trace duality even for the off-diagonal test.

We will construct one local orthogonal projection $`P_l`$ on Alice and one $`P_r`$ on Bob satisfying

```math
 P_l v_r=v_r,\qquad P_r v_l=v_l,\qquad
 [P_a,Z]=0,\qquad
 \left|\langle P_a v_a,Z P_a v_a\rangle\right|=o(L^{-1}).
 \qquad (5)
```

They commute with each other. Thus $`\langle P_l v_l,P_r v_r\rangle=\langle v_l,v_r\rangle`$. On the other hand

```math
 \|P_a v_a\|^2
 \le 2\|\Pi_{s_a}(Z)v_a\|^2+
 \left|\langle P_a v_a,Z P_a v_a\rangle\right|
 \le 1-\alpha+2L\eta+o(L^{-1}).
```

Cauchy–Schwarz contradicts (4) since $`\alpha=1/(4L)`$. It remains to prove (5). Both the use of different local parties and the preservation of the opposite vector are essential to this argument.

## Construction of the projections

For arm $l$ the projecting party is Alice. For arm $r$ it is Bob. Write $z$ for the computational label on that party's data register and the **other** scratch register. Write $x$ for the label on its own arm's scratch and $y$ for that scratch on the opposite party. The projector $`P_a`$ is controlled on $z$, acts identically on the selector, and on each fiber acts on the $x$ register together with that party's entire environment.

At fixed $z$ its range on this fiber is the span of local vectors needed by the opposite arm's transported slices, taking the selector components separately on Alice. More explicitly, first perform just the local cyclic permutations in each opposite slice. This preserves rank at most $d$. At fixed $z$ and, on Alice, fixed selector, restricting the local Schmidt vectors gives at most $d$ vectors per such choice. The remaining diagonal gates of the opposite arm do not involve $x$. At these fixed labels they act solely on the other party, since on Bob's fibers the selector itself is on the other party. Thus the projector onto the indicated span has fiber rank at most $`2Ld`$, and it fixes every opposite transported slice. The definition makes $`P_a`$ commute with $Z$, since it preserves the computational data and is independent of the selector.

### Outer part of the arm

For $`t\gt m`$ the transport contains the complete scratch phase $`C_m`$. Move all local cyclic permutations to act first, leaving the phases diagonal. At fixed $z$ the remaining data phase acts solely on the opposite side when projecting on Bob. When projecting on Alice, split also by selector value, so this statement again holds. The other gates therefore do not change the projected norms on these slices. Denote the list of fixed labels, including this selector split when used, by $j$. Apply (2) to each restricted vector after the permutations, with $`h=m`$, $`b=2Ld`$, $`K=2`$ and $`w_j`$ the probability of $j$ under uniform nonclock bits.

Here and in the next estimate the physical clock diagonal target block divided by $D$ is bounded above by $`2I/D`$, also after local permutations. In the actual scaled candidate, the total excess for the joint labels $`(j,x)`$ above $`2w_j/2^m`$ is at most $`\eta`$. This is the trace test on the set of offending cells at that clock position. The same holds for $`(j,y)`$. Thus the two excesses in (2) sum over the slices to at most $`2\eta`$, regardless of how many values of $j$ have tiny mass. Every restriction is local and preserves the rank bound. Taking the Euclidean sum over $j$, using $`\sum_j w_j=1`$, gives

```math
 \|P_a v_{a,t}\|
 \le \sqrt{2\eta}+\sqrt d\,2^{-m/8}
      +2\sqrt{2Ld}\,d\,2^{-3m/8}
 \le \sqrt{2\eta}+2^{-\Omega(m)} .
 \qquad (6)
```

### Inner part of the arm

For $`0\le t\le m`$ there is no data gate. Each $`v_{a,t}`$ has rank at most $`2^m d`$ since the partial scratch phase is a sum of at most $`2^m`$ products by expanding on one scratch label. Clip the two **data** marginal masses of this vector to $`2/2^{8m}`$ as in (2). Each excess is at most $`\eta`$ by the same clock test. Denote the result by $`u_t`$, so $`\|u_t-v_{a,t}\|\le\sqrt{2\eta}`$. Define

```math
 u=P_a\sum_{t=0}^{m}u_t,\qquad d'=L\,2^m d.
```

This vector has rank at most $`d'`$. Its data marginal masses are bounded by $`2L^2/2^{8m}`$ on both sides, by the triangle inequality in each letter and commutation of $`P_a`$ with the data measurements. In particular $`\|u\|\le\sqrt2 L`$. Apply (2) with $`h=8m`$, $`w=1`$, $`K=2L^2`$, rank and projection rank bounded by $`d'`$, and test the projection of $`Zu`$ onto the Alice Schmidt support of $u$. In this test the output projection is chosen to contain $u$, and the extra $X$ in $Z$ is a local output unitary. Hence

```math
 |\langle u,Z u\rangle|
 \le \sqrt2 L\left(\sqrt{d'}\,2^{-m}
              +2L^2(d')^{3/2}2^{-3m}\right)
 =2^{-\Omega(m)}.
 \qquad (7)
```

The norm difference $`\|P_a v_a-u\|`$ is at most $`L(\sqrt{2\eta}+2^{-\Omega(m)})`$ by (6) and clipping on the inner part. Both vectors have norm $`O(L)`$, so the expectation changes by $`O(L^2\sqrt\eta)+2^{-\Omega(m)}=o(L^{-1})`$. This gives (5) uniformly in the environments and proves the single-block claim.

## Repetition and the resource being separated

Take $`J=L^{21}`$ independent blocks in sequence. The target operator Schmidt rank at a cut inside one block is bounded by that block's rank, since the remaining factors lie entirely on one side or the other. Block boundaries have rank one. For any sequential rival of the stated block width, perform an adaptive binary measurement on each finished block. Conditioned on an earlier outcome path of positive rival probability, its entering memory is a density of the same dimension. Its next block thus has a purification of the allowed width, by local dilation starting from this density. The target conditional block is always fresh on target-positive paths. On every common positive path choose a binary test attaining their trace distance by the positive part of the difference. This is one measurement tree for the two states. One-sided paths contribute zero to classical affinity. The tests can be chosen for the given rival and use no feedback to its channels.

At each common node the affinity of the two binary laws is at most $`\sqrt{1-L^{-20}}`$ by Cauchy–Schwarz on sums and differences of square roots. Summation from the leaves gives full affinity at most $`(1-L^{-20})^{J/2}\le\exp(-L/2)`$. Classical TV is at least one minus affinity and is bounded above by the original trace distance. Since $`N=J(2L+20m+1)=\Theta(m^{22})`$, this proves (1) for sufficiently small $c$. One can also pad with pure product qubits after the largest complete construction.

**A control on the lower bound.** In common coordinates fix all data and scratch bits in the computational basis and the selector in the $X$ basis. The clock operator in each such sector is positive. Decompose it into pure clock vectors and return to physical coordinates. At each of the $`2L`$ times the inverse permutations and signs leave a product vector, since the selector merely acquires a phase on one component. This gives a mixture of vectors of Schmidt rank at most $`2L`$ across **every** cut. The same bound holds after tensoring blocks in sequence. Thus a mixture label stored for free would change the conclusion. The positive-effect test over Schmidt number in [Johnston and Kribs, Proposition 4.5](https://arxiv.org/pdf/0909.3907v4#page=8) cannot give this exponential lower bound. Here (5) is chosen against a whole purification.

## Comparison and limits

* [De las Cuevas, Schuch, Pérez-García and Cirac, Result 2](https://arxiv.org/pdf/1308.1914v3#page=3) ([NJP 15, 123021](https://doi.org/10.1088/1367-2630/15/12/123021)) already exhibit unbounded **exact** purification rank at bounded operator rank for classical diagonal states. [Section 4, Result 4 and (33)](https://arxiv.org/pdf/1308.1914v3#page=6) give a polynomial-in-the-operator construction of order $k$ costing up to $`1+r+\cdots+r^{k-1}`$ at fixed operator rank $r$, with error testing the spectrum including multiplicities. The [eigenbasis method](https://arxiv.org/pdf/1308.1914v3#page=8) uses low ordinary matrix rank. Here all purifications are allowed, including ones unrelated to the eigenbasis. In a single block the sector path test gives strict positivity on the entire legal space, hence matrix rank $`2LD`$. The normalization and small eigenvalues matter in trace norm.
* The [diagonal repair bound](../information-dec20/i20-rank-repair.md) `e5d5f17d9` gives a polynomial label **existence** bound at fixed error for diagonal laws of fixed prefix rank. Indeed its norm-net argument works over real coordinates with exact choices. Erasing a local copy of the emitted letter makes such a classical sampler emit a diagonal density. For a nondiagonal target, measuring one product basis can lose the off-diagonal clock tests in (4). The [coherent extrapolation estimate](j20-rank-coherent-extrapolation.md) `59347364d` starts from physical homogeneous channels and bounds distinguishability from short experiments. A signed operator train lacks its completely positive update premise. Neither comparison permits restricting the rival here to a scalar wavefunction or a specific root.
* [De las Cuevas, Drescher and Netzer, Theorem 2](https://arxiv.org/pdf/1903.05373v4#page=9) give positive factors at Hermitian bond two. Our larger constant does not identify a minimal bond. [Jain, Wei, Yao and Zhang, Theorem 8](https://arxiv.org/pdf/1405.6015v3#page=6) characterize approximate bipartite generation by optimizing over purifications at a fidelity tolerance. The single-block proof provides a lower bound with this freedom, at inverse polynomial trace accuracy. It is the sequential composition that gives fixed whole-state error. A constant-error lower bound for an isolated cut does not follow.
* The [SYNTH comparison](j20-synth-purification-prior.md) `232af9439` records additional hypotheses in entropy and approximate tensor results. The (2)–(7) obstruction also requires large tails at the block cut of **each** exact purification. If its squared Schmidt tail beyond $d$ were at most $`L^{-20}`$, normalized truncation would have pure trace distance at most $`L^{-10}`$ by the inner product formula. Partial trace contracts distance. This contradicts the block bound. The earlier expectation that simultaneous truncation of the canonical root might suffice fails already here.

The comparison is for an open chain with a supplied order. Changing the order or allowing an uncharged global classical mixture is outside (1). I found no matching fixed-error theorem in the above references. This is a bounded prior comparison, with no priority claim.

## Reproduction

From the repository root run `python3.13 -B metrics/information-dec20b/j20-rank-mixed-purification.py` with NumPy. Eleven rational endpoint pivot chains and 174760 finite cyclic products check positivity and the accumulated phases. A reduced register example with one data pair and two scratch pairs has numerical party-cut rank four and checks the transported arm identities. Ten complex controls check the opposing fiber projections and strict norm decrease. Another 84 test clipping and the phase estimate. The small systems test identities, not the asymptotic conclusion.

The [Lean file](j20-rank-mixed-purification.lean) checks the scalar path energy, two-sided clipping, sign-sector inequality and final contradiction with standard axioms at trust zero. Run from `lean/` with the project's pinned dependencies on `LEAN_PATH` and `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-mixed-purification.lean`. Schmidt decomposition, projection construction, perturbation bounds, widths and adaptive repetition remain hand arguments.
