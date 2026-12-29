# How little correctness of a window bit would suffice?

The following is a reduction, conditional on a monotone **decision bit**. It uses only masks with independent active positions as correctness tests, on both signs. Even for a chosen weight window it has no soundness requirement on a dependent negative and no completeness requirement on a dependent positive. The bit itself must be monotone on *all* inputs. The [realization](realization.md) places every call on a connected family inside the actual disagreement, with rare transversals, short dependencies, and large projected lists after local tests. A short observation with arbitrary decoding need not be a decision bit.

Use the [fixed full comparison](pairs.md) with $`n=P`$ and a window $`[a,a+g)`$ of integer weights, truncated at $n$, $`16\le g\le\ell`$. Write the target equation as $`Az=\tau`$, one binary permission per column, with $`z_i=0`$ required outside the enabled set $S$. For the full decision take the [original columns](../l3-interfaces/columns.md#the-forced-vector) through `8d4425deedf43343a0c29b6b954e6a9be75ac714`. A column has one unit at each of the four edge-address entries and the charge at a common entry. The target is the common unit. A coherent row sums to it. On a negative, the coefficients given by the covering edge tables and a one at the common entry kill every enabled column but take one at the target. All $n$ inputs are used with their original signs. This gives a sparse matrix with at most $`5n`$ incidences. It permits any behavior in the gap of the original comparison.

### Calls

For a fixed homogeneous space $`V\le\mathbb F_2^n`$, write $`V_S`$ for the words in $V$ supported on $S$. Use either of two types of affine requirements before the new rows.

* In a target call use $`Az=\tau`$, so $`V=\ker A`$.
* In an auxiliary call use $`z\in\mathrm{row}(A)`$, so $`V=\mathrm{row}(A)`$. This relation has a sparse presentation with existential coordinates, using an independent subset of the original rows.

Add $m$ equations $`H_m z=y`$ using the first $m$ rows of a fixed matrix $H$ with $`n+4g`$ rows. The hypothesis supplies a positive bit on $S$, of size at most $s$, agreeing with feasibility in the specified $g$-weight window **whenever**

```math
 V_S\cap\ker H_m=0 .
```

Use the complementary weight window for auxiliary calls. Its length is at most $g$. No independent-position test is supplied to the gates. $`H_0`$ is empty. Different calls can use different circuits. The construction needs just the specific matrices and right sides below. Initially allow dense $H$. For the physical realization use the [local sampling construction](realization.md#sampling-on-the-routes), with the same law needed here.

In each draw require that **each nonzero linear combination of the rows is a uniform vector** of length $n$. No independence between different combinations is needed. For any fixed $d$-dimensional subspace $D$ the two consequences are

```math
 \Pr[H_m|_D\text{ not injective}]\le (2^d-1)2^{-m},\qquad
 \Pr[H_m|_D\text{ not onto}]\le (2^m-1)2^{-d}.
```

For a fixed nonzero $`z\in D`$, $`H_m z`$ is uniform. Indeed every nonzero parity is fair, and averaging all signed parities against any one pattern gives its point probability $`2^{-m}`$ by character cancellation. Union over $z$ gives the first estimate. For the second, a missed dimension supplies a nonzero row combination annihilating $D$.

### Guard every dimension guess using common prefixes

Write $`r=\mathrm{rank}(A_S)`$, $`R=\mathrm{rank}(A)`$, $`d=|S|-r`$. On the complementary input the dimension of $`\mathrm{row}(A)_{\bar S}`$ is $`d'=R-r`$, by restricting the row space to $S$. The guesses $q$ run over multiples of $g$ from zero through $a$. We want a monotone guard $G_q$ that accepts if $`r\ge a-q-g`$ and rejects if $`r\le a-q-2g`$. Values between are immaterial. Take

```math
 T_q=R-a+q+2g .
```

On the complementary input we will accept at $`d'\ge T_q`$ and reject at $`d'\le T_q-g`$. A threshold $`T_q\le0`$ gives constant acceptance, and $`T_q\gt n`$ constant rejection.

In one draw try $`j=T_q,T_q+g,\ldots`$ through $n$ for each nonconstant threshold. At $j$, OR the auxiliary decisions with $`m=j+2g`$ over all right sides zero through $`j-1`$ and nonzero in the remaining $`2g+1`$ positions. OR these results over $j$. Different thresholds in this window share **one** grid of $j$ and one nested matrix. Suffix ORs cost only linear in the grid length.

* If $`d'\le T_q-g`$, with failure probability at most $`2^{1-g}`$ the first $`T_q-1`$ rows are injective on this space. This forces independence for **every** attempted extension. The zero prefix forces the zero word, so every nonzero suffix fails. Bounding errors separately for each pattern would lose this property.
* If $`d'\ge T_q`$, take the last grid point $`j\le d'`$. Some nonzero word vanishes through $`j-1`$ by dimension. Since $`d'\lt j+g`$, the first $`j+2g`$ rows are injective except with probability at most $`2^{-g}`$. The word then supplies a nonzero suffix on an independent call.

Take majority over draws as priced below. Dualize the resulting circuit by exchanging AND and OR and swapping constants, feeding it $S$ directly. It now computes one minus the complementary answer without any input complements or NOT gates. The two guarantees are exactly those of $G_q$.

### Fill the remaining equations

For the same guesses take

```math
 l_q=\max(0,q-g),\qquad m_q=q+4g .
```

For one draw OR all target decisions at $`m_q`$ with the right side zero through $`l_q`$, allowing **all** suffixes. There are at most $`2^{5g}`$. Take majority over draws to get $C_q$. The final window decision is $`\bigvee_q(G_q\land C_q)`$.

A passing guard forces $`d\lt q+3g`$. Indeed $`r\gt a-q-2g`$ and $`|S|\lt a+g`$. Thus with failure probability at most $`2^{-g}`$, $`H_{m_q}`$ is injective on $`(\ker A)_S`$. If the target is absent, **all** suffixes fail under that event. Nothing is required of the decisions for the other guesses whose guards fail.

For a present target take $`q=g\lfloor\max(0,a-r)/g\rfloor`$. The guard must pass, and $`q\le d\lt q+2g`$. In addition to injectivity, $`H_{l_q}`$ is onto on $`(\ker A)_S`$ except with probability at most $`2^{-g}`$, including the trivial empty prefix. Add a kernel vector to any witness to zero that prefix. Its remaining image supplies the desired suffix, and the new active columns are independent. This proves the required one-draw guarantees. The factor exponential in $g$ is paid once per guess. It does not multiply the error probability.

### One deterministic circuit for all masks

For each majority the failure probability per independent draw is at most $`2^{1-g}`$ whenever a particular answer is required. For $t$ odd draws the probability of majority failure is at most

```math
 2^t (2^{1-g})^{t/2}\le 2^{-tg/4}.
```

Use the next odd integer at least $`16n/g`$. Union over $`2^n`$ masks, both types and all polynomially many required guesses and windows. Hence one family of draws works everywhere for all sufficiently large $n$. The circuits may be arbitrary on calls outside their requirements. The success events used only linear dimensions and existence of a suitable suffix. There are no random input wires.

Put $`D=1+\lfloor n/g\rfloor`$. There are $`O(D)`$ grid points per trial and $`O(D)`$ trials per window. Majority by prefix threshold tables costs $`O(D^2)`$ per guess. Including the suffix ORs, all $D$ windows, thresholds for the original weight and selection, the cost is

```math
 O\big(D^3\big(2^{5g}(s+1)+D\big)+n^2\big).
```

Compute unary weight by prefix tables. To select the window, binary search its index by level. From the one live flag, OR all flags AND their respective upper-half thresholds. Complement that single aggregate once to route all the children at this depth, padding with inactive leaves. Read the selected answer by an OR of conjunctions. This uses at most $`\lceil\log_2 D\rceil=\ell-\log_2 g+O(1)`$ NOTs, all charged. The same decision works as a raw residual on the reviewed disagreement. There is no replay factor in the displayed full price.

### Scales and converse for window bits

The [installation](realization.md) uses an order with $`P'=\Theta(P\ell^2)`$ ports. Consecutive source weights use consecutive physical weights, with a fixed offset. Each tested chain is inside the target disagreement at **its own** order. This is an implication across orders of the fixed family. It does not identify circuits, costs or promises at different orders.

Suppose the physical bit for each required window has size $`O((P')^b)`$ with fixed $`b\ge0`$. For $`b\lt5`$, any $`g\to\infty`$ up to $`c\ell`$ with fixed $`0\lt 5c\lt5-b`$ gives size $`o(P^8)`$ at the source. In particular any positive constant times $`\sqrt{\ell}`$ gives the halfway upper, and a small positive multiple of $`\ell`$ gives $`\ell-L+O(1)`$. Serving wider intervals serves shorter ones. More generally the price fits $`P^a`$ for any fixed $`a\gt\max(4,3+b+5c)`$. At $`b=5`$ this calculation alone does not fit the literal cap. A subsequence of available larger orders supplies only corresponding source orders. For example one may choose a source order asymptotic to a sufficiently small fixed multiple of $`P'/(\log_2 P')^2`$, rounded down to allowed size. The additive log saving is measured at the source.

Conversely any full physical monotone window decision supplies the corresponding restricted bit at its own order and cost, even after fixing the constants of one installation. Thus, regarding existence at **some fixed polynomial degree**, it suffices for this window route to settle the individually independent masks inside this one kind of residual test. This converse concerns the window route. It assumes no normal form for arbitrary signed decisions. No monotone bit of the required growing width has been constructed here.
