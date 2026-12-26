# A single stationary test for unequal row supports

RANK · `cr-support` · 26 December 2026 UTC · Candidate hand proof for [robust](../../../../../../OBLIGATIONS.md)

## Statement

Fix a finite input alphabet of size $`q\ge2`$. There is **one** stationary real instrument source on that alphabet, independent even of the observation channel, with dimension at most

```math
 D_q=216\big[1+64(12(q-1)-1)\big].
```

Let $K$ be any fixed memoryless observation channel on this alphabet, with finite output alphabet and at least two rows of different supports. For integer $`N,W\ge1`$, compare its observed law at length $N$ with

```math
 Q(y)=\frac{\sum_{j=1}^M|f_j(y)|^2}{\sum_{x,j}|f_j(x)|^2}
```

at whole-word total variation at most $`0\le\delta\lt1`$. The denominator is positive. Each scalar complex amplitude has its own tree of maximum degree three, one physical output letter per labelled leaf and edge dimensions at most $W$. Allow any order, topology, phases, precision and entries separately for each term, channel and horizon. Fix each tree before observing the word. There are no internal discarded indices in a term. The external label costs $`\lceil\log_2 M\rceil`$ bits. With constants $`c,C\gt0`$ depending on the channel and alphabet,

```math
 \log M\ \ge\ cN\exp\big(-C\log^u(2W)\big)-C+2\log(1-\delta).
 \qquad (1)
```

Logarithms are natural unless specified. We give two derivations on the **same** source.

* $`u=8`$ uses the [independently checked finite rotation test](../cr-segments/rotation.md) at `f9904e97f290568778e0a223f9b663f66b8be43f`. This suffices for the support classification.
* $`u=3`$ uses the stronger [pointwise lemma](../cr-noise/response.md) at `660c4b8c42f6272e3ce9fa19bd9fd5a320ba0abb`. The earlier finite-test review does not cover this lemma.

Neither derivation of (1) here has been independently reviewed. The common new step is to charge the original physical leaves even if the proposal separates all copies of each encoded bit.

## Source and phase

Use the [clean gate instrument](../cr-noise/lower.md#a-stationary-instrument-with-a-separator-that-survives-noise) at `925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1` before any output noise. Its outcome has five address bits and one data bit. Here are the ingredients used below, with $`D=72`$, $`H=3D`$, $`\Delta(X)=\mathrm{tr}(X)I/H`$ and $`\gamma=2^{-12}`$.

* Active outcomes have maps $`\gamma^2 T`$ for the raw operations below. On the register $`(x,y)`$ with $D$ inputs and $`2D`$ buffer coordinates the vector operations act by congruence. Address 3 halves the buffer or clears it. Address 5 cycles the input or the buffer one position left. Address 6 adds or subtracts one quarter of the first input coordinate at the first buffer coordinate. At address 9 data zero reads one target bank of size $D$ into the input and clears the buffer, summing the two bank alternatives incoherently.
* At address 12 data $i$ prepares coordinate $i$ in the input with the incoming trace as its weight. At address 17 it tests coordinate $i$ and returns the maximally mixed state with that weight. Coordinates start at zero. At address 10 data zero prepares zero (Reset) and data one tests zero (Finish).
* The all-zero outcome is $`\Delta/2`$. Two unused codes at address 18 complete the other operations, grouped by total Hamming weights two and three, to $`\Delta/4`$ each. Indeed the 13 scaled active outcomes have total squared Kraus Frobenius norm at most $`13\cdot 2H\gamma^2\lt1/(4H)`$, so subtracting either group's Choi matrix from $`I/(4H)`$ leaves a real positive matrix. All remaining outcomes have zero maps. Thus the unobserved operation is $`\Delta`$. Start at $`I/H`$ and end by trace.

Emit the six bits in order, each by the same [pair encoder](channels.md#one-encoder-for-all-channels) at `91b13131b030071739d11b779356afb3ddd870fe`. One frame has $`L=12(q-1)`$ input letters. At a frame start apply the gate instrument once and emit the first input. Retain the gate outcome and position for the other $`L-1`$ emissions. Dephase these classical labels at each step. The start label and $`64(L-1)`$ pending labels give the stated dimension. After $L$ steps the unconditional state from the initial frame start has returned to itself. Initialize at the equal mixture of its first $L$ successive states, counting the start. The one-step instrument thus has a stationary state, including any correlation with the pending letters. There is no public clock. Each input symbol needs at most $`D_q^2`$ real Kraus choices by Choi factorization, with up to another factor $`D_q^2`$ for initial and final local indices. Only $`D_q`$ persists between sites.

After fixing a phase for analysis, split off by individual coordinate values all independent positions of complete frames specified in [channels (1)](channels.md#one-encoder-for-all-channels). In each encoded bit retain $R$ distinct physical output positions, with product conditional laws $`Q_i`$, certifying words $`c_i`$ of probability $p$ and split loss $`\kappa`$ from [channels (2)](channels.md#free-outputs-and-a-split). The identical-row positions factored out are independent even of the register. A complete frame observed at the six prescribed certifying words of outcome $a$ has map $`p^6\Phi_a`$ for the original clean outcome map $`\Phi_a`$. Other observations can have many explanations. Summing over all frame observations gives $`\Delta`$.

## A trial and its two tests

For a window of $P$ frames write $`L_P`$ for the law on retained physical sites starting in $`I/H`$ and taking final trace. Use a trial of $`P+2`$ frames. Success means the two endpoint frames each show the **specific** certificate for the all-zero outcome. Leave the interior free. For each observed interior $w$ the trial map on success is

```math
 \sigma L_P(w)\Delta,\qquad \sigma=p^{12}/4.
 \qquad (2)
```

Indeed each endpoint map is $`p^6\Delta/2`$. Success summed over interiors is $`\sigma\Delta`$ and aggregate failure is $`(1-\sigma)\Delta`$. This uses no detection or alignment assumption about an observer.

Use all $`5RP`$ observed address positions as control $`C_0`$, leaving $`RP`$ observed data positions as payload. The [product theorem](../cr-width/amplification.md#statement) at `b3668b1cb35d9da71248c3bd95af031a2cac651c`, [checked](../cr-amplify/review.md) at `cb0cde52ac49f258a5e3d82db2fc85009f388d48`, needs two estimates on $`L_P`$. Use affinity $`A(P',Q')=\sum_y\sqrt{P'(y)Q'(y)}`$.

1. For each nontrivial split of the payload, the conditional probability-root matrix $`B_{C_0}`$ has $`\mathbb E\|B_{C_0}\|_{\rm op}^2\le e^{-\alpha}`$.
2. For each rooted payload tree $U$ with one open output leg of dimension at most $W$, counted toward the degree bound of three, let $`a_U(C_0)`$ be the supremum affinity to the conditional law among normalized squared vector norms on that tree of width at most $W$. Require $`\mathbb E a_U(C_0)^2\le e^{-\beta}`$. The topology precedes the control, but all entries can be optimized after the control.

Set the integer parameters, for sufficiently large $k$, by

```math
 \begin{aligned}
 T&=100000,\qquad d=2^{k-2},\qquad W^{T+1}\le d,\qquad S=(T+2)k,\\[0pt]
 J_0&=\lceil 2/\kappa\rceil,\qquad B=2(2R-1)J_0 k,\qquad n=3BS,\\[0pt]
 P&=2+n\ell,\qquad \rho=\gamma^{2P},\qquad \xi=p^{6P}\rho .
 \end{aligned}
 \qquad (3)
```

Here $n$ slots of $`\ell`$ frames each lie between two individual frames. The slot length will depend on the chosen rotation test. In particular $P$ is even. Payload adjacency means consecutive retained data sites in physical order, ignoring all addresses.

### Edges crossing many adjacencies

Take either matching of consecutive **frames** by parity. For each pair certify the Prepare and Test addresses in that order. At unmatched endpoints certify Prepare. No data positions are pinned. For clean data $`i,j`$ the raw pair map is $`\mathbf1_{i=j}\Delta`$. A singleton Prepare has unit trace on every state for either bit. If there are $g$ groups including singletons, the control therefore has mass $`p^{5P}\rho\,2^g`$ and the conditional data are independent fair bits per group passed through $`Q_i`$ or $`Q_i\otimes Q_i`$. In particular certifying addresses introduces no preference between data values.

Every payload adjacency lies inside a group on at least one parity. Every nontrivial split crosses some adjacency. Choosing a parity covering it gives loss at least $`\kappa`$ on that control by [channels (2)](channels.md#free-outputs-and-a-split), so we may take

```math
 \alpha=p^{5P}\rho\kappa .
 \qquad (4)
```

For a rooted tree edge crossing more than $B$ adjacencies, some parity splits at least $`J_0 k`$ groups, since at most $`2R-1`$ adjacencies can be internal to one group. The squared conditional root norm is then at most $`e^{-\kappa J_0 k}`$. The amplitude rank across this edge, keeping the terminal index on its side, is at most $W$. Thus squared affinity is at most $`W e^{-\kappa J_0 k}\le1/2`$. In detail, in a singular expansion take entrywise magnitudes on the side away from the output and pointwise Euclidean norms over the output on the other side. Both vectors have norm one per singular term. The triangle inequality followed by Cauchy–Schwarz on the singular values costs at most $`\sqrt W`$ in affinity. The mean squared loss is at least $`p^{5P}\rho/2`$.

### Edges crossing few adjacencies

Suppose instead each edge crosses at most $B$ adjacencies. Mark the minimal subtree, or hull, of the $`R\ell`$ data sites of each slot, using **all** its retained positions. At most $B$ hulls use an edge, because each such hull supplies a distinct crossed adjacency within its slot. Each internal vertex meets at most $`3B/2`$ hulls by counting incident edges twice per passing hull. A leaf belongs to at most one.

Root at the output. Repeatedly pick a remaining hull whose nearest vertex to the root is deepest, deleting all remaining hulls meeting it. Each deleted hull contains that vertex by comparability of the two nearest vertices on the path to an intersection point. This gives at least $`2S`$ vertex-disjoint hulls. Contract them to marked vertices and span them and the output by a minimal subtree. With $j$ marked vertices, summing degrees shows at most $`(j-1)/2`$ marked vertices have degree at least three, since unmarked nonterminal vertices have degree at least two. Keep $S$ marked hulls having at most two exits each in that span, in chronological order.

We can substitute any local function of one rotation into the observed data of a retained slot. All omitted slots and the two end frames will have fixed data. For any segment of at most $`T+1`$ retained slots the resulting vectors, as those rotations vary, are functions of the **complementary rotations and output index** in a span of dimension at most

```math
 W^{2(T+1)}\le d^2 .
 \qquad (5)
```

Cut the exits in the spanning subtree of the segment's individual marked hulls, at most two per hull. Branches outside that span have only fixed inputs. No cut splits a retained hull. Expanding the cut indices separates every varied slot from the complementary variables and the output. The same function satisfies all these rank bounds simultaneously. This is the [slot argument](../cr-homogeneous/windows.md#obtaining-one-admissible-choice-of-slots) with the number of original output sites per slot charged in (3). In particular no rank estimate is made on partially decoded slots.

## One program control for the chosen slots

At the first and last frames use Reset and Finish. Fill skipped slots with Clear. In the $S$ retained slots program $k$ layers of rotations, each ordered $`G,g_T,\ldots,g_0\in SO(9)`$. Put $`e=(1,0,\ldots,0)`$, let $`\Pi`$ keep the last eight coordinates, indexed by triples of bits $`(i,j,\omega)`$, and define

```math
 \begin{aligned}
 z&=\Pi G^\top g_T\cdots g_0e,\\[0pt]
 F(z_1,\ldots,z_k)&=\sum_{\omega\in\{0,1\}^k}
 \left(\sum_{i_1,\ldots,i_{k-1}}\prod_{a=1}^k z_{a,i_{a-1},i_a,\omega_a}\right)^2,
 \qquad i_0=i_k=0 .
 \end{aligned}
 \qquad (6)
```

The following specifies the [raw stack implementation](../cr-noise/lower.md#raw-rotation-transfers) in the clean case. Each slot loads a $`2D\times D`$ matrix with entries in $`[-1,1]`$, then reads its two banks as alternative maps. Use only the first bank until the final slot of each layer.

1. For $G$ put $`x_iG e'_{i,j,\omega}`$ in each of eight nine-dimensional blocks of that bank, ignoring other input coordinates. Here $`e'`$ denotes the corresponding coordinate vector among the last eight.
2. For $`g_T,\ldots,g_1`$ act by the corresponding transpose on each block.
3. For $`g_0`$ take the inner product of each block with $`g_0e`$, summing over $i$ at coordinate $j$ of bank $`\omega`$. Other coordinates are zero.

The layer maps the two incoming coordinates to the matrix with entries $`z_{i,j,\omega}`$, rows $`(j,\omega)`$ and columns $i$. It has Frobenius norm at most one. Reset prepares input zero, and summing over the independent Read flags after Finish gives exactly (6).

For $b$ binary places round magnitudes down, clipping at $`1-2^{-b}`$ and restoring signs. Start a slot with Clear. For each digit from least to most significant, halve the buffer and scan every row and input coordinate. Apply two signed quarter additions to add half that input, subtract half, or cancel. Cycle the input once per coordinate and the buffer once per row. Each scan restores both orientations, implementing $`y\mapsto(y+Mx)/2`$ for a signed digit matrix $M$. End with Read. Thus

```math
 \ell=2+b\big(1+2D(3D+1)\big).
 \qquad (7)
```

The address pattern is fixed across all choices of rotations. Pin its certifying words, giving one control $`C_*`$ of probability $`p_*`$. For each rotation tuple $v$ evaluate the data at its specific certificates $`w(v)`$ for the rounded program including all fixed sites. From [channels (1)](channels.md#one-encoder-for-all-channels),

```math
 L_P(C_*,w(v))=\xi\,\widetilde F(v),
 \qquad (8)
```

where $`\widetilde F`$ is the clean rounded transfer with the common factors removed. Each rounded layer differs by $`O_T(2^{-b})`$ in operator norm, by telescoping a fixed number of bounded matrices of fixed dimension with at most $`2^{-b}`$ error per entry. Clear removes all previous buffer contents and a skipped slot acts identically on the input. Read restores zero buffer. The same order of error holds for the layer on density matrices in trace norm. These bounds do not grow with the number of skipped slots. The control has positive mass since arbitrary rotations can give $`F=1`$ by preserving the zero path and one flag in every layer, and $`k2^{-b}=o(1)`$ below.

Let $h$ be any unit-norm rooted vector amplitude at $`C_*`$ on the chosen tree and let $a$ be its affinity to the conditional data law. If $`p_*(1-a^2)\le\beta`$, then the event bound for TV and $`\mathrm{TV}\le\sqrt{1-a^2}`$ give, **at every tuple**,

```math
 \left|\|f(v)\|^2-\widetilde F(v)\right|
 \le \sqrt{\beta}/\xi,\qquad
 f(v)=\sqrt{p_*/\xi}\,h(w(v)).
 \qquad (9)
```

Indeed the unscaled probability discrepancy is at most $`p_*\sqrt{1-a^2}`$. Pad the output to dimension $d$. This one $f$ obeys (5). Every rotation contributes only through its own finite measurable encoding. Duplicates in the coding cause no loss because (9) is pointwise. We never infer the probability of a decoded event by summing over preimages.

### Finite test sufficient for classification

Put

```math
 b_0=10^7 k^5\big((T+1)k+2\big),\qquad
 \epsilon=2^{-b_0},\qquad b=3b_0,\qquad \beta=\xi^2\epsilon^4 .
 \qquad (10)
```

Restrict rotations to the finite angle grid of [the terminal test](../cr-segments/rotation.md#the-terminal-test) with $`36b_0`$ bits per rotation. Let $`\mu`$ be uniform on those labels and $`Z=\mathbb E_\mu F`$. The reviewed test excludes a normalized complex vector amplitude of dimension at most $d$ with (5) on every segment $`g_j,\ldots,g_0`$ and squared-norm law within TV $`\epsilon`$ of $`\mu F/Z`$. The labels within a slot are arbitrary inputs to its encoding. The test imposes no separate rank premise within a label.

For clarity, $`Z\ge\exp(-O_T(k))`$ for large $k$. For independent Haar rotations the mean is $`2^{2k-1}9^{-k}`$ by the diagonal second moment and vanishing cross terms. Angle density relative to uniform angles is bounded per rotation for the spherical-coordinate map used by the test. Thus uniform continuous angles give at least an exponentially small mean by nonnegativity. Replacing angles by their bin midpoints changes (6) uniformly by at most $`O_T(k8^k2^{-b_0})`$, negligible here. This is the normalizer estimate in the [original construction](../../../../../../../../metrics/information-dec20b/j20-rank-fixed-puri.md).

The ideal layer is contractive. Keeping all flags as orthogonal coordinates, telescoping bounds the squared-norm discrepancy from rounding by $`O_T(k2^{-b})\le\epsilon^2`$ for large $k$. By (9), $`|\|f\|^2-F|\le2\epsilon^2`$ everywhere on the grid. Set $`Z'=\mathbb E_\mu\|f\|^2`$. It is positive since $`|Z'-Z|\le2\epsilon^2`$. Multiply $f$ by $`\sqrt{\mu(v)/Z'}`$, a constant across all labels. The resulting law satisfies

```math
 \mathrm{TV}\left(\mu\|f\|^2/Z',\mu F/Z\right)
 \le \frac{\mathbb E_\mu|\|f\|^2-F|+|Z'-Z|}{2Z}
 \le \frac{2\epsilon^2}{Z}\lt\epsilon .
```

This contradicts the finite test. Normalization took place on a test function on a uniform grid, only after (5) and (9). There is no assumption that the proposal is uniform, that the program is injective or that a nonrectangular postselection preserves a tree.

### Pointwise test giving the stronger exponent

Alternatively let $`m=2^{10^{12}k}`$, $`s=\sin(m^{-30000})`$, and take

```math
 b=200000\log_2 m,\qquad \beta=\xi^2 m^{-160000k}.
 \qquad (11)
```

Use the tests in [response (1)–(3)](../cr-noise/response.md#statement). In an ordinary layer leave the vector $z$ of (6) unchanged. A center has $`z=0`$. A displacement has $`z=s\theta`$ for its specified unit direction $`\theta`$. Write $l$ for the number of centers and displacements together, $r$ for the number of centers, and $`F_*`$ for the ideal target with each displacement replaced by $`\theta`$.

On density matrices divide each center and displacement layer by $`s^2`$. Since $`s^{-2}\le m^{60001}`$, all resulting layer errors are at most $`m^{-120000}`$ for large $k$. Each scaled ideal layer has norm at most one and each ideal center annihilates **every** input. Hence

```math
 \left|s^{-2l}\widetilde F-F_*\right|
 \le
 \begin{cases}
 m^{-110000} & r=0,\\[0pt]
 2m^{-120000r} & r\ge1 .
 \end{cases}
```

When there are no centers, telescope the product. Otherwise every actual center contributes a factor $`m^{-120000}`$, the other layers together cost at most two, and $`F_*=0`$. From (9) the additional error after scaling is at most $`s^{-2k}m^{-80000k}\le m^{-19000k}`$. Thus simultaneously on every test

```math
 m^{3000r}\left(s^{-2l}\|f\|^2-F_*\right)^2\le m^{-12}.
```

This contradicts the pointwise lemma, whose finite encoding and segment hypotheses were verified in (5) and (9). This step uses only the clean program after dividing by its exact certificate probability. No smallness assumption is imposed on the observation channel's noise.

In either derivation (9) is impossible for every choice of rooted entries. Taking the supremum at that control, the mean loss is at least the respective $`\beta`$ since $`p_*(1-a^2)\gt\beta`$ for each candidate. This also holds in the many-adjacency case by (3). Using $`1-x\le e^{-x}`$ establishes the two requested tests.

## From trials to the whole word

At any phase there are at least $`F_N=\max(0,\lfloor N/L\rfloor-1)`$ full frames. Use $`J=\lfloor F_N/(P+2)\rfloor`$ disjoint trials. In the fixed-phase law partition by the following observations.

* Fix the independent identical-row outputs in full frames, the prefix and suffix outside the trials, and every failure word.
* For successes fix just the two observed endpoint certificates on the retained sites. Leave all retained interior sites free.

The success indicators are determined by the endpoints. Each cell fixes individual coordinates even though the collection of possible failure words is large. By (2) the $j$ successful interiors on every positive cell have law $`L_P^{\otimes j}`$, irrespective of the surrounding words, partial frames or state before the first trial. Summing out failure words and unneeded sites, (2) gives $`j\sim\mathrm{Binomial}(J,\sigma)`$.

Fix one normalized scalar proposal. At a cell of positive proposal mass, pin the indicated outputs and normalize once. Its topology on remaining sites is fixed before seeing the interior controls. With zero contribution from missing proposal cells, the product theorem bounds squared conditional affinity by $`e^{-j\lambda}`$, where

```math
 \lambda=\min\left\{\frac{\alpha}{4},
 \frac{\beta}{\max(1,8\log(W)/\alpha)}\right\}.
```

Cauchy–Schwarz across cells bounds squared affinity by the target average of these bounds. This gives $`(1-\sigma+\sigma e^{-\lambda})^J\le e^{-J\sigma\lambda/2}`$ since $`0\lt\lambda\le1`$. For either argument a convex mixture has squared affinity at most the sum of the component squared affinities, by square-root subadditivity followed by Cauchy–Schwarz on the mixture weights. Pay $L$ phases and $M$ terms with weights proportional to squared norms. Then

```math
 (1-\delta)^2\le LM\exp(-J\sigma\lambda/2).
 \qquad (12)
```

Take $`k=\max\{k_0,2+\lceil(T+1)\log_2 W\rceil\}`$ with $`k_0`$ sufficiently large. We have $`n=O_K(k^2)`$ and $`\ell=O(b)`$. In (10) this gives $`P=O_K(k^8)`$. In (11) we have $`P=O_K(k^3)`$. In both cases $`\log(1/\lambda)=O_K(k^u)`$ by (3), (4) and the displayed choices of $`\beta`$. All costs of rare addresses and assignments are in $`\alpha,\beta`$, and $`\sigma=p^{12}/4`$ is fixed. Since $`J\ge N/(L(P+2))-3`$, taking logs in (12) gives (1) with enlarged constants absorbing floors, $L$ and $`P+2`$.

In particular, at fixed $`\delta\lt1`$, fixed width forces exponentially many terms. If $`\log M\le N^{1-\eta}`$ for fixed $`0\lt\eta\lt1`$, then $`\log W=\Omega_{K,\eta}((\log N)^{1/u})`$ as $N$ grows. The classification uses only $`u=8`$. Neither rate asserts a polynomial width lower bound. Channel-dependent constants may diverge as letters disappear, two rows merge or supports change.
