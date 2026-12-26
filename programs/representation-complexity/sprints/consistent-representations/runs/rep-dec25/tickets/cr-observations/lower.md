# Auditing the stationary obstruction on the original observations

I checked [the parent proof](https://github.com/amcnamara/research-complexity/blob/521eea0a7bc5b6594c3600dd7203a0cc0e744c13/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-support/proof.md) at `521eea0a7bc5b6594c3600dd7203a0cc0e744c13` for exponent eight. Here $q$ is the input alphabet size, $N$ the observation length, $W$ the largest virtual edge dimension, and $M$ the number of scalar terms. The source cannot depend on the channel $K$. The proof can choose which events to test after fixing $K$ and the proposed term. The order matters.

## One source, including the clock

In the [clean register construction](https://github.com/amcnamara/research-complexity/blob/925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-noise/lower.md#a-stationary-instrument-with-a-separator-that-survives-noise) there are $D=72$ input coordinates and $`2D`$ buffer coordinates, giving $H=216$. Write $`\Delta(X)=\mathrm{tr}(X)I/H`$. The thirteen active codes have weights two or three. Before scaling, each code has sum of squared Kraus Frobenius norms at most $`2H`$. In particular Prepare has sum $H$, Test has sum one, Read uses two banks with sum $`2D`$, and a signed addition has sum $`H+1/16`$. With $`\gamma=2^{-12}`$ the combined Choi operator norm is at most the combined trace $`26H\gamma^2\lt1/(4H)`$. Thus each weight class can be filled to $`\Delta/4`$ by a real positive Choi remainder, with no change to the active codes. Address 18 supplies the two distinct unused codes. The all-zero code supplies $`\Delta/2`$. The Choi calculation gives complete positivity on the full register algebra.

Use the [fixed input encoder](https://github.com/amcnamara/research-complexity/blob/521eea0a7bc5b6594c3600dd7203a0cc0e744c13/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-support/channels.md) on each of six outcome bits. In a frame of $`L=12(q-1)`$ letters the frame-start subspace has dimension $H$. The first transition applies the outcome map, emits the first letter and stores the outcome and pending position classically. Each subsequent transition carries the register unchanged and emits the prescribed letter. One time-independent instrument dephases the labels, applies the indicated operations to the diagonal blocks and sums contributions landing in a common block incoherently. The remaining label count is $`64(L-1)`$. Thus the source dimension is at most

```math
216[1+64(12(q-1)-1)] .
```

Starting in the start block with $`I/H`$, exactly $L$ unobserved steps return to that full state. Averaging its orbit over the first $L$ positions gives a one-step invariant density. This retains pending-outcome correlations even in a partial first frame. We can analyze each initial phase separately at a cost of $L$ below.

## Which coordinates can be fixed

Pair the same reference input with every other letter, using the bit to decide the order of each pair. After fixing a phase, equal-row pairs in complete frames have a product law independent of all other outcomes and register transitions. They can be fixed to individual values in the later partition. Keep both coordinates of **every** nonidentical pair, even when the two supports coincide. Write $R$ for the number of remaining sites per bit.

At least one reference pair has different supports, since otherwise all supports agree. In a distinguishing orientation take $`A(y)\gt0,\ B(y)=0`$ and $`B(z)\gt0`$. Then $`(y,z)`$ and $`(z,y)`$ certify the two orders at the same positive probability. For the other retained pairs fix any attainable outputs and swap when reversing. On the retained positions the product conditional laws $`Q_i`$ therefore have specific words $`c_i`$ satisfying $`Q_i(c_j)=p\mathbf{1}_{i=j}`$ with $`p\gt0`$. The distinguishing pair may come last. The encoder never has to know which pair it is.

For the frozen test with rows $`(1,0)`$ and $`(1-e,e)`$, $`0\lt e\lt1`$, the two words are $`(0,1)`$ and $`(1,0)`$ at probability $p=e$. The word $`(0,0)`$ is ambiguous. Filling the zero with even a tiny positive probability removes certification. Conditioning a candidate on the union of both words per pair would be invalid. For example a constant amplitude on $m$ pairs would acquire rank $`2^m`$ across the two rails, since the surviving entries give a permutation. Only coordinate pins and whole-slot substitutions are used below.

## Free payload and the two parity controls

Consider $P$ complete interior frames, starting in $`I/H`$ and ending by trace. Write $`L_P`$ for this observed law on the retained coordinates. The $`5RP`$ address sites are control, the $`RP`$ data sites payload. Set $`\rho=\gamma^{2P}`$. In either adjacent matching of the even number $P$ of frames, certify Prepare and then Test for each matched pair and Prepare on unmatched frames. All data sites remain free. A matched pair of clean data $`i,j`$ acts, after removing the common scale, by $`\mathbf{1}_{i=j}\Delta`$. A singleton preserves trace for either value. For $g$ groups the address mass is consequently $`2^g p^{5P}\rho`$, and conditional on those addresses every group has an independent fair hidden bit. A group exposes $R$ or $`2R`$ independent channel uses given its bit.

Let $t$ be the minimum TV distance between the two rows of any retained pair. On each side of a split group choose one output coordinate and an event favoring bit zero. The difference between the two conditional probabilities for each event is at least $t$. The joint indicator covariance is their product divided by four, at least $`t^2/4`$. The resulting two-by-two probability table has this determinant. If its root entries are $`a,b,c,d`$ in row order, then

```math
(ad-bc)(ad+bc)\ge t^2/4,\qquad ad+bc\le1/2 .
```

Thus the product of squared singular values is at least $`\kappa=t^4/4`$ and their sum one. The largest is at most $`1-\kappa`$. To check the direction of coarse graining, take the bilinear test for the original probability root. Bound each indicator rectangle by its Frobenius norm times the two restricted vector norms. These norms form unit test vectors for the grouped root. This proves the same upper bound before grouping, without grouping the candidate.

Every nontrivial payload split breaks an adjacency inside some group on at least one of the two controls. Thus the mean squared probability-root norm is at most $`1-\alpha`$ with $`\alpha=p^{5P}\rho\kappa`$. Let

```math
J_0=\lceil2/\kappa\rceil,\qquad B=2(2R-1)J_0k,\qquad
T=100000,\quad W^{T+1}\le d=2^{k-2}.
```

If an edge of a rooted term crosses more than $B$ physical payload adjacencies, at least $`J_0k`$ groups split under one parity. This follows by counting the internal adjacencies of a group, at most $`2R-1`$. Under this control the root matrix has squared norm at most $`e^{-2k}`$ by tensor multiplication. Across the edge, put the terminal leg on its actual side. In the singular expansion of the normalized candidate flattening, use absolute values for the left vector and Euclidean norms over the terminal index for the right vector. These have norm one. Triangle inequality and the sum of at most $W$ singular values give squared affinity at most $`W e^{-2k}\le1/2`$. The mean loss is at least $`p^{5P}\rho/2`$.

## Whole slots by coloring

For a different selection proof, suppose all edges cross at most $B$ adjacencies. Put $`S=(T+2)k`$ and take $`n=3BS`$ slots, each containing $`\ell`$ frames, between Reset and Finish. Then $`P=2+n\ell`$ is even. Mark the hull of **all** $`R\ell`$ retained data leaves of each slot. Every hull using an edge has some adjacency internal to that slot separated by the edge. Distinct such hulls account for distinct crossings. There are at most $B$ such hulls. Each internal vertex belongs to at most $`3B/2`$ hulls by incident edge count. A leaf belongs to at most one.

Root at the output and process hulls in order of increasing depth of their nearest vertex. Give each the first color unused by its earlier neighbors. Every earlier intersecting hull contains the new hull's nearest vertex, by taking the path from an intersection to the root. Thus at most $`3B/2`$ colors suffice, and one color contains at least $`2S`$ disjoint hulls.

Contract each hull of this color to its own marked vertex and retain only paths from these vertices to the output. Every leaf apart from the output is marked. For $j$ marked vertices the total degree excess over two is minus two, with the output contributing minus one. If $b$ marks have degree at least three, the marked excess is at least $`b-(j-b)`$ and the remaining unmarked internal vertices give nonnegative excess. Hence $`2b\le j-1`$. Select $S$ of the remaining marks in chronological order.

For any selected slot, removing at most two exits in that span separates its variables from **all** other selected variables and the terminal leg. All unselected variables will be fixed. Expand the cut bonds to obtain a span of at most $`W^2`$ functions of the slot label, for arbitrary assignment of the other labels and terminal coordinate. For any segment of $m$ slots, apply these individual span projections on the separate label spaces. They commute because the labels are distinct. Their tensor product on the segment fixes every column of the same function and has rank at most $`W^{2m}`$. This proves the simultaneous bounds for $`m\le T+1`$ even for many-to-one maps within a slot. The [tree test](routing.py) checks individual physical edges and joint separation including the output by explicit component labels.

## One program and the finite test

Use the [finite terminal test](https://github.com/amcnamara/research-complexity/blob/f9904e97f290568778e0a223f9b663f66b8be43f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-segments/rotation.md#the-terminal-test). Its parameter $t$ there is $`T+1`$ here. The test excludes a normalized complex vector with at most $d$ entries approximating its uniform-grid law at TV at most $`\epsilon`$ if, in each layer, all suffix segments of the rotations following $G$ have row rank at most $`d^2`$ with complementary labels **and output** in the columns. The parameters match exactly with

```math
b_0=10^7 k^5((T+1)k+2),\qquad
\epsilon=2^{-b_0},\qquad b=3b_0,\qquad
\ell=2+b[1+2D(3D+1)] .
```

All $`36b_0`$ bits of a rotation index one slot. This use of the test imports the earlier analytic result. No pointwise response theorem is used.

Check the order on an input basis vector $i$. The $G$ slot sends it to block $`a=(i,j,\omega)`$ as $`G e'_a`$ for each $`j,\omega`$. The next slots apply $`g_T^\top,\ldots,g_1^\top`$ chronologically. At the last slot take the inner product with $`g_0 e`$. The coefficient reaching $j$ in bank $`\omega`$ is therefore

```math
(e'_a)^\top G^\top g_T\cdots g_1 g_0 e .
```

The eight numbers are the coordinates of $`z=\Pi G^\top g_T\cdots g_0e`$. Their Euclidean norm is at most one. Read keeps the flags of the two banks distinct in the squared norm. Reset, the $k$ layers and Finish therefore give the polynomial $F$ of the cited test, summing over paths with both endpoints zero before squaring for each flag string.

For each slot start with the buffer cleared. For one digit matrix $A$, halving first and using the two signed quarter additions per location gives $`y\mapsto(y+Ax)/2`$. Each inner scan cycles the input $D$ times, and the outer scan cycles the buffer $`2D`$ times. Thus no digit permutes the orientation for the next. Least significant first gives the intended signed dyadic stack. The frame count includes Clear and Read. Omitted slots are all Clear and act identically on the restored input. [Exact scans](gates.py) check the order, signs, clipping and final trace.

Each stack has fixed size and entrywise error at most $`2^{-b}`$ including saturation. There are only $`T+2`$ stacks per layer. Their intermediate operator norms are bounded independently of $k$ and $b$. Composing the stacked maps with previous flags retained as tensor factors costs $`O_T(2^{-b})`$ error in layer operator norm. Each ideal full layer is contractive by the bound on $z$, so telescoping over layers gives $`O_T(k2^{-b})`$ error in squared norm. In particular the rounded polynomial $`\widetilde F`$ differs from $F$ by at most $`\epsilon^2`$ for all sufficiently large $k$.

Certify the common address pattern $`C_*`$ for the chosen slots and let $`p_*`$ be its mass. For every label tuple $v$ prescribe exactly one retained data word $`w(v)`$ using its rounded program. With $`\xi=p^{6P}\rho`$, the joint probability is

```math
L_P(C_*,w(v))=\xi\widetilde F(v) .
```

This uses the same address pattern and the same factors even at skipped slots. The uniform label mean $`Z=\mathbb E F`$ obeys $`Z\ge\exp(-O_T(k))`$. Indeed independent Haar rotations give $`2^{2k-1}9^{-k}`$ by counting paths and using vanishing off-diagonal second moments. Spherical Haar densities relative to uniform angles are bounded per rotation. Passing from uniform angles to their bin midpoints costs at most $`O_T(k8^k2^{-b_0})`$ by expanding the path products. Hence $`Z\gt2\epsilon`$ eventually and some rounded program is positive, giving $`p_*\gt0`$.

Take any unit rooted vector amplitude $h$ at this control, with affinity $a$ to the conditional payload law. Suppose

```math
p_*(1-a^2)\le\beta=\xi^2\epsilon^4 .
```

For probability roots $`u,v'`$ of the conditional target and proposal, a singleton discrepancy in probabilities is at most half the sum of absolute discrepancies, since the differences sum to zero. Cauchy–Schwarz on $`|u-v'|\,|u+v'|`$ bounds its square by $`1-a^2`$. Multiplying by $`p_*^2\le p_*`$ gives

```math
\left|\xi\widetilde F(v)-p_*\|h(w(v))\|^2\right|\le\xi\epsilon^2 .
```

Consequently the vector $`f(v)=\sqrt{p_*/\xi}\,h(w(v))`$ gives $`G'(v)=\|f(v)\|^2`$ with pointwise error from $F$ at most $`2\epsilon^2`$. Counts of physical preimages play no role. Both functions are now tables **on labels**. Writing $`Z'=\mathbb E G'`$ under uniform labels, we have $`Z'\gt0`$ and

```math
\tfrac{1}{2}\mathbb E\left|F/Z-G'/Z'\right|
\le\frac{\mathbb E|F-G'|+|Z-Z'|}{2Z}
\le\frac{2\epsilon^2}{Z}\lt\epsilon .
```

On a grid of $`D_0`$ labels, divide $f$ by the one constant $`\sqrt{D_0Z'}`$ to give total squared norm one. The resulting function has rank at most $`W^{2(T+1)}\le d^2`$ on the required segments and terminal dimension at most $`W\le d`$. This contradicts the finite test. [Grid.lean](Grid.lean) verifies the singleton, rare mass and label normalization steps for arbitrary encodings.

Every choice at $`C_*`$ therefore has weighted loss greater than $`\beta`$. The supremum affinity still gives loss at least $`\beta`$, without any attainment assumption. The many-adjacency bound also suffices since $`\beta\le p^{5P}\rho/2`$ for large $k$. Thus on **each fixed rooted topology** the mean squared optimum affinity is at most $`1-\beta\le e^{-\beta}`$.

## Successes, arbitrary failure words and the list

Take disjoint trials of $`P+2`$ full frames at a fixed phase. A success fixes the two endpoint frames to the retained certificates of the all-zero code. Both endpoint maps are $`p^6\Delta/2`$. Since $`\Delta A\Delta=\mathrm{tr}(A(I/H))\Delta`$ for any interior operation $A$, the success operation with a specified interior $w$ is $`\sigma L_P(w)\Delta`$ where $`\sigma=p^{12}/4`$. The aggregate failure operation is $`(1-\sigma)\Delta`$. Individual failures need not reset anything.

Use

```math
J=\left\lfloor\frac{\max(0,\lfloor N/L\rfloor-1)}{P+2}\right\rfloor
```

trials. This many fit for every phase, losing at most one complete frame to alignment. Partition words by the positions of successes and by **all** coordinates other than retained interiors of successes. Membership is decided by the fixed coordinates. Sum out a success interior and its map becomes $`\sigma\Delta`$. Restoring a particular interior multiplies this map by just $`L_P(w)`$. In any product of boundary and failure maps, these scalar multiples factor out unchanged. Therefore each positive cell with $j$ successes has conditional law $`L_P^{\otimes j}`$, even given both partial boundary frames and the individual failure words. Summing failure words instead gives the binomial distribution of $j$ with parameters $`J,\sigma`$. This is a target-law assertion only.

Fix one normalized proposal term. On a cell of positive proposal mass, pin coordinates in its tree and prune by a rule independent of remaining controls. The normalized restriction has a scalar tree of width at most $W$ on the remaining sites, if any. The [independent-block bound (1)](https://github.com/amcnamara/research-complexity/blob/b3668b1cb35d9da71248c3bd95af031a2cac651c/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md#statement) applies with control the complete retained addresses and payload the remaining data sites of each successful interior. The first mean is at most $`e^{-\alpha}`$ and the second at most $`e^{-\beta}`$. In particular all entries can depend on those controls in the rooted test. Let

```math
\lambda=\min\{\alpha/4,\ \beta/\max(1,8\ln W/\alpha)\}.
```

For cell masses $`P_z,Q_z`$ and success counts $`j_z`$, the unnormalized contribution to affinity is at most $`\sqrt{P_z Q_z}\exp(-j_z\lambda/2)`$, including zero masses and empty interiors. Even optimizing the proposal masses across the cells cannot improve the following squared bound, by Cauchy–Schwarz and $`\sum_z Q_z=1`$.

```math
A^2\le\sum_z P_z e^{-j_z\lambda}
=(1-\sigma+\sigma e^{-\lambda})^J
\le e^{-J\sigma\lambda/2} .
```

Here $`0\lt\lambda\le1`$. The optimizing masses in this relaxed problem are proportional to $`P_z e^{-j_z\lambda}`$, which favors failures. The bound already allows this bias.

Normalize each nonzero term, using its squared mass divided by total mass as its weight. For the phase mixture and the proposal mixture, expand the square roots subadditively. Apply Cauchy–Schwarz with the square roots of the products of weights, whose squared sum is one. Thus squared affinity costs at most $`LM`$ times the individual bound. Each pair may use its own partition and its own tree. Summing pointwise minima gives

```math
(1-\delta)^2\le LM\exp(-J\sigma\lambda/2) .
```

Take $`k=\max\{k_0,2+\lceil(T+1)\log_2 W\rceil\}`$ with $`k_0`$ sufficiently large. Now $`n=O_K(k^2)`$, $`b=O(k^6)`$, $`P=O_K(k^8)`$, and $`\ln(1/\lambda)=O_K(k^8)`$ including the factor from the block theorem. Since $`J\ge N/[L(P+2)]-3`$ and $`\sigma`$ is positive and fixed, enlarging constants gives

```math
\ln M\ge cN\exp(-C[\ln(2W)]^8)-C+2\ln(1-\delta) .
```

The floors and phase cost are additive constants, including when no trial fits. The constants depend only on the channel and alphabet. The calculation includes $W=1$ and $`0\le\delta\lt1`$. For any polylogarithmic width sequence $`[\ln(2W)]^8=o(\ln N)`$. Thus at fixed tolerance below one the lower bound exceeds $`N^{1-\eta}`$ eventually for every fixed $`0\lt\eta\lt1`$. This excludes the allowed list and hence also a single chronological term.
