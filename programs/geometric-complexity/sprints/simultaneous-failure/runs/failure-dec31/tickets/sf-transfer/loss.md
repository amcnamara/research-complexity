# How many translated columns can carry the mixed masks?

**TRANSFER · [faces](../../../../../../OBLIGATIONS.md) · author result.** The [cubic decision](../../../../SPRINT.md) remains open. The obstruction below concerns the losses on actual points of a Minkowski sum. It applies to arbitrary real prices, including priorities chosen after the points and the masks.

## What fails in the direct lower bound

The [reviewed prefix proof](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-motion/review.md) gives $`2pm^2/(9(1-2^{-p}))`$ positive inequalities when the exposed addition moves only on the mixed entries. At $p=m$ this would contradict $`a+b=o(n^3)`$ in one copy if one could keep its common translated columns and zero tests on every addition. Even keeping a constant fraction of the positive mass, with the same bound on the contribution per inequality, would suffice.

For the already published [signed permutahedron](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/motion.md) $`Q_*`$, **constant coverage by small raw losses requires at least $`2^{p-o(p)}`$ translations per atom in the largest list**. This holds even if only one of the sampled atoms has to find a good translation, after seeing the entire test. Each atom can have its own list. The test can change all price coefficients, retain just four words per label, and tolerate a loss growing as any $`o(p^{3/2})`$ in units of the target cell. The obstruction also holds when any additional polytope is present.

The prior negative cost $`O(D\log D)`$ matters only to show why a budget restriction on the negative lift alone cannot justify the transfer. The existence of a subcubic **positive** lift for this body is neither assumed nor inferred. In particular this is a lower bound on list size, with no multiplication of list size by lift size.

## Test on actual words

Let $`n=p+2m`$ with $p=m$. The proof also works for $`m=O(p)`$. There are $p$ one-hot selectors and two banks of $m$ bits. Fix a mixed position with target bits $X,Y$. At each label $j$ independently draw the other $`d=2m-2`$ bank bits $`B_j`$ and a mask bit $`u_j`$, all independent and fair. Write $`c_j(x,y)`$ for the full correlation vector with this background, that selector and $`(X,Y)=(x,y)`$. Keep all four toggles. In the prefix test one can draw the unused suffixes this way because the constraints hold on **every** completion.

For parity $`e\in\{0,1\}`$ the target cell has penalty one at $`(u_j,u_j\mathbin{\mathrm{xor}}e)`$ and zero elsewhere. After dividing by the common positive cell scale, a maximizing price giving the negative of this penalty up to label constants must satisfy

```math
 \left|w\cdot(c_j(1,e)-c_j(0,e))-(1-u_j)\right|\le 1/16. \qquad (1)
```

The exact slope is $`1-u_j`$. We require only (1), allowing even $o(p)$ exceptional labels with an a priori bound on their number. All other scores are unrestricted. One may take either parity, exchange the banks or complement the target bits with the corresponding changes of slope. For a complemented first bit reverse the price ordering in the slope argument and change the sign of the coefficients as needed.

For any $`Q=Q_*+J`$ with $J$ any nonempty real polytope, define the raw loss by $`L_Q(w,q)=h_Q(w)-w\cdot q`$. At a translated word $c+q$ the positive slack is the correlation slack plus this loss, independently of the chosen preimage. For a fixed $q\in Q$ and any nonnegative $`T_p=o(p^{3/2})`$ we prove

```math
 \Pr\left[\exists\,w\text{ satisfying (1) with } L_Q(w,q)\le T_p\right]
 \ \le\ 2^{-p+o(p)}. \qquad (2)
```

The bound is uniform in $q,J$ and remains valid conditional on one label's entire draw. It even allows fixing $o(p)$ labels if those labels are ignored in (1).

Consequently if a list of at most $L$ translates is assigned separately to each atom before the row, the chance that **any** of the $4p$ sampled atoms has any listed translation meeting this requirement is at most $`4pL\,2^{-p+o(p)}`$. Condition on that atom's label draw, then use (2) and a union bound. The lists can use the atom's entire word, both bodies and both lifts. Randomization independent of the other draws does not improve the bound. The same conclusion holds if one picks the best target from polynomially many such trials with the stated marginal laws. No independence across trials is needed.

## A small loss limits inversions

Fix a decomposition of $q$. The two losses add and are nonnegative. Work first at a vertex $v$ of $`Q_*`$, a signed permutation of $`3,7,\ldots,4D-1`$. Order coordinates by increasing **signed** $`v_i`$. For any subsequence of the corresponding prices $s$ define

```math
 I(s)=\sum_{i\lt j}[s_i-s_j]_+,\qquad [z]_+=\max(z,0).
```

Then $`4I(s)\le L_{Q_*}(w,v)`$. Indeed the support is $`3\sum_i|w_i|+4\sum_{i\lt j}\max(|w_i|,|w_j|)`$ by rearrangement. In the vertex score the pair contribution after division by four is the signed price on the larger magnitude rank. For $`v_i\lt v_j`$ it is either $`w_j`$ or $`-w_i`$. The difference from the pair maximum is at least $`[w_i-w_j]_+`$ in both cases. Every unused term has nonnegative loss. Reversing the order and negating the entries preserves $I$.

We use the following displacement bound with $`s^\uparrow`$ the increasing rearrangement and $A$ the range.

```math
 \|s-s^\uparrow\|_1^2\le 4A I(s). \qquad (3)
```

Cut between successive distinct values. At a cut of gap $g$ let $k$ count high values on the low side of the sorted split. There are equally many low values on the high side. The number $N$ of inverted pairs across the cut is at least $`k^2`$ since all these pairs cross. Summing over cuts counts the displacement as $`2\sum gk`$, the range as $`\sum g`$ and the inversions as $`\sum gN`$. Weighted Cauchy–Schwarz proves (3), including constant lists. Clipping to an interval cannot increase $I$.

## One simultaneous approximation of all admissible slopes

Set $`B_{ji}'=B_{ji}-1/2`$. Abbreviate the selector coefficients on products with $X$ by $`w_{jX}`$, and put $`\gamma_i=w_{iX}`$ for the other bank bits. Normalize by $`M=\max(1,\|\gamma\|_2/100)`$. Put

```math
 g=\gamma/M,\qquad r=1/M,\qquad
 z_j=\left(w_{jX}+w_X+e w_{XY}+\tfrac12\sum_i\gamma_i\right)/M .
```

No other coefficients enter the finite difference. Condition (1) implies

```math
 |z_j+B'_j g-r(1-u_j)|\le 1/16 . \qquad (4)
```

We have $`\|g\|_2\le100`$ and either $r=1$ or $`\|g\|_2=100`$. Order the entries of $g$ and $z$ by their respective vertex subsequences. These are fixed orders, independent of the draws. The common shift in $z$ cancels. With vertex loss at most $`2T_p+1`$, both inversion sums are bounded by $`\eta p^{3/2}`$ for some deterministic $`\eta=o(1)`$.

Except on a set of probability at most $`2^{-2p}`$, for **every** real vector $h$,

```math
 \sum_j |B'_j h|\le C p\|h\|_2. \qquad (5)
```

To see this, fix a sign vector on labels and a unit vector $h$. The signed sum has moment generating function at most $`\exp(p\lambda^2/8)`$ since $`\cosh t\le\exp(t^2/2)`$. Its upper tail at $Ap$ is at most $`\exp(-2A^2p)`$. Union bound over $`2^p`$ signs and a Euclidean half-net of size at most $`5^d`$ from disjoint quarter-balls. Choose a sufficiently large constant $A$ for the bounded aspect ratio. The supremum over the unit sphere costs at most twice the net maximum by subtracting a nearest point. This gives (5) with $C=2A$. For conditioned labels delete those rows in (5) and throughout the random test.

Here are details of the discretization to keep the family independent of the sample. Choose $K$ tending to infinity so slowly that $`K^3\eta=o(1)`$ and $`K^2\log p=o(p)`$.

1. Clip $g$ at $`\pm K/\sqrt p`$. The squared Euclidean distance of the clipped list to its sorted version is at most its maximum displacement times its total displacement. By (3) this is at most

```math
 (2K/\sqrt p)\,2\sqrt{(2K/\sqrt p)\,\eta p^{3/2}}
 =O(K^{3/2}\sqrt\eta)=o(1).
```

Round the sorted list on a grid of mesh $`1/(K\sqrt p)`$, at Euclidean cost $o(1)$. Monotone grid lists have $`O(K^2)`$ possible levels and are determined by the multiplicities, hence number $`2^{o(p)}`$. The removed tail has norm at most $100$ and support at most $`10^4p/K^2`$. There are $`2^{o(p)}`$ such supports by the binomial bound. Within each, a radius $1/K$ net of the ball costs at most $`(1+200K)^{10^4p/K^2}=2^{o(p)}`$ by volume. Combining the lists gives a fixed $`2^{o(p)}`$ net for $g$ at Euclidean error $o(1)$. By (5) the total absolute error on the random readings is $o(p)$.

2. On the tested labels, (4) and (5) give $`\sum |z_j|=O(p)`$. Thus at most $o(p)$ tested entries lie outside $`[-K,K]`$. Clip the full list to this interval, including any exceptional labels. By (3) its total displacement to sorted order is at most $`2\sqrt{2K\eta p^{3/2}}=o(p)`$. Round the sorted list on a grid of mesh $1/K$. This again permits only $`2^{o(p)}`$ lists. The total error on tested, unclipped entries is $o(p)$.

3. Round $r$ on the same scalar grid. By the triangle inequality, apart from $o(p)$ labels, some single net triple satisfies

```math
 |\tilde z_j+B'_j\tilde g-\tilde r(1-u_j)|\le 1/8,
 \qquad
 \tilde r\ge 1/2\ \text{ or }\ \|\tilde g\|_2\ge90 . \qquad (6)
```

All exception counts have deterministic $o(p)$ bounds. In particular total absolute error $o(p)$ permits errors above $1/16$ on only $o(p)$ labels. Neither net uses the background or the mask. The orders of labels and bank bits may differ.

## Testing a fixed triple

For one label the probability of (6) is at most $1/2$. If $`\tilde r\ge1/2`$ flip the mask bit. If any coefficient of $`\tilde g`$ exceeds $1/4$ in absolute value flip its background bit. In both cases at most one of the two values fits in the interval.

Otherwise condition on the mask. The norm is at least $90$. For real $x$ the nonnegative function

```math
 F(x)=\int_{-1}^1 (1-|t|)\exp(itx)\,dt
 =\left(\frac{\sin(x/2)}{x/2}\right)^2
```

has continuous value one at zero and is at least $1/2$ on $`[-1/8,1/8]`$. For $`S=B'_j\tilde g`$ and every shift $c$,

```math
 \mathbb E F(S-c)\le \int_{-1}^1\prod_i|\cos(t\tilde g_i/2)|\,dt
 \le \int_{\mathbb R}\exp(-90^2t^2/8)\,dt
 =\sqrt{8\pi}/90\lt 1/4 .
```

Here $`\cos v\le\exp(-v^2/2)`$ for $`|v|\le1/8`$ by integrating the logarithmic derivative. This proves the probability bound also in the last case.

Independence over labels now gives $`2^{-p+o(p)}`$ for each triple, allowing the $`2^{o(p)}`$ choices of exception set. Sum over the net and add the failure probability in (5). This argument tests all triples unconditionally. It does not condition the label draws on (5).

Finally decompose the $`Q_*`$ component of a fixed point into vertices **before** the test. Whenever some witnessing price has loss at most $`T_p`$, at least half the weight has vertex loss at most $`2T_p+1`$ for that same price. Average the vertex event over this fixed decomposition and multiply by two. This proves (2) for fractional translations.

## Which transfers are ruled out?

* **Prefixes and changes of price.** Earlier priorities that retain the four toggles are constant on them. Within their exposed faces any final price can be pulled back and combined with sufficiently large earlier priorities, in reverse order. Finiteness of the vertex sets preserves the final exposed faces. At a surviving translation the raw loss equals the final loss within the face. Thus (2) applies even to successive common exposures, arbitrary adjustments vanishing on the toggles, ties and common affine projections by pullback. If the translation is specified only in a common projected body, fix one preimage before its tested rows. Face-dependent choices of a different point count as different choices. The claim requires the stated independent physical backgrounds, so it does not cover extra bits set as functions of the test.
* **The same point across the tests.** A random prefix proof keeping the eligible zeros must in particular keep at least one eligible zero on a nonvanishing fraction of the trials. Even the much weaker raw requirement (2) needs exponentially many choices per atom. One cannot pay for a constant number of full copies and recover this incidence experiment just by choosing better prices. The claim is about this sampling law. A family conditioned on an event of probability $`2^{-o(p)}`$ still has the same exponential obstruction.
* **Payment by the two lifts.** For any fixed decomposition of a sum point its slack is always the sum of the two raw losses. Changing the preimage, using separate factor blocks, or allowing unbounded fibers leaves that identity unchanged. Padding $`(Q,R)`$ to $`(Q+R,2R)`$ keeps the signed permutahedron as a summand of the new addition. The same list lower bound holds. Conversely if $Q$ is a point the loss is identically zero, which is why a negative test must address arbitrary additions.
* **Remaining gap.** A common preimage of each **distinct sum** need not supply a common translation for each **atom**. Exponentially many translated points can all be available in one lift. The proof does not charge their number as inequalities. It leaves open a direct charge across the moving preimages, changes of the test law, and residuals obtained by subtracting shared payments rather than bounding raw loss.

[Checks and source comparison](checks.md) give the verification boundary. No independent review of this argument is claimed.
