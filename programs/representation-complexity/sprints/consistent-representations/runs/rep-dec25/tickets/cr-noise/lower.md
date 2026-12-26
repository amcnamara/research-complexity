# A fixed binary source with a polynomial noise tolerance in the width

RANK · `cr-noise` · 26 December 2026 UTC · Candidate hand proof using [the pointwise response lemma](response.md) at `660c4b8c42f6272e3ce9fa19bd9fd5a320ba0abb`. Independent review and priority open.

## Bound and promises

There is a single stationary binary source given by one time-homogeneous real quantum instrument with dimension at most 69,336. At length $N$ replace each output independently by a fresh fair bit with probability $`\tau`$. This is the only parameter of the experiment allowed to depend on the horizon. For integer $`W\ge1`$ and absolute constants $`a,A,c,C\gt0`$, the following implication holds.

```math
 0\le\tau\le a(2W)^{-A}
 \quad\Longrightarrow\quad
 \log M\ge cN\exp(-C\log^3(2W))-C+2\log(1-\delta).
 \qquad (1)
```

Here $`0\le\delta\lt1`$ bounds total variation on the entire observed word from

```math
 Q(x)=\frac{\sum_{j=1}^M|f_j(x)|^2}{\sum_{z,j}|f_j(z)|^2}.
```

The denominator must be positive. Each scalar complex term chooses any subcubic tree, one labelled bit per leaf, edge dimensions at most $W$. Allow arbitrary phases, entries, precision, order and topology for each term separately, fixed before observation. No local discards are allowed inside a term. The paid external label uses $`\lceil\log_2 M\rceil`$ bits. Logarithms are otherwise natural. Constants are asymptotic and very large. We count representation costs only.

The same implication holds for a one-dependent stationary source on 64 letters with dimension 216 and independent **letter** replacement. The binary version addresses the effect of noise on all physical bits, including synchronization and control bits.

## A stationary instrument with a separator that survives noise

Use input dimension $D=72$, buffer dimension $`2D`$ and total dimension $H=216$. Vectors are $`(x,y)`$ with two banks in $y$. Let $`e_0,e_1`$ be the first two coordinate vectors in the input register, included into the whole space. Write $`\Delta(X)=\mathrm{tr}(X)I/H`$. Each active symbol has a raw completely positive map $`T_a`$, scaled by $`\gamma^2`$ with $`\gamma=2^{-12}`$. A vector operation $K$ means the raw map $`X\mapsto KXK^\top`$, summing over indicated alternatives. Unchanged registers stay fixed. The first five bits of the symbol are an address given below as a decimal number. The last bit selects a column.

| Address | Bit zero | Bit one |
| --- | --- | --- |
| 3 | Half, halve the buffer | Clear, zero the buffer |
| 5 | Cycle the input left | Cycle the full buffer left |
| 6 | Add $`x_1/4`$ to the first buffer coordinate | Subtract $`x_1/4`$ there |
| 9 | Read, two maps sending $`(x,y)`$ to $`(y_j,0)`$ for banks $j$ | Unused |
| 10 | Reset to $`e_0`$ | Finish, test $`e_0`$ |
| 12 | Prepare zero | Prepare one |
| 17 | Test zero | Test one |

The coordinate $`x_1`$ here means the first input coordinate. Prepare $i$ is $`X\mapsto\mathrm{tr}(X)e_i e_i^\top`$. Test $i$ is $`X\mapsto(e_i^\top X e_i)I/H`$. Reset is Prepare zero and Finish is Test zero.

Every address in the table has Hamming weight two. Complete the weight-two symbols to total map $`\Delta/4`$, and separately complete the weight-three symbols to $`\Delta/4`$, using the two symbols with address 18. To see positivity, the raw squared Frobenius sum per active symbol is at most $`2H`$, including all alternatives. The sum of outer products of scaled vectorized matrices on either shell has operator norm at most $`13\cdot 2H\gamma^2\lt 1/(4H)`$. Subtract it from $`I/(4H)`$ on the vectorized space. Reshaping a real positive factorization of the remainder gives the desired map, since scaled matrix units realize $`\Delta/4`$. The all-zero separator has map $`\Delta/2`$. Set all remaining maps to zero. The sum is $`\Delta`$. Start in $`I/H`$ and take the final trace. This gives one stationary law, independent across any omitted symbol.

Under bit replacement the flip probability is $`u=\tau/2`$. For a full frame, the observed map $`\Phi^\tau_a`$ is the weighted sum of clean maps with the channel probabilities to the observed symbol. The observed all-zero symbol has map **exactly** $`p\Delta`$, with

```math
 p=(1-u)^6/2+\big(u^2(1-u)^4+u^3(1-u)^3\big)/4 .
 \qquad (2)
```

This uses the separate shell completions. A clean delimiter proportional to $`\Delta`$ can lose that property under bit noise if the other shells are unbalanced. Under whole-symbol replacement the corresponding probability is $`(1-\tau)/2+\tau/64`$. In both cases $`p\ge1/128`$.

Use the induced trace norm on Hermitian inputs for maps. A positive map's norm there is its largest output trace over states, by positive and negative decomposition. In particular every clean symbol has norm at most one. For each active symbol use the effective map after removing the common factor. Both channels satisfy

```math
 \|\gamma^{-2}\Phi^\tau_a-T_a\|_{1\to1}\le 6\gamma^{-2}\tau .
 \qquad (3)
```

The transition on symbols is doubly stochastic, and twice the missing mass on the diagonal is bounded by $`2(1-(1-u)^6)\le6\tau`$ or by $`2\tau`$. We only use this bound at individual gates.

## A window and the single-copy tests

Use the symbols of [response (1)](response.md#statement), including $`k,T,d,r,m,h,s`$. In particular $`\log_2 m=10^{12}k`$. Assume

```math
 W^{T+1}\le d,\qquad 0\le\tau\le m^{-200000}.
 \qquad (4)
```

There are $`S=(T+2)k`$ rotation positions. Reserve $`n=12kS`$ equal-length slots and two more individual sites for Reset and Finish. Define

```math
 b=200000\log_2 m,\qquad l=2+b(1+2D(3D+1)),\qquad
 P=2+nl,\qquad \rho=\gamma^{2P}.
 \qquad (5)
```

Thus $P$ is even and $`O(k^3)`$. A trial consists of $`P+2`$ complete frames. Success requires observed separators at both ends and imposes **no** other condition. Its map is $`p^2\Delta`$ since the unobserved interior applies $`\Delta`$. The conditional interior law on full six-bit frames is

```math
 L(a_1,\ldots,a_P)=\mathrm{tr}\big(\Phi^\tau_{a_P}\cdots\Phi^\tau_{a_1}(I/H)\big).
 \qquad (6)
```

The map for fixed interiors equals $`p^2 L(a_1,\ldots,a_P)\Delta`$. This prices noisy successes even when both neighbors are observed.

Use all addresses in (6) as control $C$, leaving the $P$ final bits as payload. Apply [independent-copy amplification](../cr-width/amplification.md) at `b3668b1cb35d9da71248c3bd95af031a2cac651c`, [checked](../cr-amplify/review.md) at `cb0cde52ac49f258a5e3d82db2fc85009f388d48`. We verify two hypotheses. For every fixed nontrivial payload split, the conditional probability-root matrix $`B_C`$ at that split must satisfy $`\mathbb E\|B_C\|_{\rm op}^2\le e^{-\alpha}`$. For every fixed rooted payload tree $U$ with one extra output leg of dimension at most $W$ included in its degree, let $`a_U(C)`$ be the supremum affinity to the conditional law among normalized width-$`W`$ squared vector norms on that tree. Require $`\mathbb E a_U(C)^2\le e^{-\beta}`$. The topology precedes the controls, but every entry may depend on them. Affinity is $`\mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}`$.

### Copied pairs with leakage

Choose either parity of adjacent pairs in the payload. Give each pair the Prepare and Test addresses, in that order. Give unmatched endpoints the Prepare address. After dividing by $`\gamma^2`$ per site, each clean pair with payload $i,j$ sends $X$ to $`\mathbf1_{i=j}\Delta(X)`$. An unmatched endpoint has unit trace on states for either choice. Divide by two per pair or singleton and keep the observed bits in classical output registers. Each resulting clean operation, including the sum over its outputs, is trace preserving.

By (3), each such noisy operation with the same scaling is within $`O(\tau)`$ of its clean operation in induced trace norm, since there are at most four outputs and two fixed gates. For earlier classical outputs apply the bound blockwise and sum. Telescoping over at most $P$ operations costs at most $`(1+C_0\tau)^P-1=O(P\tau)`$ for an absolute $`C_0`$. Thus the control probability is at least $`\rho/2`$ for large $k$ and the conditional payload law is within TV $`1/128`$ of independent fair copied pairs and fair singletons. The normalization uses a mass tending to one **after** those divisions. In particular its probability root is within Euclidean distance $`1/8`$ of the clean one.

Every split crosses an adjacency on one of these controls. On the corresponding clean control a crossing pair bounds the operator norm by $`1/\sqrt2`$ by tensor product. Allowing the perturbation gives squared norm below $`3/4`$. Hence take $`\alpha=\rho/8`$. If an edge of a rooted tree crosses more than $4k$ adjacencies, one parity has more than $2k$ crossing pairs. For the clean control the singular-value estimate [in amplification (3)](../cr-width/amplification.md#one-packing-gives-both-tests) bounds affinity by $`\sqrt W 2^{-k}`$. The estimate allows the output coordinate on one side. Add $`1/8`$ for the probability-root perturbation to get squared affinity below $`3/4`$ for large $k$. This gives mean loss at least $`\rho/8`$ in this case.

### Routing whole slots

In the remaining rooted case every edge crosses at most $4k$ adjacencies. Use the [whole-slot selection](../cr-homogeneous/windows.md#obtaining-one-admissible-choice-of-slots) at `3065c558e05d1dd2d9a89eaf0e0a3b668f2f507f`. In detail each edge is in at most $4k$ slot hulls, since each such hull supplies a distinct crossing adjacency within its interval. Every internal vertex lies in at most $6k$ hulls by the degree rule. Picking a deepest remaining hull top and deleting all intersecting hulls costs at most $6k$ per pick, since they all contain that top. There are at least $`2S`$ pairwise disjoint picked hulls. Contract them and span their marked vertices and the output leaf by a minimal tree. With $J$ marked vertices at most $`(J-1)/2`$ of them have degree at least three by summing degrees. Thus $S$ picked hulls have at most two exits each toward the others or the output. Keep those $S$ in time order.

At the first and last individual sites fix Reset and Finish. Each skipped slot uses only Clear. Each retained slot has a prescribed address string. Its payload will encode a single rotation. A segment of at most $`T+1`$ retained slots can therefore vary the function of the complementary rotations and the output index in a span of dimension at most $`W^{2(T+1)}\le d^2`$. Indeed cut the at most two exits for each of its hulls and expand the indices. No component involving that segment then supplies a complementary variable or the output index. Earlier pins outside the retained slots are constants. The cuts never split any retained hull. This is simultaneous on one function. No tree construction inside a slot is assumed.

### Raw rotation transfers

A layer is designed to implement the transfer in [response (2)](response.md#statement) with an output flag on the last slot. Keep the hidden bit on the first two input coordinates. For one layer identify $`\mathbb R^{72}`$ with eight copies of $`\mathbb R^9`$, indexed by the triples $`a=(i,j,\omega)`$. Write $`e_a'`$ for the corresponding coordinate vector among the last eight in nine dimensions. The following are the desired matrices in slot order. Each slot has a $`2D\times D`$ stack, using just the first bank and zero in the second if no flag is needed.

1. For $G$, map input coordinates $`x_i`$ for the two hidden states to the eight blocks $`x_i G e_a'`$, ignoring the rest.
2. For $`g_T,\ldots,g_1`$, apply the transpose of that rotation to each of the eight blocks.
3. For $`g_0`$ put in bank $`\omega`$ and hidden coordinate $j$ the sum over $i$ of the inner products of the corresponding blocks with $`g_0e`$. Zero the other output coordinates.

The resulting entries are $`(\Pi G^\top g_T\cdots g_0 e)_a`$. All slot entries lie in $`[-1,1]`$. The full layer, including the local flag, has norm at most $`\|z\|`$ on **every** incoming vector when the unused coordinates are discarded by the first slot. This includes arbitrary incoming buffer contents by the initial Clear below.

Start an active slot with Clear. Round the desired stack toward zero to $b$ binary places, saturating magnitudes at $`1-2^{-b}`$. Load digit matrices least significant first, using Half then the following full scan. For each row and input position use two additions followed by one input cycle. Two pluses add half that coordinate, two minuses subtract half, and a plus followed by a minus does nothing. After each row cycle the buffer. The orientations are restored and the buffer has updated as $`y\mapsto(y+Mx)/2`$ for the signed digit matrix $M$. End the slot with Read. This implements the rounded stack, clearing the buffer, with the two alternatives of Read summed after squaring. It uses exactly (5)'s slot length.

The address pattern is common to all angles at each position. There are finitely many choices, each measurable in that rotation. **No injectivity is needed.** We test the value at the resulting physical word without summing different encodings for one argument or defining a decoded probability law.

### Why a program remains accurate after noise

Evaluate (6) on such a word and divide by $`\rho`$. Every operation is now as in (3). Allocate skipped slots to adjoining layers in time order, with any leading and trailing ones inside the first and last layers. Leave the outer Reset and Finish separate. For each layer let $K$ denote the ideal map from the unrounded stack products and $`\widetilde K`$ the actual noisy product after division by the common factors.

Every contiguous portion of **one** clean programmed layer has bounded norm by a constant independent of $b,k$. In a partial digit scan the input norm is preserved and there are at most $`4D^2`$ additions of magnitude at most one quarter the input norm. Each complete digit includes a halving, so the geometric sum bounds the buffer for any run of digits including partial ends. Read has bounded induced trace norm and Clear is contractive even on arbitrarily long skipped intervals. There are at most $`T+2`$ active slots per layer. Multiplying these fixed bounds gives one constant $B$ for any portion, however large that constant may be. A stack acting on vectors gives a map norm bounded by its squared operator norm.

Expand the product by the subset of positions where one takes the difference in (3). A subset of size $j$ leaves at most $`j+1`$ clean portions. Thus the noise cost per layer is at most $`B((1+6B\gamma^{-2}\tau)^P-1)`$. Rounding costs $`O(2^{-b})`$ per layer, because each stack has a fixed number of entries, the maps are quadratic on bounded stacks and only a fixed number of active slots are composed. Under (4), for all sufficiently large $k$,

```math
 \|\widetilde K-K\|_{1\to1}\le m^{-190000}.
 \qquad (7)
```

The individual Reset and Finish satisfy the same estimate. The ideal composition on the initial mixed state, followed by trace, gives precisely (2) of the response lemma by the prescribed reset, hidden path sum, flag summation and final test.

For a specified test in that lemma, divide both maps of each center and displacement layer by $`s^2`$. By (7) all resulting errors are at most $`m^{-120000}`$ since $`s\ge h/2`$. All ideal maps now have norm at most one. A center is the **zero map** even if the previous layer suffered an error. A displacement gives exactly the transfer of its target direction after scaling. Let $v$ be the number of centers and displacements together and $`c_0`$ the number of centers. With $q$ the ideal target value, we obtain uniformly on all tests

```math
 \left|s^{-2v}\rho^{-1}L(w)-q\right|
 \le
 \begin{cases}
 m^{-110000} & c_0=0,\\[0pt]
 2m^{-120000c_0} & c_0\ge1.
 \end{cases}
 \qquad (8)
```

When there is no center, telescope the $`k+2`$ scaled maps. Otherwise $`q=0`$ and each center has norm at most $`m^{-120000}`$ in the actual product. The other factors together have norm at most $`(1+m^{-120000})^{k+2}\le2`$. This multiplicative suppression is the reason to implement raw stacks. Normalizing a complete rotation by the square root of its alphabet size would introduce a very large relative error.

### The rooted test

Fix the address pattern $`C_*`$ above, of probability $`p_*`$ under (6). It is positive since one can choose all layers to preserve the zero hidden path with one flag, giving $q=1$ in (8). Set

```math
 \beta=\rho^2 m^{-160000 k}.
 \qquad (9)
```

For a normalized rooted competitor at this control let $`a_*`$ be its affinity and $`Q_*`$ its conditional payload law. If $`p_*(1-a_*^2)\le\beta`$, then for **each** coded word with payload $z$,

```math
 |p_*Q_*(z)-L(w)|\le p_*\sqrt{1-a_*^2}\le\sqrt{\beta}.
```

This uses the event characterization of TV and the probability-root upper bound on TV. Scale that one vector amplitude by $`\sqrt{p_*/\rho}`$, substitute the slot encodings, and pad the output with zeros to dimension $d$. This gives a function $f$ with the first two properties of [response](response.md#statement). Its additional absolute squared-norm error in (8) is at most

```math
 s^{-2k}\sqrt\beta/\rho\le m^{-19000k}.
```

Indeed $`s^{-2}\le m^{60001}`$. Since $`c_0\le k`$, (8) and this error imply (3) of the response lemma. That contradiction excludes every such competitor. Taking suprema gives the asserted mean squared loss at least $`\beta`$ using only this one control, chosen for the given topology. Missing proposal cells have zero conditional contribution. The high-crossing case loses at least as much. Thus the independent-copy hypotheses hold with $`\alpha=\rho/8`$ and (9), using $`1-x\le e^{-x}`$.

## Paying for synchronization and the whole word

For the binary law, emit each six-bit word in order with a uniformly random initial phase. At a frame start apply the fixed instrument and store the chosen outcome to deliver the other five bits. The register dimension is at most $`216(1+5\cdot64)=69336`$ including all classical labels. Dephase those labels and apply the required maps between sectors. Start in the uniform mixture of the six unconditional states obtained after zero through five steps from the frame-start state. After six steps that state is restored, so this initialization is stationary, including correlations with pending bits. In dimension $`D'`$ one may take at most $`(D')^2`$ real Kraus choices per symbol by factoring the real Choi matrix, with up to another factor $`(D')^2`$ in local endpoint indices for initialization and final trace. Only dimension $`D'`$ crosses a cut. There is no unpriced clock.

Given a fixed phase, there are at least $`F_N=\max(0,\lfloor N/6\rfloor-1)`$ complete frames. Take $`J=\lfloor F_N/(P+2)\rfloor`$ disjoint trials. Reveal success flags, **entire** failure words, partial frames and any unused bits. Within successes pin the observed separators only. By the map identity after (6), conditioned on any positive cell the remaining interiors are independent copies of $L$. This is unchanged by any correlations with partial initial or final frames. Before failure words are revealed the count is binomial with parameters $J,p^2$, since each success probability is constant given any past at a frame boundary. Conditioning on an individual cell fixes coordinates, preserving the proposal tree with no adaptive changes.

On a cell with $j$ successes, the [checked amplification bound](../cr-amplify/review.md) gives squared affinity for one normalized term at most $`e^{-\lambda j}`$ with

```math
 \lambda=\min\left(\frac{\alpha}{4},
         \frac{\beta}{\max(1,8\log W/\alpha)}\right).
```

Cauchy–Schwarz across the cells bounds unconditional squared affinity by the target average of those bounds, including zero on deleted proposal cells. The binomial sum is $`(1-p^2+p^2e^{-\lambda})^J\le e^{-Jp^2\lambda/2}`$. See [the formal partition sum](../cr-homogeneous/Windows.lean) at `3065c558e05d1dd2d9a89eaf0e0a3b668f2f507f`. For any mixture in either argument, square-root subadditivity and Cauchy–Schwarz bound squared affinity by the sum of component squared affinities. Pay for the six hidden phases and the $M$ terms to obtain

```math
 (1-\delta)^2\le6M\exp(-Jp^2\lambda/2).
 \qquad (10)
```

For the stationary 64-letter version with whole-symbol replacement, split each proposal leaf into a six-bit subtree storing partial assignments, with edge dimensions at most $`\max(W,64)`$. There is no phase and $`F_N=N`$. All estimates apply with this adjusted width. This version has no correlations across an omitted letter.

In the binary case take $`k=\max(k_0,2+\lceil (T+1)\log_2 W\rceil)`$ for a sufficiently large absolute threshold $`k_0`$. This gives the first condition of (4), and the second follows from the premise of (1) with suitable $a,A$. By (5) and (9), $`\log(1/\lambda)=O(k^3)`$. Equations (2) and (10) now give (1), absorbing the floors and bounded initial lengths in the additive constant. The constant width change for symbol noise can be absorbed in the same way.

## Adverse cases and checks

**Whole-law perturbation really fails.** In clean binary observations there is a phase in which no complete frame is all ones. In noisy observations, for any one phase and any underlying clean bits, independent replacement gives probability at least $`(\tau/2)^6`$ of all ones at each disjoint frame. Thus clean versus noisy TV is at least $`1-6\exp(-F_N(\tau/2)^6)`$. For $`\tau=\exp(-(\log\log N)^2)`$ it tends to one, even though (1) excludes polylogarithmic width for lists of size $`\exp(N^{1-\eta})`$ at every fixed $`0\lt\eta\lt1`$. In contrast to a whole-word perturbation, (8) controls individual programmed inputs before any repetition.

**Reproduction.** Run `python3.13 -B shells.py` with NumPy. [The tests](shells.py) check a classical two-coordinate version of the shell completion at five noise levels. Swapping the two Prepare codes keeps the unconditional and clean delimiter maps unchanged but breaks the delimiter identity at all three intermediate rates. The 65 map estimates and both eight-site pair tests use exact fractions. Nine finite loader settings, nine full 72-dimensional raw layer tests and 432 phase and length cases passed. Exponent checks include the failure of a single small error to offset arbitrarily many center weights. These do not instantiate the asymptotic block. The uniform analytic and tree arguments are hand proofs and are unreviewed.
