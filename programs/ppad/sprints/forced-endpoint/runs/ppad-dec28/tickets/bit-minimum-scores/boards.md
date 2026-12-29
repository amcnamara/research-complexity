# Two boards, replacement and the parity error

## What is observed and charged

Use the [same protocol](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#from-observations-to-a-fixed-cube). There are at most $n$ marks among $`4^n`$ possible addresses. Membership probes are the only access to the marks. Deterministic preparation prints both questions before either answer. Each bit tests positivity of the literal right-half charge. The [exterior, sign agreement, radius coverage and actual face cap](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#geometry-and-signs) hold for each board on every placement. A threshold must answer correctly with any valid supplied full face. Preparation pays to produce any such data. Only the two bits are returned, with no external advice through the choice of face. Decoding can use the whole setup and probe membership again. The four branches, even counterfactual ones, are clocked. Answers outside the board promise are free.

Charge the full print, addresses, headers and supplied data. Count both halves and all cancellations. Let $q$ bound probes to inspect a single padded face address, including setup, supply, its three labels, half and orientation. Invalid addresses give zero. Every actual address has one padding. Let $Q$ include setup on the empty input and all four subsequent empty-input decoding branches together. Gate sharing and reuse of all observed data are allowed. The following construction uses polynomial-length nonuniform advice chosen once per size. There is no online randomness.

## The two signs

Use [the precision sample](precision.md) and the [thresholds](oscillation.md) with $`s=n^{1/80}`$, $`U=s^{23}`$, $`k=\lfloor s^{22}\rfloor`$, $`D=4\lfloor k/4\rfloor`$ and $`\Lambda=s^{44}=n^{11/20}`$. Put

```math
 M=n^d,\qquad L=\sum_{j=0}^d n^{d-j}S_j,\qquad
 R=M^2N_X,\qquad J=L^2,\qquad y=J/R=Z_X^2.
```

These are counts at the same $X$. The tests use only the integer expressions. The following odd factors resolve every tie, including $`J=0`$.

```math
 C=1+2(4J-5R),\quad G=1+2(7R-J),\quad W=1+2J,\quad
 B_i=1+2(b_i^2 R-J).
```

Split the centers into two consecutive equal blocks $`I_1,I_2`$, each of even length, and put

```math
 f=-C\prod_{i\in I_1}B_i,\qquad
 g=WCG\prod_{i\in I_2}B_i.                                   \qquad (1)
```

The first central factor $C$ is positive exactly when $`y\ge5/4`$. The other $G$ is positive exactly when $`y\le7`$. A threshold factor is positive for $`y\le b_i^2`$. Thus the negative intervals of the two products of threshold factors are disjoint and lie above seven. Below or at seven the signs of $f,g$ are opposite. Above seven both are negative before those threshold products, and at most one flips. In particular they never both accept. Near a positive center $`b_i`$, one score changes sign and the other is strictly negative on both sides. This holds throughout the punctured distance-two neighborhoods in [the sign test](oscillation.md#claim) for large $n$.

Choose **any** set $E$ of at most $`\lfloor\Lambda/\ell\rfloor`$ even sizes in $`[0,n]`$, where $`\ell=\lceil\log_2 n\rceil`$. For $`r=|X|`$ use

```math
 A(r)=\prod_{i\in E}(r-i)^2,\quad P_1=A(r)f,\quad P_2=A(r)g,
 \qquad z_j=1+2P_j.                                          \qquad (2)
```

The decoder is AND. At the selected sizes both signs are positive. At all other sizes $`A(r)\ge1`$ and the signs are those of (1). The even-parity test is therefore correct on **all** odd inputs and on precisely the selected even layers. One can also view this as exact correctness on a promise omitting the other even layers. Both questions themselves are valid even there.

## Counting every active word

Use separate copy indices for coefficients and ordered choices with repetition for products. A word uses only positive membership requirements with a sign determined by its name. Check sorted lists, tag selection, block, copy, and unique padding. The unsigned activities of $L,R,J$ are respectively

```math
 l=N_X\sum_{j=0}^d n^{d-j},\qquad R=M^2N_X,\qquad j_*=l^2 .
```

Here $R$ is already unsigned. Each of these quantities has log of order $k$ on **every** input. Indeed $`\ln M=O(k)`$ and $`\ln N_X=\Theta(k)`$. Define

```math
 c_*=1+8j_*+10R,\quad g_*=1+14R+2j_*,\quad
 w_*=1+2j_*,\quad u_i=1+2b_i^2 R+2j_* .
```

Use $r$ positive mark words and $i$ negative constants for $`r-i`$. With $`A_*=\prod_{i\in E}(r+i)^2`$, the exact active counts of the two $`P_j`$ are

```math
 U_1=A_*c_*\prod_{i\in I_1}u_i,\qquad
 U_2=A_* w_* c_*g_*\prod_{i\in I_2}u_i.                     \qquad (3)
```

In particular even at an accepted size there may be very many cancelling terms. Each word has at most $`16k(D/2+3)+2|E|`$ probes. Its description, including mark names of width $`2n`$, is polynomial in $n$. Counts of **possible** addresses can exceed (3) by a large factor. Advice and word tests, including all sign blocks and field arithmetic, have polynomial bit and circuit size by [the sample construction](projection.md#polynomial-advice-and-simultaneous-control). They may be reused physically across both questions.

## Geometry and verification

For each $`P_j`$ separately take the [separated seam layout](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#advice-active-terms-and-geometry). For width $w$ of a word address use a four-by-two array of square boxes of side $`36\cdot 2^w`$ with southwest to northeast diagonals. Keep the fixed bottom edge labelled zero then one ending at the seam, all other exterior vertices labelled two. Its unique full face on the left has sign positive. Reserve three consecutive lists of slots for the word addresses, then two positive slots. At slot $i$ the seam heights $`4i+2,4i+3`$ have labels one then zero for an active positive word and zero then one for an active negative word. Unused sites and remaining interior labels are two.

A full triangle requires both a zero and a one, so the fixed face and the separated pairs exhaust the full faces. Each active pair gives the word sign on the right and its negative on the left by the two triangle orders. The right charge, normalized score and total unsigned activity are

```math
 d_j=3P_j+2,\qquad 2d_j-1=3z_j,\qquad H_j(X)=6U_j+5 .        \qquad (4)
```

Both $`d_j`$ and $`1-d_j`$ are nonzero, of opposite signs. Only the two bottom boxes at the seam are occupied. This gives agreement and radius-zero coverage for each board. The exterior face can always be supplied, and the literal right bit ignores which valid full face was given. A verifier checks the address and the three labels with a constant number of word tests, within the same inspection bound. The other arithmetic and addressing, including the logarithm of the grid size, is polynomial. These are succinct exponential grids.

For the original prints $`q=O(kD+|E|+1)`$, $`Q=0`$, with zero setup and decoder probes. Define $`H=\max_{X,j}H_j(X)`$. From $`A_*\le(2n)^{2|E|}`$ and (3),

```math
 \ln H=\Theta(kD)=\Theta(\Lambda).
```

For the lower estimate take any size $n$ input. We do not require a lower bound on activity at the empty input. On a top set of $n$ addresses the [general joint failure bound](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#from-observations-to-a-fixed-cube) would give at most $`nQ/4^n+\epsilon\,\mathbb E(H_1+H_2)/(1-\epsilon)`$, with $`\epsilon=nq/(4^n-n)`$. Here the expansion is directly available for **every** top set, because every word is a signed positive membership monomial.

## Interior layers

On every odd-total layer of a restriction with linearly many free marks and free nonmarks, the **original** two normalized scores and their product all have positive uniform means for large $n$. This shows that the [earlier three-mean control](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#statement) still applies on these layers. We make no prediction for those means after minimization.

Indeed $`y=Z_X^2`$ on the uniform slice has first four moments approaching $`1,3,15,105`$. Integrate the unmasked density estimate of [the precision lemma](precision.md#statement) on $`[-n,n]`$ against each even power through eight. The polynomial is uniformly $`1+o(1)`$ there and the absolute error is exponentially small. Tails cost $o(1)$ by the bounded tenth moments of $Z$ and the smoothing normal. Removing that independent normal changes the moments by $o(1)$ and $`v\to1`$.

Divide $C,G,W$ by $`8R,2R,2R`$ respectively, and each $`B_i`$ by $`2 b_i^2 R`$. The resulting central factors are $`y-5/4,7-y,y`$ up to additive $`e^{-\Omega(k)}`$. The threshold factors are $`1-y/b_i^2+1/(2b_i^2 R)`$. For any subset of these factors the absolute deviation of their product from one is at most

```math
 (1+(1+y)/U^2)^D-1 .
```

Its mean after multiplication by $`(1+y)^4`$ is $o(1)$. Expand by the binomial theorem. The term indexed by $`1\le j\le D`$ is at most

```math
 (eD/j)^j U^{-2j}\,(C_0(j+4))^{j+4}
 \le C_1(j+4)^4(C_2D/U^2)^j
```

by the moment bound through $`D+4`$ and absolute constants. The sum tends to zero. The absolute means of the divided scores and their product are bounded as well. All the divisors can be replaced by constants on this layer with relative error $`O(Dn^{-8})`$ by replacing $`N_X`$ by its size-dependent mean estimate. Hence the signs of the limiting means reduce to the expectations of

```math
 5/4-y,\qquad y(y-5/4)(7-y),\qquad y(y-5/4)^2(y-7).
```

They are $`1/4,1,35/4`$, respectively. On the odd layer $A$ is a positive constant, so (2) and (4) preserve all three positive means by expansion. Since the accepting pair never occurs here, the three rejecting patterns must each occur. This verifies dependence on identities inside each such layer.

## Exceptional even sizes

For a concrete choice take all even sizes within $`\Lambda/(2\ell)`$ of $`n/2`$. This meets the cardinality limit for large $n$. Uniform subinputs of **any** top set of size $n$ have a binomial size distribution. The only errors are the omitted even sizes. Thus the error probability is at most

```math
 2\exp(-\Lambda^2/(2n\ell^2))=o(1).
```

Indeed the centered sum of fair bits has moment generating function at most $`\exp(nt^2/8)`$ at real $t$ by the bound on $`\cosh(t/2)`$. Apply exponential Markov in each direction. The error can still be one under a law supported on an omitted even size. There are order $n$ such sizes. The argument about signs uses only odd inputs and therefore survives **any** choice of the even signs for which low-cost representatives exist.

## All minimum scores on a common cube

On any top cube, use the ordinary multilinear membership basis on that cube. The integer unit-margin minimum charges the sum of the two coefficient norms and fixes the two sign functions separately. The same problem may be posed on any further restriction $`X=B\cup Y`$ with $`Y\subseteq F`$, $`B\cap F=\varnothing`$ and $`|B|+|F|\le n`$. The norms of the given scores on this cube are at most their active counts at $`B\cup F`$, because every surviving unit is active there. Fixing coordinates can only delete terms or merge coefficients. This argument does **not** bound a single global sum over all $`4^n`$ addresses by the activity at one placement.

A feasible integer pair exists by (2), so a minimum exists. Every minimizer on any containing cube restricts to a pair $`u_1,u_2`$ with each coefficient norm $`e^{O(\Lambda)}`$. The same holds when minimizing from scratch on the smaller cube. The [direct price bound](oscillation.md#a-direct-price-for-the-representative) gives on every cube of dimension at least $`\delta n`$

```math
 \Omega_\delta(s^{33})\le\ln\|u_j\|_{\rm coef}\le O(s^{44})
 \quad(j=1,2).
```

No uniqueness, selection rule or estimate of the pointwise magnitudes of one optimum is used.

For any strictly positive correction $`A_j`$ charge $`\mathcal P(A_j)=\|A_j\|_{\rm coef}/\min A_j`$ as in the [parent test](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/price.md#what-is-charged). Rescale to minimum one. Suppose $`\ln\mathcal P(A_j)=O(\Gamma)`$ where $`\Gamma=s^{46}`$. Take any fixed nonnegative integers $a,b$ with at least one odd. The score

```math
 F_*=(A_1 u_1)^a(A_2 u_2)^b
```

has unit margin, log coefficient norm $`O(\Gamma)`$ and changes sign on the odd inputs at every center in the block of each odd exponent. This follows from (1) and (2), including when both exponents are odd. Consequently the [sign theorem](oscillation.md#claim) gives, on every allowed product law, for every real $`P\ge c s^{34}`$ and every fixed $`c,C\gt0`$, eventually

```math
 Y=|A_1u_1|^{aP}|A_2u_2|^{bP},\qquad
 \ln(\|Y\|_4/\|Y\|_1)\gt C s^{46}.                           \qquad (5)
```

Common factors of two in $a,b$ may be absorbed into $P$. This covers each fixed rational direction. It suffices to take $`(a,b)=(2,1)`$. In the [required test range](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md#statement), let $K$ be the integer there with any common log budget between a positive constant and $`O(\Gamma)`$ bounding the corrected norms. Then $`K=\Omega_\delta(s^{34})`$. Choose $`P=\lfloor K/6\rfloor`$. We have $`K/8\le 2P\le K/2`$ and $`1\le P\le2P`$ eventually. One may swap the boards. Thus uniformly polynomial ratios are impossible even if one can choose a different minimum or correction for this test alone. This includes $`H^{O(1)}`$ prices and ratios. The bound holds simultaneously over all low-cost real replacements satisfying these signs.

## Paying for replacement

The [old positive multiplier](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/boards.md#preserving-the-answer-without-preserving-the-corrected-estimate) can be discarded for free **as a sign operation**. If a given odd base score is $`1+2P`$ with $V$ active signed units in $P$, undoing that construction restores $`6V+5`$ actual faces and the original word inspection cost. The norm on a cube is then bounded by the base active count including biases. In particular for the parent size filter this gives log cost $`O(|E|\ln n+\ell^3)`$ on the cube. This observation neither selects a minimum nor guarantees small ratios for the parent's particular minimizing lists. The example here makes different Boolean functions and fixes them throughout minimization. It needs no such multiplier.

Minimization and correction are analytic permissions. (5) gives the negative conclusion even if obtaining their descriptions costs nothing. To use an arbitrary minimizing integer list of norm $h$ as a replacement on its cube, one can always store $h$ signed support masks in $`O(n(h+1))`$ bits plus $`O(n^2)`$ bits for address names. Use one seam word per signed unit with at most $n$ membership probes. At other inputs this same print evaluates the list on the free bits alone, implicitly using the fixed ones. The agreement with the original functions is claimed on the designated cube only. Both boards remain valid everywhere. Setting $P$ equal to this integer score gives normalized score $`6P+3`$ with the same sign, at most $`6h+5`$ actual faces, $`q=O(n)`$, $`Q=0`$, and the same verification. The affine change still falls under (5). A multiplexer with polynomial overhead in $n$ per unit implements this table, for a total of $`h\,\mathrm{poly}(n)`$ gates per board. Selection time and a uniform polynomial-size implementation of minima are not proved. No printing of the real corrections is assumed.

## If only the final bit is fixed

For exactly the same final predicate at every placement, take base scores $`1,1-2A(r)`$ and the same AND table. In (4) use zero word sum and $`-A(r)`$, respectively. The first board has five actual faces. The other has $`6A_*+5`$. The print and oracle costs remain polynomial with $`q=O(|E|+1)`$ and $`Q=0`$. For the central choice of $E$, restrict to at most $`\lfloor n/4\rfloor`$ free bits with no fixed ones. Both sign functions are constant there. Re-minimization there gives $`1,-1`$ with every ratio one. The same common restriction could not help the original signs.

One can even exhibit a final-predicate control with known **full-cube** minima. Take $`E=\{0\}`$ in the obstruction, so the final predicate is emptiness. Redesign the scores as $`1,1-2r`$. Use the same geometry with one negative word per mark, $`q=O(1)`$, $`Q=0`$, at most $`6n+5`$ actual faces. On the full top cube these are the unique minima for their two functions. The second constant coefficient must be at least one and each singleton coefficient at most minus two by the margin at the empty set and singletons. Equality in the total cost leaves every higher coefficient zero. The first minimum is plainly the constant one.

Fix $`\lfloor n/4\rfloor`$ ones, leave $`m=\lfloor n/4\rfloor`$ free, and take a product law with mean free size $`\mu`$. For the second magnitude use the correction $`e^{\beta(m-x)}`$ at free size $x$, where $`\beta=2/(2(m+\mu)-1)`$. Its minimum is one and the coefficient norm is $`e^{\beta m}(2-e^{-\beta})^m\le e^{2\beta m}=O(1)`$. The corrected log magnitude has derivative zero at $`\mu`$ and second derivative between $`-O(n^{-2})`$ and zero. The event $`|x-\mu|\le\sqrt m`$ has probability at least $`3/4`$ by the variance bound. There the magnitude is within a factor $`e^{O(1/n)}`$ of its maximum over the real interval. Thus even for powers up to $`O(n)`$ the fourth-to-first ratios are bounded by an absolute constant for each fixed power budget. The first magnitude is identically one. This comparison keeps the final truth table and every final output, allowing the two internal answers to change.
