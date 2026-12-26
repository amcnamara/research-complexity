# A stationary purification against growing width on unrelated trees

RANK · `cr-homogeneous` · 26 December 2026 UTC · Candidate hand deduction. Independent verification of this application and priority open.

## Result

Use the [same list model, whole-word TV and natural logarithms](binary.md#decision). There is one stationary **binary** process from one time-homogeneous real instrument of dimension at most 15,120. With absolute positive constants $c,C$, every length $N$, integer $`W\ge1`$ and $`0\le\delta\lt1`$ satisfy

```math
 cN\exp(-C\log^8(2W))-C+2\log(1-\delta)
 \ \le\ \log M_\delta(N,W)
 \ \le\ \log M_0(N,W)
 \ \le\ C\left(1+\frac{N}{\log(2W)}\right).
 \qquad (1)
```

Each term is an individually redesigned complex scalar tree, arbitrary order and phases, degree at most three, one labelled leaf per observation, edge dimensions at most $W$, no internal discards. There is one global normalization. For this **same process** after independent uniform replacement of each bit with any fixed probability $`0\lt\tau\lt1`$, the lower bound in [binary (1)](binary.md#decision) holds up to constant factors on the leading term and an additive constant. That weaker conclusion still forces exponentially many terms at every fixed width. The stronger clean lower bound cannot hold under this positive noise.

A separate intermediate conclusion is (1) for a **one-dependent** stationary process of dimension 216 on eleven symbols. The binary process has a charged five-position phase. No one-dependence is claimed for that combination.

* At fixed error below one, $`M\le\exp(N^{1-\eta})`$ with fixed $`0\lt\eta\lt1`$ requires $`W\ge\exp(\Omega_\eta((\log N)^{1/8}))`$ in the clean case. Otherwise the leading term in (1) exceeds $`N^{1-\eta/2}`$ for sufficiently small width prefactor and large $N$. At polylogarithmic width the required log count is $`N^{1-o(1)}`$.
* A subexponential exact list exists along **every** sequence $`W(N)\to\infty`$. A bounded subsequence precludes even a subexponential approximate list at fixed error below one. The upper and lower rate functions in (1) are far apart.
* All scales below are tests of one fixed law. The process does not sample a program length, track a selected subset, or store a table of instructions.

## What the proof uses

The [prior stationary proof](../../../../../../../../metrics/information-dec20b/j20-rank-homogeneous.md) at `98fac7567d65adb8b0961ec698808351ee177a24` and [check](../../../../../../../../metrics/information-dec20b/j20-check-homogeneous.md) at `18f9790b03ae2bff400f364bea9c390c3ebe4e43` group a rotation into one letter, program its transfer, then multiply the competitor's chronological matrices over that codeword. A branching tree can place those symbols anywhere. We use two extra tests on the same payload leaves. Either a copied-pair test succeeds or a **subset of entire code slots** can be treated with at most two outgoing edges each. Existence of one such subset is enough because we pay its actual probability. We change the stationary instrument to implement the tests.

**Analytic input.** Use the [rotation assertion, (2)–(15)](../../../../../../../../metrics/information-dec20b/j20-rank-fixed-puri.md) at `a4489ee5042ca5b3663dfa14db6a0461db615451`, [checked there](../../../../../../../../metrics/information-dec20b/j20-check-fixed-puri.md) at `49fb898233485da96026e5bcfed2776b8775a971`. The needed span hypothesis is isolated in the [permutation check](../../../../../../../../metrics/information-dec20b/j20-check-free-order.md) at `7df678544604025dcfa2670b9ef3e3c380dc0e4d` and the grouped-alphabet check above. In full, put

```math
 T=100001,\quad S=(T+1)k,\quad b=10^7 k^5(Tk+2),\quad
 q=2^{36b},\quad d=2^{k-2},\quad \epsilon=2^{-b}.
 \qquad (2)
```

For all sufficiently large integers $k$ there is a normalized law $B$ on $S$ ordered letters of size $q$ with real purification bond $D=72$ and local flag size $f=2$. Each of $k$ layers consists of a probe and the rotations $`g_{T-1},\ldots,g_0`$. Take any function of these letters into $`\mathbb C^d`$ with total squared norm one. For each layer and each $`0\le j\lt T`$, suppose that varying the segment $`g_j,\ldots,g_0`$ gives a span of functions of the remaining letters **and the output index** of dimension at most $`d^2`$. Then its squared norm law has TV greater than $`\epsilon`$ from $B$. This is the only analytic hardness input. It includes an inherited large-scale threshold. It allows arbitrary functions within one rotation, since the argument restricts whole rotations between nested segments.

**Repetition input.** We use [amplification (1)](../cr-width/amplification.md) at `b3668b1cb35d9da71248c3bd95af031a2cac651c`, [confirmed](../cr-amplify/review.md) at `cb0cde52ac49f258a5e3d82db2fc85009f388d48`. For one copy with visible control $C$ and binary payload, let $`B_C`$ be the entrywise probability root matrix of the conditional payload law across a fixed nontrivial split. For each rooted payload tree $U$ let $`a_U(C)`$ be supremal affinity to the conditional law of a width-$`W`$ squared terminal-vector network on that tree. Its one output leg counts in the degree and has dimension at most $W$. For every split and every tree require respectively

```math
 \mathbb E\|B_C\|_{\rm op}^2\le e^{-\alpha},
 \qquad \mathbb E a_U(C)^2\le e^{-\beta}.
 \qquad (3)
```

The tree is fixed before controls, but entries can depend arbitrarily on them. For $s$ independent copies and any independent remainder, a normalized scalar tree term then has squared affinity at most $`e^{-s\lambda}`$, where

```math
 \lambda=\min\left(\alpha/4,\frac{\beta}{\max(1,8\log(W)/\alpha)}\right).
 \qquad (4)
```

## Fixed instrument

Write $`h=D(1+f)=216`$. Use an input register $`x\in\mathbb R^D`$ and a buffer $`y\in\mathbb R^{fD}`$ with two banks of size $D$. Write $u$ for the first basis vector in the input register, considered in the full space. A symbol with raw matrices $K$ acts by $`X\mapsto g^2\sum_K K X K^\top`$ with $`g=2^{-10}`$. A single matrix is specified by its vector action. Also give each symbol a four-bit code with the **first three bits the control** and last bit the payload. Codes here are fixed, independent of every scale.

| Three bits | Payload zero | Payload one |
| --- | --- | --- |
| `000` | Half, send $y$ to $`y/2`$ | Cycle the whole buffer left once |
| `001` | Add $`x_1/4`$ to $`y_1`$ | Subtract $`x_1/4`$ from $`y_1`$ |
| `010` | Swap $u$ and $`e_2`$ on their span, zero elsewhere | Swap $u$ and $`e_3`$ on their span, zero elsewhere |
| `011` | Cycle the input left once | Read, the $f$ maps $`(x,y)\mapsto(y_j,0)`$ for banks $j$ |
| `100` | Reset, the $h$ matrices $`u e_i^\top`$ | Finish, the projector $`u u^\top`$ |
| `101` | Completion below | Unused |

Unmentioned coordinates of half, cycles and additions stay fixed. Codes not used have probability zero. The sum of squared Frobenius norms of these ten raw symbols, with multiplicity, is

```math
 H=h+1+fD+D+fD/4+4h+1/8+4,
 \qquad 2hH=577638\lt 2^{20}.
```

Consequently the sum of the outer products of their scaled vectorized matrices is at most $`I/(2h)`$, by its trace. Subtract this sum from $`I/h`$ on the vectorized space and factor the positive real remainder into at most $`h^2`$ vector outer products. Reshape to get the completion symbol's actual matrices. Since matrix units divided by $`\sqrt h`$ have outer-product sum $`I/h`$, entrywise expansion gives unconditional channel $`\Delta(X)=\mathrm{tr}(X)I/h`$. Start in $`I/h`$ and take the final trace. The homogeneous process is stationary, consistent and independent across any one omitted site. Local matrix indices are discarded, only dimension $h$ persists. With the initial and final basis labels absorbed into endpoint flags even a singleton needs at most $`h^4`$ local indices. This construction counts real dimensions and permits arbitrary precision.

## A successful interval

For a positive even integer $P$ to be chosen, take $`P+2`$ successive symbols. Require Reset at the first and Finish at the last, leaving all $P$ interior symbols free. On any incoming state the aggregated map of this event is

```math
 X\longmapsto p\,\mathrm{tr}(X)\,u u^\top,
 \qquad p=g^4/h.
 \qquad (5)
```

Indeed summing the interior applies $`\Delta^P=\Delta`$. More precisely, writing $`\Phi_w`$ for the actual instrument product on an interior word $w$, its conditional probability is

```math
 L(w)=h\,u^\top\Phi_w(uu^\top)u .
 \qquad (6)
```

The fixed-word map equals (5) times $`L(w)`$. This identity will enforce independence even after observing failure words. For words without the completion symbol the weight in (6) is $`h g^{2P}`$ times the sum of squared matrix elements between $u$ and $u$ over every local flag. Apply (3) to the four-bit encodings of the $P$ symbols, with all first-three-bit groups in $C$.

### Two useful control assignments

Choose one of the two parities of adjacent pairs along the $P$ payload bits. Put control `010` on members of its disjoint pairs and `000` on unmatched endpoints. The only surviving words have equal payloads within every pair, by the two partial swaps. A matched pair returns to $u$, a mismatch gives zero. At an unmatched endpoint either operation fixes $u$. Thus the conditional law is independent fair copied bits and independent fair singletons. Each control assignment costs at least $`\rho=h g^{2P}`$ in probability by (6).

Every nontrivial split crosses some adjacency. For the corresponding parity at least one fair copied pair crosses the split. The root matrix factors up to permutations, so its squared operator norm is at most one half. Hence (3) holds on every split with $`\alpha=\rho/2`$.

For a fixed rooted topology, if some edge crosses more than $4k$ chronological adjacencies, one parity has more than $2k$ crossing pairs. With the output on its own side the amplitude rank across the edge is at most $W$. The vector form of [the singular-value estimate (3)](../cr-width/amplification.md#one-packing-gives-both-tests) bounds squared affinity by $`W2^{-2k}\le1/2`$ when $`W^T\le d`$. Indeed taking the output norm after the rank expansion costs the sum of the singular values, at most $`\sqrt W`$, against the root operator norm. This case loses at least $`\rho/2`$ in mean squared affinity.

### Programs with the same controls across letter choices

For the remaining trees we need one code for each of the $q$ choices at each of the $S$ rotation locations. The instrumentation above implements the old stationary loader with a change that keeps every control bit fixed across all choices at one location.

Take the normalized real joint amplitude of $B$ and its flags. At successive cuts take orthonormal bases of suffix spans after fixing joint prefixes. Use the unit amplitude and scalar one at the endpoints. Each basis element expands in the next joint label and next basis. The stacked site matrices are isometries on the incoming spans. After zero padding to dimension $D$ with the endpoint coordinate first, each has operator norm at most one and entries of magnitude at most one. For a given visible letter its block consists of $`fD`$ rows and $D$ columns. Set $`\eta=\epsilon/2`$ and take the least positive integer $a$ with

```math
 D\sqrt{qf}\,2^{-a}\le \eta/(8S).
```

Round each entry toward zero to $a$ fractional binary places, clipping magnitude to $`1-2^{-a}`$. Frobenius norm bounds the stacked operator error by $`\eta/(8S)`$. The product telescopes with earlier labels retained by identities, giving joint Euclidean error at most $`(1+\eta/(8S))^S-1\le\eta/4`$. The rounded joint norm $r$ is at least one half. Normalization costs at most another $`\eta/4`$. TV of squared laws is at most Euclidean distance of normalized vectors by Cauchy–Schwarz, and discarding flags contracts TV. Thus the normalized rounded law $`B'`$ is within $`\eta`$ of $B$.

One **slot** implements one rounded letter. Ignore the common factor $g$ temporarily.

1. While the buffer is zero, identify the letter by $`36b`$ symbols with control `000`. Both choices leave the input and zero buffer unchanged. This makes the encoding injective even if rounded matrices coincide.
2. Load signed binary digit matrices $M$ least significant first. Apply Half. For each row, visit each of the $D$ input coordinates with **two** additions followed by an input cycle. Use two positive additions, two negative ones, or one of each to add respectively half, minus half or zero times that coordinate. After each row cycle the buffer. Both registers regain their orientations. The digit operation is $`y\mapsto(y+Mx)/2`$.
3. Finish the slot with Read. Its alternatives give exactly the two flag updates from the rounded stack and clear the buffer. These alternatives sum after squaring.

Each slot has length $`l=36b+a(1+fD(3D+1))+1`$. All choices of letter have the same sequence of three-bit controls. A skipped slot uses $l$ fixed Half symbols, preserving the state with zero buffer. Take

```math
 n=12kS,\qquad P=nl.
 \qquad (7)
```

This is even. For any choice of $S$ out of the $n$ slots, activate them in chronological order for the $S$ rotations, skipping the others. The event of valid codewords with those roles has **one control assignment**, probability $`\rho r^2\ge\rho/4`$ under (6), and conditional decoded law $`B'`$. There is just one word for each tuple of letters. The choice of slots is a restriction in the proof. There is no selection counter in the source.

### Obtaining one admissible choice of slots

Assume every tree edge crosses at most $4k$ payload adjacencies. Form the minimal subtree of each slot. An edge in a slot hull separates bits of that slot, hence crosses a within-slot adjacency. At most $4k$ hulls use any edge. At most $6k$ contain any internal vertex, since each uses at least two incident edges and the degree is at most three. At a leaf at most one hull occurs.

Root from the output. Pick a remaining hull with deepest top, then delete it and every remaining hull meeting it. At a common vertex the two tops lie on one ancestral path. The deeper top therefore belongs to both hulls. Each step deletes at most $6k$ hulls and the $J$ picked hulls are pairwise disjoint, so $`J\ge n/(6k)=2S`$.

Contract the picked hulls and take the minimal subtree joining the resulting marked vertices and the output leaf. Its unmarked vertices have degree at least two and each marked vertex has degree at least one. If $z$ marked vertices have degree at least three, the degree sum gives $`J+2z+1\le2J`$ after canceling the unmarked vertices. Thus at least $S$ marked vertices have degree at most two. Keep any $S$ of those in increasing slot order. Each corresponding hull has at most two edges leading to any other retained slot or the output. Dropping other slots can only decrease this count. Disjointness alone would allow a central hull with three such exits.

Use the event in (7) for these retained slots. It depends on the fixed topology but works for **all** tensor entries, including entries optimized after the controls. Pin skipped letters and restrict every retained slot to its injective code. If the proposal gives this event mass zero the conditional contribution is zero. Otherwise a *single* rescaling of the resulting function gives a normalized vector-valued proposal on the rotation letters.

There is no assumption that substituting a codeword for a rotation preserves a small tree inside the slot. For a segment of $j$ slots, cut the at most $`2j`$ exits of their hulls toward other retained slots or the output. All unselected leaves are fixed. After fixing cut indices no component involving a segment slot depends on the complementary variables or the output index. Each slot's own leaves were connected before cutting, and the cuts are outside its hull. Substitution by a word depending only on that slot's letter preserves this separation. The dimension of the complementary span is at most $`W^{2j}\le W^{2T}\le d^2`$ for every required segment, simultaneously on the same function. The free output has dimension $`W\le d`$ and can be padded.

By (2) its TV from $B$ exceeds $`\epsilon`$, hence its TV from $`B'`$ exceeds $`\epsilon/2`$. Its squared affinity to $`B'`$ is at most $`1-\epsilon^2/4`$. For that fixed control assignment apply [the partition inequality (8)](binary.md#cost-of-the-restriction) to the valid-code event and complement. The loss is uniform over the entries, so take the supremum on that tree and average over the control. The unconditional mass of the event is at least $`\rho/4`$. Combining with the high-crossing case proves (3) with

```math
 \alpha=\rho/2,\qquad \beta=\rho\epsilon^2/16.
 \qquad (8)
```

In particular the loss on one rare code is debited **inside** the single-copy test. No exponentially small good-set assumption is imposed on a hypothetical approximation.

## From intervals to the whole law

Consider the four-bit codes of the stationary symbols in the given order. For $J$ disjoint consecutive trials of length $`P+2`$ symbols, reveal the success indicators, all symbols in failures and all other sites outside the trials. On successes reveal just the two boundary symbols. Equation (5) and the fixed-word identity (6) imply that the remaining successful interiors, conditional on any positive cell, are independent with law $L$. Indeed each prescribed interior word contributes its factor $`L(w)`$ times the same success map. This works even for adjacent trials and arbitrary fixed failure words. The count of successes before revealing failures is binomial with parameters $J,p$. Each trial has conditional success probability $p$ for every past. Equivalently the failure map summed over failure words sends $X$ to $`\mathrm{tr}(X)(I/h-p u u^\top)`$.

The proposal on each cell is obtained by fixing individual bits, pruning and rescaling. In particular there is **no restriction** to valid interior codes on the proposal at this step. Invalid words simply have zero target probability. For a normalized scalar term apply (4) on the remaining $s$ interiors. Cauchy–Schwarz across cells as in [binary (8)](binary.md#cost-of-the-restriction) now bounds the squared affinity on the entire experiment by

```math
 \mathbb E e^{-\lambda s}
   =(1-p+p e^{-\lambda})^J
   \le \exp(-Jp\lambda/2).
 \qquad (9)
```

Here $`0\lt\lambda\le1`$. This is compatible with arbitrary reweighting or deletion of cells by the proposal. The membership of a **failed** trial is a nonlocal condition, which is why its whole word was fixed. For a list multiply the right side by $M$ as in [binary (10)](binary.md#amplification-without-assuming-independent-blocks).

Choose $`k=\max(k_0,2+\lceil T\log_2 W\rceil)`$, where $`k_0`$ is the inherited fixed threshold. Then $`W^T\le d`$, $`a=O(b+\log S)`$, $`l=O(k^6)`$, $`n=O(k^2)`$ and $`P=O(k^8)`$. Both gaps in (8) and the quantity $`p\lambda/(P+2)`$ are at least $`\exp(-O(k^8))`$ by (2), (4) and (5). Use $`J=\lfloor N/(P+2)\rfloor`$ for $N$ complete symbols. For a proposal on eleven-letter leaves, extend each leaf table by zero on unused codes and split its four-bit input by a binary subtree. Indexing partial assignments uses dimensions at most sixteen, leaving the original parent edge unchanged. This preserves the law, list size and affinity, at width at most $`\max(W,16)`$. Adjusting constants proves the lower half of (1) on the eleven-symbol stationary law.

## One binary instrument and synchronization

We give the same fixed binary instrument the clean and noisy guarantees in the statement. Draw the stationary eleven-symbol law and, independently, the stationary two-state law in [binary (2)](binary.md#the-instrument-and-a-uniform-pair-test) before noise. Each frame consists of the four code bits for the next symbol, followed by the next bit from the two-state law. Start in a uniformly random one of the five positions. This shift makes the process stationary. The five-position counter is charged.

For an explicit one-step instrument, keep both registers and a classical label. At the start of a frame apply the eleven-symbol instrument, emit the first bit and retain the chosen symbol for the three remaining code bits, emitting them in order on successive steps. Update the two-state register only in the fifth position and then return to frame start. There are at most $`1+3\cdot11+1=35`$ classical labels, counting the frame start and fifth position. Dephase on the label and apply the indicated maps between its sectors. The dimension is at most $`35\cdot216\cdot2=15120`$. At frame start use the two stationary states. The unconditional states after zero through four steps from this start have a stationary uniform mixture since five steps return to the start law. This initialization includes correlation between the partially emitted symbol and its current register. Matrix-unit expansion or real Choi factorization bounds the number of local Kraus choices per bit by the square of the total dimension. Endpoint labels cost at most its square additionally as a multiplier. The integer five does not depend on the horizon.

For the clean bound, condition the **target** on one of its five phases, leaving at least $`\max(0,\lfloor N/5\rfloor-1)`$ full frames. On these contiguous frames use complete trials and the estimate (9), fixing the fifth bits and any partial frames in the partition. The independent bit stream does not affect (5)–(6). Any incomplete initial observation can change the incoming density, which those equations already allow. A partial final observation is just a further positive linear functional on the output of the successful trials. The same scalar-term upper bound holds in every phase with

```math
 J=\left\lfloor\frac{\max(0,\lfloor N/5\rfloor-1)}{P+2}\right\rfloor .
```

The phase is hidden. For any fixed comparison law $Q$ and any mixture $`P_*=\sum_i w_i P_i`$,

```math
 A(P_*,Q)^2\le\left(\sum_i\sqrt{w_i} A(P_i,Q)\right)^2
       \le\sum_i A(P_i,Q)^2 .
 \qquad (10)
```

Thus arbitrary synchronization costs at most a factor five in squared affinity. Applying the list bound gives $`(1-\delta)^2\le5M\exp(-Jp\lambda/2)`$. This proves the clean lower bound in (1), including small horizons by enlarging $C$. Declaring the phase known at no cost could give an incorrect bound. Five disjoint point masses with uniform weights, compared with their own mixture, attain the factor five relative to the largest component squared affinity.

After independent uniform replacement of bits at rate $`\tau`$, the two streams remain independent given the phase. Fix every observation except fifth-position bits using the partition inequality. The remaining target on at least $`\lfloor N/5\rfloor`$ bits is exactly the noisy two-state example. Every surviving comparison term is still a scalar tree of width at most $W$. Apply [binary (10)](binary.md#amplification-without-assuming-independent-blocks) and then (10) here. With $m,\gamma$ from that proof,

```math
 (1-\delta)^2\le 5 M\exp\left(-\gamma
             \left\lfloor\frac{\lfloor N/5\rfloor}{m}\right\rfloor\right).
 \qquad (11)
```

This also works at zero noise. Complete replacement makes the law independent fair bits. For any **fixed positive** replacement rate, the [stationary simulation](../../../../../../../../metrics/information-dec20b/j20-rank-stationary-noise.md) at `33356a11e38031388524150f1228925573037241` and [check](../../../../../../../../metrics/information-dec20b/j20-check-stationary-noise.md) at `49385012028e1b064ff4faa53e7d2ffecc52b561` apply. The stationary instrument has finite Hankel rank by factoring through its register matrix space, and the observation channel is strictly positive. Thus the noisy process has an exact finite homogeneous hidden Markov model. Its [bounded nonnegative cuts](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md) allow one polylogarithmic-width chronological real amplitude at fixed positive whole-word TV. This rules out carrying the clean growth conclusion through fixed positive noise. The earlier [nonuniform noisy example](../../../../../../../../metrics/information-dec20b/j20-rank-uniform-noise.md) at `7aa26aa66d5a589d4a6812e5e48d0485447113c4` changes its instrument with the horizon and tests one chronological term.

## Exact upper bound for any bounded purification

Let a length-$`N`$ law on an alphabet of size $`q_0\ge2`$ have an instrument realization with register dimension at most $`d_0`$ independent of $N$. Time variation is allowed. A bounded-bond local purification with scalar endpoint boundaries works too, using possibly trace-changing maps and its given normalization. Fix a block length $a$ and partition in chronological order, shortening the last block as needed.

For **each visible block word** combine the Kraus products representing its map. Vectorize those matrices, sum their outer products, then factor this positive matrix of size at most $`d_0^2`$. Reshaping gives an equivalent list of at most $`d_0^2`$ matrices for that word. Pad by zeros to a common index range. The table at a fixed index is allowed to depend on the visible word. Expand over one such index per block and the initial and final basis labels, diagonalizing the initial state and absorbing square roots of its weights. For each fixed tuple this gives one scalar amplitude with no internal discards. The sum of all their squares recovers exactly the original probabilities by composition of the block maps.

At a cut after $j$ letters inside a block of length $b$, the matrix of this table with its incoming and outgoing indices on their respective sides has rank at most $`d_0 q_0^{\min(j,b-j)}`$ by its row and column counts. Successive rank factorizations give a chronological train on the **original individual letters** with these bounds, or use nested suffix bases as above. Thus

```math
 W\le d_0 q_0^{\lfloor a/2\rfloor},\qquad
 M\le d_0^{2(\lceil N/a\rceil+1)} .
 \qquad (12)
```

For sufficiently large allowed width choose $`a=1+2\lfloor\log_{q_0}(W/d_0)\rfloor`$. Use point masses for smaller widths. This proves (1)'s upper bound for both fixed sources with no efficient construction claim.

## Verification

* [Windows.lean](Windows.lean) proves the finite partition and binomial summation in (9), including arbitrary refinements by failure words. It assumes the binomial success masses and the cellwise squared-affinity estimates. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run `lake env lean --trust=0 -DwarningAsError=true` on the file in the matching environment. `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound`.
* Run `python3.13 -B windows.py` with NumPy. [The checks](windows.py) use [forest.py](../cr-width/forest.py) at `b3668b1cb35d9da71248c3bd95af031a2cac651c` and [slots.py](../cr-width/slots.py) at `548454e95ed7c739433969a462b05383568405b3`. They cover 10,395 exhaustive seven-leaf trees and 60 larger trees, 27,451 subset cuts and 237 excluded high-degree slots. The loader has 224 exact basis tests, including colliding rounded matrices. Checks include 2,720 swap words, a two-trial classical analogue with all failure words and a leftover site, 280 frame offsets and lengths, and 60 numerical block map factorizations.
* The historical `j20-check-homogeneous.py`, `j20-check-ratio.py`, `j20-check-stationary-noise.py`, `j20-check-fixed-puri.py` and `j20-check-free-order.py` in `metrics/information-dec20b/` replayed. The large analytic scale was not instantiated. The program restrictions, occupancy and span bounds, stationary instruments, comparison to the inherited rotation assertion and the resource bounds remain hand arguments.
