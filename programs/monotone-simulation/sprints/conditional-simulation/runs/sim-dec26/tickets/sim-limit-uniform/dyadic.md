# An integral cost at every scale

Use [the direct hidden model and (1)](rounding.md). Let $`m\ge1`$, $`M=\min(m,N)`$, $`J=J(R,M)`$. We will obtain $`U_u\ge cJ/m`$ for **every** integer $`1\le u\le m`$ in a bounded-variation table with $`U_{2m}=H=0`$. On native HC we use positive bands of $`D`$ weights at every ambient start, polynomially bounded $`m`$, and obtain the same lower bound capped at order $`DR/N`$. For $`m\ge2`$ even $`H_m=0`$ in both examples. Thus the extra cost comes from integer counts.

## A tree of half copies

Take $`s=\Theta(R)`$, with a sufficiently small fixed coefficient for the phase construction below. Use a matrix with $`s`$ sign rows $`\epsilon_j\in\{-1,1\}^k`$ satisfying the [uniform sign estimate (9)](../sim-limit-hidden/groups.md#the-matrix) at `5dc61eff95c89c9440d72bd5c5e2289ea464dd1c`. We need only

```math
\frac1s\sum_j|\langle\epsilon_j,v\rangle|\ge c\|v\|_2
\quad\text{for every }v\in\mathbb R^k ,
\qquad s\ge2048k . \qquad (9)
```

This follows from the constant-net argument there, also for $`k=1`$. The rows are fixed once.

Use $`P=2^d`$ ordered leaves $`t=0,\ldots,P-1`$. For every internal node $`I=[l_I,r_I)`$ of the full binary subdivision of $`[0,P)`$, with midpoint $`c_I`$, let $`h_I`$ be one on the left half, minus one on the right half, and zero elsewhere. Introduce one type $`(I,i)`$ for each such node and $`1\le i\le k`$, and one slack type $`*`$. There are $`L=k(P-1)`$ active types. Take

```math
\pi_{I,i}=\frac1{2m},\qquad \pi_*=1-\frac L{2m} .
```

Choose $`k,P`$ with $`k=\Theta(\min(M,R))`$, $`L\le\max(1,M-1)`$, $`P`$ at most the number $`B_0=\Theta(N/R)`$ of weights available in each phase and $`\sqrt{kd}=\Theta(J)`$. For example, for large orders, put

```math
k=\min\{\max(1,\lfloor M/2\rfloor),\lfloor s/2048\rfloor\},\qquad
P=2^{\lfloor\log_2 \min\{B_0,1+\lfloor\max(1,M-1)/k\rfloor\}\rfloor}.
```

Then $`P\ge2`$. For bounded $`M/\min(M,R)`$ the depth is of constant order. For growing ratio both arguments of the minimum defining $`P`$ are at least a constant times $`M/R`$ and the second is at most a constant times $`M/R`$. This proves the claimed comparison, with constants independent of the schedule. The total number of types is $`O(N)`$.

Suppose $`n_i`$ are integer counts of the types in a multiset of size $`u\le m`$, here allowing $`i`$ to run over whole types. Some copies may be unmarked. Write $`z=\sum_i n_i/u`$ for the marked mass and

```math
x_i=z\pi_i-n_i/u,\qquad \sum_i x_i=0 .
```

If $`z\ge1/2`$ then for **every active type**,

```math
|x_{I,i}|\ge1/(4m) . \qquad (10)
```

A zero count leaves at least this much and a positive count contributes at least $`1/u\ge1/m`$ against at most $`1/(2m)`$. This is why we put the excess target probability on one slack type. No claim that the counts are bounded by one is used.

## Average absolute discrepancy

Write $`S_i(t)=\sum_I h_I(t)x_{I,i}`$. For a uniform leaf, each level contributes a fair sign times a coefficient specified by the preceding path. For amplitudes of magnitude at least $`\lambda`$ at every node,

```math
\mathbb E_t |S_i(t)|\ge\mathbb E|\lambda W_d|\ge\lambda\sqrt d/8 \qquad (11)
```

where $`W_d`$ is a length-$`d`$ simple symmetric walk from zero. This extends the unit-sign comparison in [Li and Nikolov, Lemma 9 and Claim 10](https://arxiv.org/pdf/2303.08167#page=7) to varying, possibly very large magnitudes. For their root-deleted Haar matrix and signs, the leaf values are a permutation of the fixed walk values. Here an inequality on means suffices.

Indeed for any starting value $`b`$ and $`r`$ remaining steps, the expected absolute endpoint for the constant-amplitude walk, $`F_r(b)=\mathbb E|b+\lambda W_r|`$, is convex. The sum $`F_r(b+t)+F_r(b-t)`$ is even and convex in $`t`$, hence nondecreasing for $`t\ge0`$. Apply the bound inductively on both subtrees with their shifted starting values and then shrink the current amplitude to $`\lambda`$. To see the numerical constant, for $`X=\lambda W_d`$ put $`T=\lambda\sqrt d\gt0`$. By independence $`\mathbb EX^2=T^2`$ and $`\mathbb EX^4=(3d^2-2d)\lambda^4\le3T^4`$. Average $`4T^2X^2\le8T^3|X|+X^4`$, splitting at $`|X|=2T`$. This proves (11).

Combine (9) with $`\|S(t)\|_2\ge k^{-1/2}\sum_i|S_i(t)|`$. Under (10),

```math
\mathbb E_{j,t}|\langle\epsilon_j,S(t)\rangle|
\ge c'\sqrt{kd}/m . \qquad (12)
```

All coordinates may share the same leaf. No independence across coordinates or across types is needed.

## Four increasing profiles per sign row

For the active type $`(I,i)`$ put

```math
A_I(t)=\tfrac12([t\ge l_I]+[t\ge r_I]),\qquad
B_I(t)=[t\ge c_I].
```

For row $`j`$ assign the two profile entries $`(p^+_{j,I,i}(t),p^-_{j,I,i}(t))`$ to be $`(A_I(t),B_I(t))`$ if $`\epsilon_{j,i}=1`$ and the swapped pair otherwise. Give the slack type zero in both. Each forward profile is increasing in $`t`$, and $`A_I-B_I=h_I/2`$. Put $`d^\pm_j(t)=\sum_i x_i p^\pm_{j,i}(t)`$ summing over types. Then

```math
d^+_j(t)-d^-_j(t)=\tfrac12\langle\epsilon_j,S(t)\rangle,\qquad
\mathbb E_{j,t}(|d^+_j(t)|+|d^-_j(t)|)\ge c''\sqrt{kd}/m . \qquad (13)
```

Use one forward phase per profile and one reverse phase with entries $`1-p^\pm_{j,i}(P-1-t)`$. These two further profiles are also increasing. Their discrepancies at matched cells have opposite signs since the $`x_i`$ sum to zero. The difference in (13) is used in the analysis only.

**Abstract comparison.** Take one yes row and one no row per type. In each cell the no entries are the corresponding profile values and the yes entry is their $`\pi`$-average. Use equal cell lengths in the $`4s`$ phases covering a positive fraction of all weights, with zero on unused weights. Every row lies in $`[0,1]`$ and has total variation $`O(s)=O(R)`$ by monotonicity within each phase. Here $`z=1`$. The positive parts over a forward cell and its reverse partner sum to the absolute discrepancy. Thus (13) gives $`U_u=\Omega(J/m)`$ throughout $`1\le u\le m`$. The distribution $`\pi`$ gives zero gap pointwise and is uniform on a multiset of size $`2m`$. For $`m\ge2`$ it uses at most $`m`$ distinct types. With (4) this proves sharpness in the variation model at the exact denominator $`m`$, including $`m\gt N`$. The graph problem has additional unmarked rows and gate charges.

## One law on all native graphs

Now fix $`m\le N^A`$ for any fixed $`A\ge1`$. Assume every band of $`D`$ consecutive weights at order $`V`$ has an exact positive HC circuit with one polynomial bound across all starts and lengths, $`1\le D\le(\log_2 N)^{O(1)}`$. Put $`h=DR/N`$. We claim there is a single admissible law such that

```math
\begin{aligned}
H=U_{2m}&=0,\qquad H_m=0\ \text{if }m\ge2,\\[0pt]
\min_{1\le u\le m} U_u&\asymp U_m
\asymp\min\{h,J/m\}.
\end{aligned} \qquad (14)
```

We use two earlier hand constructions. Here are the precise interfaces.

* Use [the decoder and no types](../sim-limit-support/tags.md#decoding-the-joined-core-with-positive-gates) at `dc0dd2b6f272485182054974ce1132bb8d59c48a` for the $`L+1`$ types. They use a common-neighbor threshold of $`0.47V`$ to find the joined core, with exponentially small failure probability in $`V`$ for each source and weight. On the true core the positive markers $`T_i`$ are mutually exclusive on no graphs, and each is realized by some no graph. There are enough types since the 36-part construction gives $`\Omega(b^{35/8})`$. The positive extension test $`C`$ accepts every yes and rejects every marked no. A comparison yes $`Y_*`$ and an unmarked no $`U_*`$ pass $`C`$ and have no markers, as [shown for the earlier groups](../sim-limit-hidden/groups.md#ideal-core-tests-and-a-pair-of-controls) at `5dc61eff95c89c9440d72bd5c5e2289ea464dd1c`. We use their source graphs throughout.
* Use [the phase selection and uniform clip (5)–(7)](../sim-limit-hidden/phases.md) at that revision. The nested tests spend $`\lfloor\log_2\log_2 N\rfloor`$ NOTs on a bucket and the remainder of the $`\lfloor\log_2 N\rfloor`$ budget on fresh tests. The transcript selects an address whose distribution depends only on the total weight. Among $`\Theta(R)`$ disjoint intervals of common length $`B_0=\Theta(N/R)`$ each weight in an interval selects that interval with probability at least a fixed $`c_0\gt0`$. Keep $`4s=\Theta(R)`$ intervals and trim each to $`P`$ equal cells of length $`\lfloor B_0/P\rfloor`$, leaving at least half its length. Use default constant zero on discarded addresses. Each selected continuation is zero below and one above its trimmed phase. Thus all wrong addresses cancel in the label difference after averaging the hidden draw.

With equal probabilities choose the following two modes independently of the address under the same law.

1. In each retained interval partition its weights into $`M_0=\lceil P\lfloor B_0/P\rfloor/D\rceil`$ consecutive clips of at most $`D`$ weights, with just the final clip possibly shorter. Choose one uniformly. Within it output the positive HC answer OR any marker. Use a larger enclosing band for the last if needed. Clip to zero below and one above using thresholds. At any active weight the conditional ideal mean difference is $`(1-z)/M_0`$, where $`1/M_0=\Theta(h)`$. This tests the unmarked no mass.
2. In each retained phase choose one of the two threshold lists realizing its profile with a fair coin per draw. An entry $`A_I`$ uses the first or second threshold, $`B_I`$ uses its single threshold in both lists and the slack entry is always off in the forward list. For a reverse phase use the complementary index sets in reverse order, including the slack index there. The lists in either orientation are nested. At a cell with current set $`P'`$ output

```math
\left(\bigvee_{i\in P'} T_i\right)\ \vee\space
\left(C\wedge[J_*\in P']\right),\qquad J_*\sim\pi .
```

Take $`J_*`$ independently in advance. Each term is enabled by a positive weight threshold at its first occurrence, with a final upper cutoff. The reverse list uses predetermined sets and no marker inversion. The expected membership for type $`i`$ is the specified profile value. Every yes obtains at least the $`\pi`$-mean and every unmarked no at most that mean. Each marked no obtains its membership probability exactly. The conditional difference is therefore at least $`d^\pm_j(t)`$ in a forward phase and at least $`-d^\pm_j(t)`$ in its matched reverse phase, for any source populations.

All coins can be chosen before the input. Both sides of each charged NOT are available for positive selection of transcript continuations. Every frozen NOT input still has the same depth-two description, including every unreachable prefix. There are at most $`N`$ transcripts, polynomially many type predicates of fixed recursion or tuple depth 36, and polynomially many thresholds and positive band circuits with a common degree. All actual and total prefix costs are polynomial even per draw. There is no multiple payment in NOTs for the different phases. Neither the mode, the selected address nor any sampled bit location is disclosed.

Match weights at the same within-cell offset in each forward and reverse pair. The signed lower bounds for the two weights after hiding the draw are

```math
\frac\rho2\left((1-z)/M_0+d^\pm_j(t)\right),\qquad
\frac{\rho'}2\left((1-z)/M_0-d^\pm_j(t)\right)
```

with $`\rho,\rho'\ge c_0`$ possibly unequal. Keep the favorable orientation. The sum of positive parts is at least $`c_0((1-z)/M_0+|d^\pm_j(t)|)/2`$. This uses the same $`n_i`$ across all weights, and the positive part is taken **after** all hidden averages. If $`z\lt1/2`$ the main term pays $`\Omega(h)`$. Otherwise apply (10)–(13) and the constant coverage of matched cells for $`\Omega(J/m)`$. This proves the ideal lower bound simultaneously for every $`u\le m`$.

Against $`Y_*`$, the distribution $`\pi`$ on realized marked no graphs gives equality everywhere in the ideal comparison. To get exact zero after implementing the decoder, use a fresh branch of probability $`\eta=N^{-A-3}`$ that just outputs the OR of the markers. The ideal signed difference becomes $`-\eta`$ at every weight on this pair. The two decoder errors total $`2^{-\Omega(V)}\lt\eta`$. All other ideal differences change by at most $`2\eta+2^{-\Omega(V)}`$, negligible compared with $`\min(h,J/m)`$ in the stated range. This proves the zero claims in (14) including the exact $`2m`$ comparison. No conditioning of any response on successful decoding is used.

Finally, repeat $`Y_*`$ and $`U_*`$ alone. They agree in the profile mode and the extra branch, leaving at most $`O(h)`$ plus decoder error. The second upper bound at $`m`$ is (4) since $`H=0`$. This proves (14).

## Checks

[Walk.lean](Walk.lean) proves the tree comparison in (11) for arbitrary node coefficients with a common lower magnitude, including both walk moments and the absolute-moment estimate. Its child arrays split the remaining coefficients into odd and positive even positions, a recursive numbering of a complete binary tree. Extend unused positions by any allowed coefficient. [Counts.lean](Counts.lean) checks (10) after clearing denominators. [dyadic.py](dyadic.py) checks both orientations and threshold lists, signed differences with unequal address probabilities, the coordinate comparison and the sign and averaging bounds for all 31,066 small count allocations across the tested denominators. It also checks five exact ties at twice the denominator and 128 larger cases. It uses all signs in tiny dimensions. The matrix existence and asymptotic bounds, the HC implementation, parent lemmas and overall conclusions are hand proofs.
