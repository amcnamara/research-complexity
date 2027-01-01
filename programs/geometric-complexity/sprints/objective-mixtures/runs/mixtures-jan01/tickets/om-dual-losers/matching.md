# A strict saving for spread residual coefficients

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author result on the [direct fixed-winner simplex](../../../../MODEL.md). Keep the [supplied SWITCH body](../om-switch-local/local.md) unchanged, with reversed pair slots, all comparisons and its external zero-function signal premise. The [sign and transfer checks](payment.md) and [terminal representative](conditional.md) apply. All ranks below allow arbitrary real nonnegative factors.

## 1. What is paid

Set $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$, $`L=r(r-1)`$ and $`s=\lceil\sqrt r\rceil`$. By [the transfer (1)](conditional.md#1-bound-and-coverage) at `f7042b78f0331f6d33998cf18176194b7d09e632` and the subsequent auxiliary estimates of [KERNEL (40)](../om-kernel-radial/pools.md) at `c43927edd9bfb8ef6e71f0237a37a4a970a0f112` or [the supervisor (2)](../../reports/2027-01-01-partition.md) at `c6642b843cc5cea8af32bb0dc898f2639032ace9`, the **full table** on this particular $H$ satisfies

```math
             b_*\le(9/4)^r\exp(O(\log^2(r+2))).                     \qquad (1)
```

Here $`b_*`$ minimizes width over $`\gamma\ge1`$. The auxiliary rank on $m$ positions is $`R_m=\mathrm{rank}_+[g(|A\cap W|)]_{A,W\subseteq[m]}`$, where $`g(j)=(j-1)(j-2)/2`$. Its lower bound does not transfer to this body.

**Improvement.** Fix a constant $`0\lt\kappa\lt1`$. For all sufficiently large $r$ there is a single factorization of width at most

```math
                      (9/4)^r\exp(-c_\kappa r)                       \qquad (2)
```

for some $`c_\kappa\gt0`$ on the following collection of vertices. This pays each actual $`G_x(w)+\gamma(h_H(w)-w^\top z)`$ for **all** words and **all** direct rows with one common finite dilation. The restriction is on $z$ only.

Use [the mass, marginal and Fréchet tests](conditional.md#1-bound-and-coverage) on nonnegative dual vectors $y$ in the normal cone $`N_z`$, normalized to $`M(y)=1`$. These vectors are geometric tests only. Put the $2r+s$ labels of lowest frequency $`p_i`$ first, with fixed tie rule. Use any list $R$ obtained by discarding at most $s$ of those labels. Write $`m=|R|`$. Allow any set $U$ of at most $8s$ labels outside $R$. For each such choice write

```math
 c=F_U(y),\qquad a_i=p_i-\sum_{j\in U}y_{ij}\quad(i\in R),\qquad
 B=\sum_{\{i,j\}\subseteq R}y_{ij},\qquad A^\pm=\sum_{i\in R}(\pm a_i)_+ .
```

Take only $y$ satisfying the cheap tests for all these choices,

```math
              c\ge0,\qquad 4A^+\le B+10c .                            \qquad (3)
```

A vertex qualifies if at **each** such $y$ violating a direct sign, there are some $R,U$ and $`W\subseteq R`$ with $`F_{U\cup W}(y)\lt0`$ and the following spread condition. Set

```math
 T=c+A^++A^-+B,\qquad
 D_i=|a_i|+\sum_{j\in R\setminus\{i\}}y_{ij}.
```

For every set $J$ of at most $`\lfloor\kappa m\rfloor`$ labels in $R$ require

```math
                         \sum_{i\in J}D_i\le T/200 .                 \qquad (4)
```

In particular $`\max D_i\le K T/m`$ for a fixed $K$ suffices with sufficiently small $`\kappa`$. Each vertex can use different sets even within its cone.

The only substantive extra requirement is (4). Indeed only mode $01$ can fail. For an inclusion-minimal violation $S$, summing over deletions gives $`\sum_{i\in S}p_i\le2`$, since $`|S|\ge3`$ by the Fréchet tests. Every label beyond the first $2r+s$ has marginal at least $`s/(2r+s)`$ by $`\sum p_i=r`$ and the cap one. Thus at most $`2(2r+s)/s\le6s`$ chosen labels lie beyond them. Even all discarded labels can be included in $U$ at the stated budget. A failure of (4) for one choice does not preclude another choice or another proof.

## 2. A rank saving for one matching

Here a matching $`\mathcal E`$ is a list of disjoint singletons or disjoint pairs of positions. Put $`x_i=\mathbf1_{i\in W}`$ and define

```math
        \Delta(W)=\sum_{e\in\mathcal E}
                   \left(\prod_{i\in e}x_i-3^{-|e|}\right).
```

Fix $`\eta\gt0`$. Restrict the columns of the **exact** subset table on $m$ positions to $`|\Delta(W)|\ge\eta m`$. Uniformly over these matchings its nonnegative rank is at most

```math
                      (3/2)^m\exp(-c_\eta m)                        \qquad (5)
```

for a positive constant and sufficiently large $m$.

Partition the positions into four blocks of sizes within two of $m/4$, without splitting any tested set. This is possible by taking successive groups in an order with each set consecutive, moving cut points to the next boundary if necessary. One block has absolute discrepancy at least $`\eta m/4`$. Assign each column once to such a block. Work first on this block of size $a$ only, writing $W$ for the restriction and $q$ for its size. Consider a pool $P$ with independent fair membership bits $`u_i`$. Use just the tested sets in this block to define

```math
        X(P)=\sum_e\left(\prod_{i\in e}(2u_i-1)-3^{-|e|}\right).
```

**Keep only pools with $`|X|\ge\eta m/8`$.** Conditional on $`P\supseteq W`$, the variables $`2u_i-1`$ are independent with means $`x_i`$. Thus the mean of $X$ is exactly the block discrepancy. The summands remain independent with variance at most one. By Chebyshev, at least half the conditional probability is kept for sufficiently large $m$.

In contrast, weighting every fair draw by $`2^{|P|}`$ has normalizer $`(3/2)^a`$ and gives independent membership of probability $2/3$. Each product then has mean $`3^{-|e|}`$, so the mean of $X$ is zero. The tilted probability of being kept is at most $`2\exp(-\eta^2m/128)`$. Indeed for a single centered summand the second derivative of the log moment generating function is a variance under a further tilt, at most one since the range has length two. Both the value and derivative at zero vanish. Multiply the resulting exponential moment bounds and apply Markov at $`\pm\eta/8`$ with at most $m$ terms.

For each $q$ use $`8(m+1)2^q`$ draws. A fixed column fails to lie in any kept pool with probability at most $`\exp(-4(m+1))`$. For a pool containing a column, [the list estimate](../om-kernel-radial/pools.md#a-bounded-partial-table-with-polynomial-overhead) gives a partial table costing at most $`\mathrm{poly}(m)2^{|P|-q}`$ factors for **all** its assigned columns. Indeed at most $`(1+q+\binom q2)2^{|P|-q}`$ row traces on the pool have at most two hits per column. The [bounded overlap lemma](../../reports/2027-01-01-colours.md#a-general-incidence-calculation) gives a real table equal to one at zero hits, zero at one and two, and in the unit interval elsewhere, at polynomial times this list size. Omit pools of size below $q$.

The expected total cost bound summed over $q$ is at most $`\mathrm{poly}(m)(3/2)^a\exp(-\eta^2m/128)`$ by the tilt. Markov at four times this bound and a union bound over columns give one successful family at that cost. Assign each column to one kept pool. This extends the [random pool accounting](../../reports/2027-01-01-partition.md#2-one-finite-family-works-for-all-columns) to an event with small tilted probability but large conditional probability. No random error remains.

To restore all hits, let $h$ be the partial entry on the first block, $j$ its hits and $t$ the remaining hits. Use the [exact identity (4)](../../reports/2027-01-01-colours.md#2-exact-losses-from-bounded-overlap)

```math
     g(j+t)=h g(t)+(g(j)-h)+(j-1+h)t+(1-h)\binom t2 .
```

The terms are nonnegative by the three specified values and the unit cap. The first uses the partial width times $`R_{m-a}`$. The remaining terms use at most $`2^a(1+m+\binom m2)`$ factors by indicators of first-block rows. Since $`a\le m/4+2`$, this cost is exponentially smaller than $`(3/2)^m`$. Combining the four assignments and absorbing $`\exp(O(\log^2 m))`$ proves (5).

## 3. From a violation to a matching at a true contact

At actual mixtures (3) holds. For the second inequality let $I$ be the positive-demand labels in $R$, those with $`a_i\gt0`$. On a mask hitting $U$ the contribution to their summed demand is nonpositive. On a mask missing $U$, write $j$ for the hits in $I$. Its demand is $j$, and $`4j\le\binom j2+10`$ follows from $`(j-4)(j-5)\ge0`$. On that mask the contribution to $c$ is one. Averaging proves the inequality. More generally (3) implies a margin at independent inclusion of probability $1/3$,

```math
          \mu=c-(A^+-A^-)/3+B/9\ge (2/99)T.                          \qquad (6)
```

Use $`(B+10c)/11\ge4A^+/11`$ and collect terms. A negative $`F_{U\cup W}=c-\sum_{i\in W}a_i+\sum_{e\subseteq W}y_e`$ therefore gives

```math
       \sum_i a_i(x_i-1/3)+\sum_{\{i,j\}\subseteq R}y_{ij}(1/9-x_ix_j)
                           \gt (2/99)T .                             \qquad (7)
```

Crucially, the matching choices can use only the terminal bits and the prescribed slots $R,U$. No extra real data can be assumed available at a contact. Use the [genuine copy](conditional.md#3-one-representative-at-termination) there. Take the first index $j$ for which the tuple

```math
           L(c,a_i,y_e)_{i\in R,\ e\subseteq R}
```

evaluated on $`v_j`$ is nonzero. Use homogeneous $M$ in $c$ here. The tuple consists of a single constant coordinate, one per label and one per pair. The index exists because the original tuple is nonzero and termination gives a linear expansion. Scale the true tuple without $L$ by $`L P_j/A_j`$ and denote its coordinates and total by the same symbols. By the residual identity the resulting tuple differs from the integer tuple in total absolute error at most

```math
             d(L+4r+2)/C\lt1/1000 ,
```

where $`P_j=\prod_{l\le j}q_l`$ and $`C=2(8H_*+1)`$, $`H_*=2dU_0`$, $`U_0\ge(n+2)^2`$. Indeed the pair terms of $c$, cross terms of $`a_i`$ and pairs within $R$ use disjoint sets of coordinates. The marginal terms use at most two incidences per pair in total, and the mass term uses coefficient two. Each residual coordinate divided by its incoming scale is bounded by $1/C$. Hence $`T\ge999/1000`$. The integer pair entries are nonnegative since the scaled real ones are.

Compute loads on the integer tuple and remove the $`\lfloor\kappa m\rfloor`$ labels of largest such load from **the discrepancy sum only**. Omit all terms involving them. The sum of those integer loads is at most $`T/200+1/1000`$ by (4). For this error estimate an internal pair is counted twice and the earlier bound still holds with $2L$ replacing $L$, since $`d(2L+4r+2)/C\lt1/1000`$. All the labels remain present in the exact subset table. Write $D$ for the largest remaining integer load on terms not omitted. For $`K=\lceil4/\kappa\rceil`$ we have $`mD\le K T`$ by summing the original integer loads, whose total is at most $`2T+1/1000`$. The remaining sum in (7) on integer entries is positive, so $D$ is positive.

Put $`M_1=1000K`$ and round each remaining absolute weight down to a multiple of $`D/(mM_1)`$, retaining its sign. The total extra error is at most $`mD/M_1\le T/1000`$. By (7), after all errors the discrepancy still exceeds $T/100$. View each unit of multiplicity as a singleton or pair. Maximum incidence degree is at most $`mM_1`$. At most $`2mM_1`$ colours suffice for disjointness within each colour, since a new pair conflicts with fewer than that many earlier units. Split each colour into positive singleton, negative singleton and pair classes. Within a class the contribution is $`\pm\Delta(W)`$ times the rounding unit. One of at most $`6mM_1`$ classes therefore satisfies

```math
                  |\Delta(W)|\gt m/(1000K) .                         \qquad (8)
```

Otherwise the rounded discrepancy would be at most $`6 Dm/(1000 K)\le6T/1000`$. This is the promised matching. All these comparisons, integer operations and fixed-order colour choices on polynomially many units have polynomial-size Boolean descriptions for fixed $`\kappa`$. Allow empty classes for zero tuples or zero remaining loads, which cannot occur in the contradiction.

## 4. Exact contact lift and simultaneous pricing

Use [the same terminal systems and allowances](conditional.md#4-imposing-the-test-in-one-cone) for every copy and length. Keep (5) of that note and its scale $`a=A_h`$. In place of the threshold lists use the following constraints on that representative $Y$.

* The order of the marginals, including ties, is determined by first nonzero pairings of the retained vectors. Indeed the integer forms $`L(p_i-p_j)`$ satisfy the stated norm bound. Ranks in this order determine the first $2r+s$ positions. Include all discard sets and prescribed $U$ as indices of positions, with $`\exp(O(\sqrt r\log r))`$ choices in total. Test (3) at $Y$, using nonnegative upper bounds on the positive parts. Because $`4A^+\le B+10c`$ is the list of linear inequalities with $`4\sum_{i\in I}a_i`$ on the left for every $`I\subseteq R`$, it too holds at the true $y$ whenever forced at $Y$. Indeed after multiplying by $L$ each such homogeneous comparison has one-norm at most $`10d(L+4r+2)\le H_*`$, so the signs agree.
* Use the matching classes just proved, including all fixed choices of $R,U$. In each class permute the actual labels into a canonical order with the tested singletons or pairs first. There are only polynomially many templates by size and kind. Conditional activation by scaled Boolean outputs, using the [bit and product bounds](conditional.md#4-imposing-the-test-in-one-cone), costs at most a polynomial factor. In particular a template with activation zero can use zero variables and allowance a constant times its missing scale, in addition to the existing error allowance. At true bit endpoints its active instance has the exact permutation. Use (5) of this note at $`\eta=1/(1000K)`$ on that template.
* Impose the nonnegative factor equations on $`F_{U\cup W}(Y)`$ for all tested $W$ as in (6) of the terminal proof. These left sides use only the constant $`F_U(Y)`$, the $m$ signed demands on $Y$ and the pairs in the permuted order. For an actual mask missing $U$ the required entries are precisely the restricted subset table entries. A mask with $`j\ge1`$ hits in $U$ contributes $`g(j)+(j-1)t+\binom t2`$ at $t$ further hits, needing only $`1+m+\binom m2`$ additional nonnegative factors. Average over actual masks and scale by $a$ to obtain the witnesses at $`Y=a w`$. Take a basis of equations before relaxing, costing at most twice the sum of the factor count and the number of left-side coordinates. This accounts for all paid inequalities.

As in the terminal proof, the actual finite cell vertices with zero allowance and nonzero scale have the required representatives regardless of success on other copies. Otherwise zero scale is trivial or a finite common error multiplier suffices. Interpolation within the cells retains every actual row at exact height. No positive lower bound on the scales over the simplex is used.

At contact with a qualifying vertex, the genuine terminating copy forces the error to vanish. At zero all signs hold. At any nonzero contact normalize by $M$, so (3) holds by the sign transfer. A violation would force a class from (8), and the same negative $`F_{U\cup W}`$ at $Y$ by the direct sign bound. Its active equation has nonnegative right side, a contradiction. Therefore [the contact criterion](contact.md#1-an-exact-contact-condition) supplies fixed column multipliers at one dilation on all retained vertices. The number of systems, including the choices of $U,R$, is subexponential. Since $`2r\le m\le2r+s`$, the saving in (5) absorbs all overhead and gives (2).

## 5. A test on strict losers

Take $r-3$ fixed core labels. From $m=2r+3$ remaining labels choose three more. Fix $W$ of size $`\lfloor m/3\rfloor`$. Let $w$ be the average of the two uniform laws on triples hitting $W$ respectively once and twice, and $w_0$ the uniform disjoint law, always with the same core. Use only the fixed linear contrast of these actual rows,

```math
             y=(1+\epsilon)w-\epsilon w_0,\qquad
             \epsilon=1/(100m^2).
```

The disjoint triples affect only the outside pair class among the remaining pairs. Each outside pair has reading $`((1+\epsilon)/2-3\epsilon)/\binom{m-|W|}2`$, positive. Core pairs have value one, and core incidences reproduce the nonnegative marginals. Thus $y$ is nonnegative, has maximum one and $`M(y)=1`$. With $U$ empty, on the remaining labels $`A^+=B=3`$, $`c=1`$, and $`D_i=3p_i\le20/m`$ for sufficiently large sizes by the two layer frequencies. But $`F_W(y)=-\epsilon`$.

Take any vertex incident at this $y$. The [first-digit diameter estimate](refit.md#1-geometry-of-the-first-comparison-signals) at `d24b6a8278575f5daf80445000cbb2f88f99647e` applies under its additional stated premise. On the entire nonnegative part of its normal cone, normalized by maximum coordinate one, each coordinate differs from the displayed contrast by at most $`2/d^{2d}`$. This changes the loss by less than $`\epsilon/2`$ for large $r$ by the polynomial coefficient sum. It also changes $T$ and every load by less than $`1/m^2`$, by the same bound and the triangle inequality. Renormalizing by mass does not alter the load ratios or signs. Every such vertex loses strictly on every actual mixture. The core remains above all other labels in the marginal order, so discarding the extra $s-3$ core positions leaves exactly the indicated $R$. Condition (4) holds throughout with, for example, $`\kappa=1/1000`$. Thus the family includes actual strict losers at violations tending to zero and at the central subset density. The test does not assert a lower bound on their cost or a rate saving for every strict loser.

## Verification and first missing implication

[Matching.lean](Matching.lean) proves the integer mask inequality, numerical margin, rounding margin, averaging step, conditional bit identity, centered pair mean, tilt identity and pin shift. Eight declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](matching.py) cover 4,090 columns with conditional pool means, tilted tails through ten positions, 7,591 coefficients at the prescribed triple contrasts through $r=48$, and 15,376 pinned identities. They test neither graph internals nor a full lift. The probabilistic rank argument, lift, asymptotics and cone coverage are hand deductions. The external signals and the rank inputs in section 1 retain their sources' qualifications.

Program and history comparisons included matching discrepancy and pool weights. The history index reported staleness. The academic comparison for partial unique disjointness included arXiv `2607.27014` and DOI `10.48550/arXiv.2607.27014` with the [earlier comparison's coverage limits](conditional.md#5-scope-and-checks). The changes here are the discrepancy-restricted rank estimate and its geometric use on the supplied body. Priority and independent review remain open. In particular concentrated coefficients can carry the margin on a short list of labels. A bound for such a list at a single step would still have to pay the tests after conditioning on its chosen subset. The argument gives no polynomial width on the entire body.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/matching.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Matching.lean")
node graph/github_math.cjs "$d/matching.md"
```
