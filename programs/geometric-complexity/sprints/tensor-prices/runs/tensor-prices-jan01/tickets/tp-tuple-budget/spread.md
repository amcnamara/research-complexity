# One round can fix almost exponentially many comparisons

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · author proof, 1 January 2027. This strengthens the [balanced-copy restriction](rounds.md). In particular it changes the conclusion for [flow lifts](flow.md) at the counting budget, including sparse graphs.

**One-round theorem.** Fix $`0\lt\gamma\lt1`$. On a surviving [price cube](rounds.md#1-price-cubes) of $N$ labels choose **any** list of at most $`\exp(N^\gamma)`$ affine comparisons. For all sufficiently large $N$, one can retain a cube of $`q\ge c_\gamma N`$ labels on whose whole hull all signs are fixed, with a common positive scale on the word losses. Moreover a listed form vanishing at the new tight base vanishes on all new rows. Its values at unused old rows need not vanish.

The idea is to represent the selected words by their bits together with the binary digits of sums on several partitions. If a comparison vanishes on every tight mask, the same sum relations hold for its coefficient rows. A change on even one original bit then forces many nonzero coordinates. Randomly swapping each bit with its complement makes it unlikely that those coordinates satisfy all the relations.

## 1. Many singleton intersections at constant total size

Choose a sufficiently large fixed integer $t$ and put
```math
 b=2^t-1,\quad d=4\lfloor b/(8t)\rfloor,\quad
 \rho=dt/b\le1/2,\quad
 \beta=\log_b(d/2)\gt\gamma .
```
Such choices exist since $`\log_b(d/2)\to1`$. Use $`d\ge8`$.

For any $m$ divisible by $b$, there are $d$ partitions of the $m$ positions into blocks of size $b$ with the following property. For every set of $`1\le s\le\eta m`$ positions, at least $`ds/2`$ blocks across the partitions contain exactly one member, for a constant $`\eta\in(0,1/b)`$ depending only on $b,d$. Block occurrences are counted separately.

Indeed use independent uniform partitions with numbered blocks. Failure for a given set requires at most $`3ds/4`$ occupied blocks, counting each nonsingleton at least twice in the $ds$ incidences. Fix a list of $`3ds/4`$ blocks, $`u_i`$ in partition $i$. The chance all incidences fall there is at most $`\prod_i(bu_i/m)^s\le(3bs/(4m))^{ds}`$, by sampling without replacement and the arithmetic-geometric mean. A union bound at size $s$ costs at most
```math
 \binom ms\binom{dm/b}{3ds/4}\left(\frac{3bs}{4m}\right)^{ds}
 \le \left[\mathrm e^{1+3d/4}(3b/4)^{d/4}(s/m)^{d/4-1}\right]^s .
```
Take $`\eta`$ so small the bracket is at most $1/4$, and sum over $s$.

Begin with $`q=b^L`$ Boolean positions, holding the independent word bits. For $`i=0,\ldots,L-1`$ the current length is $`m_i=(dt)^i b^{L-i}`$. Choose the partitions just proved. Each block occurrence has its own $t$ **new** output positions, holding the binary digits of the sum of its $b$ input bits. These positions constitute level $`i+1`$. Total length is at most $2q$.

Consider real numbers $v$ placed on these positions satisfying only the following equation for each occurrence, with outputs numbered from the low bit:
```math
 \sum_{\text{inputs}} v_j=\sum_{h=0}^{t-1}2^h v_{\text{output }h}.                    \qquad (1)
```
If any initial position is nonzero, at least $`\eta q^\beta`$ positions are nonzero. Indeed at a level of support size at most $`\eta m_i`$ the singleton intersections force at least $`d/2`$ times as many nonzeros at the next level because the outputs are distinct. If the size ever exceeds this threshold it already exceeds $`\eta m_L=\eta(dt)^L\ge\eta q^\beta`$. Otherwise iterate to get $`(d/2)^L=q^\beta`$.

## 2. Enforcing the equations with genuine tight rows

Give each position two physical labels. Their word bits are its value and its complement, assigned to the two labels by an independent fair swap. Provide two pins valued one. In addition, for each block occurrence provide a separate label for each of the $`2^b`$ possible input patterns. Its value is the indicator of that pattern. This very large constant is harmless here. There are at most $`2d q/b`$ block occurrences. Thus $`2+4q+2^{b+1}dq/b`$ physical labels suffice. Choose the largest power $`q=b^L`$ fitting this bound in $N$, so $`q=\Omega_\gamma(N)`$. Put unused word bits at zero. No input position needs to predict the objective or the other argument.

Use **all** subsets $J$ of physical labels hitting the encoded word once or twice for every assignment of the $q$ logical bits. These are tight rows of the incoming cube. The moving subset for logical $A$ uses precisely the positive labels of the initial positions indexed by $A$. Its word loss at logical $B$ is the incoming scale times $`g(|A\cap B|)`$. This choice does not depend on the queried word.

Fix one comparison. Its values on the incoming rows are
```math
 C(J)=c-\sum_{j\in J}l_j+\sum_{\{j,k\}\subseteq J}B_{jk},\qquad B_{jj}=l_j .
```
Treat this as the functional $P$ on square-free word polynomials of degree at most two, with $`P(1)=c`$, $`P(x_j)=l_j`$, $`P(x_jx_k)=B_{jk}`$. Thus $`C(J)=P(R_J)`$ in [the earlier notation](spans.md#1-what-a-change-must-do).

Suppose $C$ vanishes on all tight rows. For any collection of nonpin labels whose values partition one, and $z$ either one or a single physical variable, we then have
```math
 \sum_{j\ \text{in partition}}P(zx_j)=P(z).                                    \qquad (2)
```
Indeed singles and pairs involving one pin give the pin value $c$ and pin products $`l_j`$. A pin and any two disjoint nonpin indicators give their product value zero. Consequently the partition row gives (2) for $`z=1`$. Insert one extra label and subtract the partition equation for an outside variable. Inside the partition use disjointness and the diagonal. These are identities before substitution, including for identically zero indicators.

In particular a complementary pair sums to $`P(z)`$. For each input or output bit of a block, partition one by the bit's complement and all pattern indicators on which the bit is one. Subtract the complementary-pair equation. Its positive-label value under $`P(z\,\cdot)`$ equals the sum of exactly those pattern values. Hence the ordinary binary sum identity on patterns implies (1) for the positive-label values. Subtract $`P(z)/2`$ from each. Equation (1) is preserved because $`b=\sum_{h=0}^{t-1}2^h`$.

## 3. The probability bound and actual prices

For a fixed $C$ and $z$, before the swaps put
```math
 a_i=P(zx_{\text{first label of }i})-P(z)/2
```
at each position $i$. If the complementary-pair equations fail, survival is impossible. Otherwise the centered positive-label values are independent random signs times these fixed numbers. The index $z$ here is a **physical** variable or the constant, fixed before the swaps.

Suppose some initial $`a_i`$ is nonzero. For survival we need at least $`\eta q^\beta`$ nonzeros in this vector, by Section 1. Among the equations (1) there are at least
```math
 \frac{\eta q^\beta}{(b+t)^2(d+1)}
```
pairwise disjoint ones, each involving a nonzero. Indeed each position belongs to at least one equation and at most $`d+1`$ equations for $`L\ge1`$. At least $`\eta q^\beta/(b+t)`$ equations meet the support. Choose greedily, deleting at most $`(b+t)(d+1)`$ each time. Each chosen equation holds with probability at most $1/2$ by conditioning on all but one nonzero sign. The chosen equations are independent.

If all initial $`a_i`$ are zero for every $z$, survival implies zero readings on all moving rows. To see this, write $j$ for either physical label of an initial bit. By complementarity $`P(zx_j)=P(z)/2`$ for every $z$. Taking $`z=x_j`$ gives $`l_j=0`$ and taking $`z=1`$ then gives $`c=0`$. All initial pair coefficients vanish too. Thus a comparison that survives and is nonzero on a moving row requires the preceding unlikely event for some $z$. The union bound over at most $`(N+1)\exp(N^\gamma)`$ choices of $z$ and comparison tends to zero since $`q=\Omega_\gamma(N)`$ and $`\beta\gt\gamma`$. This permits arbitrary real coefficients.

Choose those swaps and a generic strictly positive probability average of the tight rows. Avoid zero for each comparison nonzero on any of them. All other comparisons vanish also on every moving row. Mix in each moving row with the same sufficiently small positive weight. Strict signs persist on the whole hull and the zero signs remain zero. Every affine price form is still quadratic on the new rows, since selecting the moving labels is a coordinate substitution and the base is fixed. All tight rows make zero contribution to the selected word losses. This proves the theorem with actual probability laws.

## 4. Depth and the counting budget

Fix $`0\lt\theta\lt1`$ and choose $`\gamma\in(\theta,1)`$. Even $`\exp(n^\theta)`$ comparisons per adaptive round are allowed for $`o(\log n)`$ rounds, keeping $`n^{1-o(1)}`$ bits. At each step the current length $N$ is at least $`r c_\gamma^{o(\log n)}`$ and $`N^\gamma\ge n^\theta`$. A sufficiently small fixed multiple of $`\log n`$ rounds keeps at least $`n^\xi`$ bits for any fixed $`\xi\in(\theta/\gamma,1)`$. The lists can depend arbitrarily on prior signs, including equality. If the addition's support is then affine, [one actual vertex](rounds.md#3-length-and-physical-price) wins on every remaining row.

In particular polynomial-size bounded-fan-in affine and maximum circuits of depth $`o(\log^2 n)`$ retain $`n^{1-o(1)}`$ bits at one vertex. For binary gates take groups of $`\lfloor(\log_2 n)/4\rfloor`$ layers and unfold each gate in its group as in [the polynomial case](rounds.md#3-length-and-physical-price). This gives $`O(n^{1/4})`$ nodes per tree, hence at most $`\exp(n^{1/2})`$ comparisons over all branch choices and gates in a group for large $n$. The base of the logarithm can be changed for other fixed fan-ins. Depth includes the linear gates.

The [folded interval](rounds.md#4-why-charging-these-rounds-to-a-lift-fails) still has too many pieces at cost $`2n^2`$ even allowing this many comparisons in $`O(\log n)`$ rounds. It tests the depth inference, while [the sparse flow consequence](girth.md) tests the physical cost without a depth assumption.
