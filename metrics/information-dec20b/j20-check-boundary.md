# Boundary frequencies and the cost of leaving a support

CHECK · `j20-check-boundary` · 20 December 2026 · start `9295267ca`. I confirm [DEPEND (1)–(6)](j20-depend-boundary.md) `f3dbb7244` on the [interior comparison](j20-check-affine-support.md) `ec4c5e07c` and its measurement input. This removes both frequency and support promises for laws uniform within type on a fixed binary block alphabet. It permits arbitrary real quadratic interactions across the positions of each visible component. The LP characterizes sublinear private message bits with vanishing additive slack in worst-request whole-word TV.

I knew the interior proof and the board synopsis. I checked the [finite circuit input](j20-synth-face-witness.md) `ea1f18fe6` and recorded a separate cyclic primitive, midpoint entropy argument and exact location charge before testing. I used a support of lattice index three and attempted to count the same proposal mass repeatedly in the boundary reduction.

## A product on a nonfacial support

Let $S$ be a nonfacial subset of the fixed alphabet $`\Omega`$. For $`P=p^{\otimes n}`$ on $`S^n`$ with positive floor $`s_0`$ there, suppose along a sequence of positive quadratic competitors $Q$ on the entire alphabet the affinity $A$ is $`\exp(-o(n))`$. The constant exponent conclusion extends by continuity to closure. The set $`Q\ge (A^2/4)P`$ within $`S^n`$ has $P$ mass at least $`A^2/4`$. Its complement contributes at most $`A/2`$ to affinity and Cauchy bounds the rest by the square root of that mass.

For this part alone take $`R=\sqrt{PQ}/A`$. Then

```math
 D(R\Vert P)+D(R\Vert Q)=-2\log A=o(n).
```

Hence the prior low-information proof applies to the restriction with half the original cross matrix and arbitrary unary terms. Recover the original cross matrix on the span of the differences of $S$ by doubling the matrix identity, multiplying the measurement factors by $`\sqrt2`$. Keep the original site polynomials and absorb only the actual site diagonal and origin shift. The resulting equality for $`\log Q`$ extends over the **real affine span** of $S$. It uses neither an extrapolation of $`\log p`$ nor an assumption about unspecified on-site values off $S$.

I use the [full-image property](j20-check-cycle-law.md) of the earlier factors. Writing the measurement as $`Z(x)=z_0+\sum_i L_i x_i`$, with signed squared norm $`\langle Z,JZ\rangle/2`$, the sums on any fixed finite input alphabet have covers of log size $`o(n)`$ and radius $`o(\sqrt n)`$. This follows from the sign-image covers by finite linear combinations of indicator vectors with zero allowed, including the residual factors. Knowing only the Gaussian information of the chosen law would leave a gap here. Pigeonhole among these balls to restrict the high-weight words to $G$ with $`P(G)=e^{-o(n)}`$ and a common measurement center $z$.

Nonfaciality gives two equal-length lists $`u_t,v_t`$ with identical sums of every on-site quadratic, the first inside $S$ and the second containing an outsider. For a direct derivation let $B$ have columns consisting of the constant, bit and pair entries. Project the outside columns orthogonally off the span of the inside columns. If their convex hull excluded zero, separating zero would give a strictly negative exposing field off $S$ and zero on it. Thus a convex combination is zero in that projection. Solve the resulting rational linear system with a nonnegative normalized exterior part and unrestricted inside coefficients. A rational solution exists by elimination on the support of a feasible solution. Clearing denominators and moving negative inside coefficients to the exterior list gives the lists, of length $`r\ge2`$. Squaring any affine function vanishing on the first list proves every outsider used lies in its real affine span. The first moments give $`\sum_t(v_t-u_t)=0`$.

## A directed pair and a cyclic primitive

For an active set of $l$ positions let $a$ be a coloring by residues modulo $r$. At position $i$ insert $`u_{a_i+j}`$ in word $j$. Consider only colorings placing all $r$ words in $G$, fixing every other position. Subscripts on lists are cyclic.

A directed pair $`a,b`$ has $`b_i=a_i`$ or $`b_i=a_i+1`$ at every site and differs somewhere. In a family without such a pair the functions indexed by its elements,

```math
 F_a(x)=\prod_{i=1}^l(1_{x_i=a_i}-1_{x_i=a_i+1}),
```

restrict to the identity matrix on the family. Each has zero sum on every coordinate line. Such functions are determined by their values on a subgrid omitting one symbol per coordinate, by induction on the number of omitted symbols in the input. The size bound is therefore $`(r-1)^l`$. No balance of color counts enters this dimension argument. A maximal subset with pair distances at least $`\beta l`$ covers the family by Hamming balls. Choose $`\gamma,\beta\gt0`$ small enough that $`H(\beta)+\beta\log(r-1)+\gamma\lt\log(r/(r-1))`$ in nats. At density at least $`e^{-\gamma l}`$ and large $l$ the separated subset exceeds that size bound. It contains a directed pair with at least $`\beta l`$ moves.

Define the vector primitive $`\Psi(0)=0`$ and $`\Psi(c+1)-\Psi(c)=v_c-u_c`$. It wraps consistently. Instead of recording separate cells by source color and difference, record just the $r$ covering cells of

```math
 W_j(a)=\sum_{i\ \mathrm{active}} L_i\Psi(a_i+j).
```

All these inputs lie in the difference span. There are $`\exp(o(n))`$ joint cells, uniformly in the active set by padding with zeros. At $`l=\Omega(n)`$ and successful density at least $`e^{-\gamma l/2}`$, one cell has density at least $`e^{-\gamma l}`$ in the full coloring space. Take the directed pair there. Starting from $a$, replace precisely the moved positions by the $v$ list with the original colors. The actual change in each word's measurement satisfies

```math
 \Delta_j=\sum_{i:b_i\ne a_i} L_i(v_{a_i+j}-u_{a_i+j})=W_j(b)-W_j(a)=o(\sqrt n).
```

This remains true for coincident rotations and unequal class sizes. The second coloring locates the moves. The first supplies the inputs. The changes sum to zero over $j$, and all on-site contributions cancel in aggregate, including arbitrary fields from fixed exterior positions. For the cross contribution replace each initial $`Z(x^j)`$ by $`Z(x^j)-z`$ in the linear term. The aggregate absolute loss is at most

```math
 \sum_j\left(\|Z(x^j)-z\|\|\Delta_j\|+\|\Delta_j\|^2/2\right)=o(n).
```

This is the common-center operation of [SYNTH (3)](j20-synth-face-witness.md#simultaneous-activation-under-additive-measurements). A huge center is harmless only because the aggregate first-order change at that center is exactly zero.

## Leakage without conditioning away outsiders

Take $`m=\lfloor\alpha n\rfloor`$ and an independent uniform injection of those ordered slots into positions. In each slot split the product of $r$ original letters into a mass $`\tau=s_0^r/2`$ of uniformly colored $u$ columns and a residual. Even a tuple with several identical rotations has activation mass at most $`\tau`$. Reveal locations, active slots and all nonactive letters. The mean successful coloring density is $`P(G)^r`$. The chance of $`l\lt\tau m/2`$ is exponentially small. Low-density configurations with larger $l$ contribute at most $`e^{-\gamma\tau m/4}`$.

In the remaining cases the preceding argument supplies an ordered pair. To price this **existence**, fix only the activation pattern in slot coordinates and union over at most $`r^{2m}`$ candidate pairs. For each fixed pair the moved slots and their outsider slots in each word are fixed before averaging locations. Write $`d_j`$ for the number of outsider slots in word $j$, and $`U_j`$ for the product probability of that word's entries outside the sample. We have $`\sum_jd_j\ge\beta\tau m/2`$. On the candidate success event the high input probabilities and the aggregate bound give

```math
 1\le e^{o(n)}s_0^{-m}\prod_j (Q(y^j)/U_j)^{1/r}.
```

Outside the event the right side still dominates its zero indicator. For each $j$, summing over unsampled letters cancels $`U_j`$. The remaining quantity is at most the $Q$ mass of words whose outsider set is **exactly the image of the designated slots**. The image is a uniform subset of size $`d_j`$. These exact-set events are disjoint for distinct subsets, so

```math
 \mathbb E[Q(y^j)/U_j]\le\binom n{d_j}^{-1}\le(m/n)^{d_j}.
```

The bound holds also for $`d_j=0`$. Hölder on the common probability space costs only the power $`1/r`$. The total last contribution is bounded by $`e^{o(n)}(r^2/s_0)^m\alpha^{\beta\tau m/(2r)}`$. Choose $`\alpha`$ small and fixed to make it exponentially small. The covers and pair selection then operate at a fixed positive fraction of $n$. This contradicts the subexponential lower bound on $`P(G)^r`$. Consequently affinity decays exponentially uniformly at fixed floor. Square-root subadditivity for mixture weights costs at most $`\sqrt K`$. No assumption about the probability of remaining on the support was imposed on $Q$.

## Oscillating frequencies and reservations

Here is an alternative threshold argument for any suspected sequence of failing rows. For each positive integer $j$ record the expected number of letter frequencies in $`(2^{-j-1},2^{-j}]`$. Pass to a subsequence where each expectation converges. The limiting series sums to at most $`|\Omega|`$ by its finite partial sums. Given any small fixed $`\varepsilon`$ choose $J$ so the tail from $J$ is below $`\varepsilon`$. Then choose $`J_n\to\infty`$ slowly on that subsequence so the corresponding finite sums through $`J_n`$ are at most $`\varepsilon+o(1)`$. Except on this much mass, every frequency is at most $`2^{-J_n-1}`$ or greater than $`2^{-J}`$. This works for oscillations and atoms at dyadic endpoints.

Use $`\lfloor\sqrt n\rfloor`$ prefix letters to classify at threshold $`2^{-J-1}`$. Under uniformity given type, sampling without replacement gives maximum frequency error at most $`n^{-1/8}`$ outside vanishing mass. Record the prefix and all locations and values after it outside the identified support. There are $`\exp(o(n))`$ records at this budget. The normalized prefix law on large letters has a fixed floor, and the remaining word frequencies approach it. On good words target mass is thus at most $`e^{o(n)}`$ times the product probability on the unrecorded positions by the reciprocal type size. This comparison is pointwise.

* On a nonfacial record, pin only the listed sites of a positive proposal component. Its conditional word mass upper bounds the original mass there. The conditional quadratic may have arbitrary shifted fields. Leave all unlisted sites unrestricted. The affinity bound against the reference product absorbs every factor $`e^{o(n)}`$ and the subexponential union over labels and records. These pinning events may overlap. Only negligible upper bounds were summed.
* On a facial record, **require** all unlisted sites to be inside its support and also fix their bit totals. This makes a disjoint partition within each label. Keep actual label and record weights. Their sum is at most one, even after ignoring empty or excessive records. No extra restriction on target-typical frequencies is made in the conditional proposal.

For facial records the [interior overlap calculation](j20-check-affine-support.md#a-bounded-inequality-for-all-translated-prefixes) works for these subprobability weights. Add the unused weight as one symbol to bound their entropy by log record and label count plus a constant. Each overlap share is bounded by target mass pointwise and has total at most its record weight. Use the slowly vanishing exponent of the interior proof here, since a fixed tilt could lose overlap. The retained normalized laws have uniformly sublinear divergence, including the explicit small log-reference term. The earlier odds and joint lattice checks supply one sublinear additional reserve at the comparable remaining lengths. Add back recorded letters, project to histograms and fill missing mass. This gives LP error at most word error plus $`\varepsilon+o(1)`$. Choose $`\varepsilon`$ below the proposed positive failure of (1). This proves the criterion by contradiction without requiring a common frequency threshold across all requests.

The largest minimizing budget works for every row by monotonicity. The finite list of facial supports, grid and histogram choices costs polynomially many entries for fixed alphabet before placement. Reserving at most $b$ positions in two roles costs at most $`\sum_{j\le b}\binom nj(2|\Omega|)^j`$ placements, subexponential for $`b=o(n)`$. Uniform placement makes the law exchangeable even when the two roles pin the same letter. The private encoder pays for placement by its index. Thus separate subexponential fits with uniform log count bound and one common menu are equivalent at the stated vanishing slack. A fixed positive gap in (1) forces linear bits even with a sufficiently small fixed extra TV. This does not specify the optimum cost below a prescribed smaller budget.

## Adverse example, comparison and coverage

Use two copies of $`0000`$ and the four letters of Hamming weight three for the first list. Use their bitwise complements for the other. Each bit sum is three and each distinct pair sum is two on either list. The four nonzero inputs form a matrix of determinant $`-3`$. Every integer combination therefore stays in the sum-zero residue modulo three, while every output letter has sum one modulo three. The real affine certificate and directed primitive work unchanged.

[Python](j20-check-boundary.py) checks 32 cases of this example with three or four movers per color, 200-digit-scale common offsets, arbitrary large site fields and differing exterior words. It also checks 775 exact designated-set averages. On six binary sites, counting every subset of outsider positions as a reservation gives 729 incidences for 64 words. Requiring the exact outsider record gives 64. Run `python3.13 -B metrics/information-dec20b/j20-check-boundary.py`.

[Rauh, Kahle and Ay v2, Proposition 8 and Theorem 10](https://arxiv.org/pdf/0906.5462v2#page=7) concern facial supports and circuit equations for membership in a supplied exponential family. [Alon, Theorem 1.2](https://web.math.princeton.edu/~nalon/PDFS/sperner1.pdf#page=2) supplies the directed capacity bound for outdegree $`r-2`$. The comparison checked here charges positive leakage for arbitrary quadratic word interactions. In particular a fixed iid table outside single-site closure needs exponentially many visible components at any fixed TV below one. The nonfacial case follows above. On a facial support, a fixed interior log defect keeps the table separated from the admissible grid. The conditioned grid columns concentrate about their bulk parameters by the polynomial type probability and iid exponential tails used in the [interior check](j20-check-affine-support.md#falsification-controls-and-comparison), and the exceptional fraction vanishes. Membership permits one product component in closure. No growing alphabet, rare-letter rate, learning or priority conclusion is asserted.

[Lean](j20-check-boundary.lean) checks the directed primitive, the weighted disjoint mass inequality and coordinatewise cancellation of the center. Lean 4.19.0 at trust zero with repository Mathlib prints only `propext`, `Classical.choice` and `Quot.sound`. The parent Python and Lean controls replayed. The dimension bound, covering input, leakage argument and asymptotic LP comparison remain hand arguments.
