# Hiding both the tested position and the cutoff

**Hand argument at wind-down, without independent review or formal verification.** For each fixed $`r\ge2`$ there is a family of the promised binary descriptions with joint use two on which $r$ batches of map-bit probes for the **colour** have worst-case cost

```math
\Theta_r\!\left(m\log_2^{(r)} m\right)
```

at success $2/3$ on each input, allowing independent coins. The superscript denotes iteration. A batch is chosen using only replies in earlier batches. The cost includes the first list and any preparations. On the same family one batch costs $`\Theta(m\log m)`$ and $r+1$ batches suffice for linear cost. Full recovery inherits the lower bounds. This is a restriction on interaction. **It leaves arbitrary adaptive depth open.**

## Independent permutations and the question they encode

Let $H$ grow through positive integers, $A=2^H$, $l=r-1$, and choose a fixed power of two $`s\ge4r+12`$. Use $`k=4sHA`$, $`b=k^2`$, $`B=b/s`$ and $`n=HAB`$. Use the [two clocks](clocks.md#positions-and-equations) with the same widths, padding, extra copies, gates, source and exchange rule, replacing the labelling as below. The clock equations and use counts hold for these even $k$ directly, with no need for a power of two. Thus $`n=\Theta_r(m)`$ and $`H=\Theta(\log m)`$.

Divide levels $k/2+1$ through $k$ into $2HA$ successive blocks of $s$ levels. Use the complete ordered binary tree with $A$ leaves. In inorder put $H$ consecutive blocks at each leaf, and $`A/2^h`$ consecutive blocks at each internal node of depth $h$, $`0\le h\lt H`$. There are $HA$ blocks of each kind. Each block has $B$ slots. There are $n$ leaf slots and $n$ internal slots. A leaf slot has rank its $H$-bit leaf string. An internal slot has class $`(h,p)`$ for the length-$h$ prefix at its node. Its class frequency is $`\mu(h,p)=1/(H2^h)`$.

Take independent uniform bijections as follows.

* $`X_1,\ldots,X_l`$ are permutations on $[n]$. A further bijection $D$ assigns the final labels to leaf slots. Write $`D_*(j)`$ for the rank of the slot of $j$.
* $`Y_1,\ldots,Y_{l-1}`$ are permutations on $[n]$. The bijection $`Y_l`$ takes the final step into the internal slots. For likelihoods at this last step use its **class** as output.

Two requests $z,w$ select the beginnings of these two chains. Put $`j=X_l\cdots X_1(z)`$ and choose the cut at $`Y_l\cdots Y_1(w)`$. The question is whether the leaf of $j$ precedes the cut. When the class is $`(h,D_*(j)_{\lt h})`$, with digits indexed from zero, the answer is one exactly when digit $h$ is zero.

## Realizing the question by individual records

In a block with levels $g+1$ through $g+s$, slot $c$ has centre

```math
(i,j')=(g+s/2+1,cs+s/2+1),\qquad 0\le c\lt B .
```

These are odd link levels. Around the centre take square rings in the maximum norm of the two logical coordinates. At leaf slots use the active clock only. The inner square of radius one is indexed by the initial label $u$ of that slot's chain. Ring $t+1$ is indexed by $`X_t\cdots X_1(u)`$ for $`1\le t\le l`$. Put this nested square at the leaf slot specified by $D$ of its outermost index. At internal slots use both clocks, with the inner square and the $l-1$ successive rings indexed by the corresponding initial label and successive $Y$ images, placed using $`Y_l`$. Each physical label specifies its kind, clock, ring or inner square, index and relative offset. All other logical sites have public labels. Reserve physical label one for the centre of the first inner leaf square and label two for padding.

All these squares and their immediate neighbours lie in the ordinary copy cores. Indeed the maximal radius is $r$, the centres are $s$ apart within a block and at least $s$ levels apart between blocks, and margins to the first column and the ends of each block exceed $r+1$. The widths on adjacent levels exceed $b+1$. Each site of a square has both its uses already occupied by the next $S$ copy and the preceding $P$ copy, so no AND can read it as a spare. Every arrow moves at most one in each coordinate. Inside one ring the labels of both ends are related publicly. Across adjacent rings their relation uses just the corresponding permutation or its inverse. The same holds at the exterior with the placement bijection. Consequently **every single output record is a function of at most one bijection**. This holds for public outside positions reading an outer ring as well. Tables and arities are fixed.

Transpose label one with the centre label of inner leaf square $z$, conjugating both maps. Every affected output record, including records using those two labels, is inside an inner square and has publicly determined wiring given $z$. On the internal square indexed by $w$, exchange the active and dormant $S$ inputs to the outputs at offset $(1,0)$. Those records likewise have publicly determined wiring given $w$. Thus every fixed first list can be evaluated on the unmodified records, then corrected from $z,w$ alone. This works even for arbitrary input words and arbitrary single-name membership tests. The [joined link argument](clocks.md#exactly-the-promised-edges) applies unchanged. The unique sink includes exactly the active levels through the selected link. Its first bit is precisely the indicated comparison, with no other permitted answer.

## Two probability laws

In the base law all bijections, $z,w$ and $h$ are independent and uniform in their respective sets. Never supply $h$ to the observer. In the test law draw everything but $w$ the same way and choose $w$ uniformly among those giving class $`(h,D_*(j)_{\lt h})`$. This is a fixed distribution on legal inputs. If $\gamma$ is the reached class, the likelihood ratio is

```math
W=\frac{\mathbf 1\{\gamma=(h,D_*(j)_{\lt h})\}}{\mu(\gamma)} .
```

The formula uses the same prefix convention throughout. For fixed bijections and $z,h$, averaging $W$ over $w$ gives one. For fixed bijections and $w$, averaging over $z,h$ also gives one by balanced leaf ranks. Both identities hold if the starts are replaced by uniform indices at any common intermediate depth and the remaining bijections are fixed.

Fix a tape of a depth $T$ observer. Grant a stronger protocol. In each batch obtain simultaneous binary messages from separate holders of the respective bijections. A holder may compute arbitrary predicates of its whole bijection. Requests to holders depend only on previous batches. Reveal $z,w$ for free just **after** batch one. The correction above simulates the first list, and subsequent probes still concern individual holders. Use the raw first replies in the transcript. Under the base law, conditional on any history after a batch including the disclosed requests, the bijections remain independent. Indeed the constraints on each holder are then fixed separately. The information about any one bijection in the history is at most $T$ bits, since even given the independent requests there are at most $`2^T`$ reply paths. All combinations of requests and assignments are legal.

## Bounding concentration before the final batch

All logarithms below are binary. For any holder let $F(v)$ denote its output at index $v$, retaining just the class for the final cut map and just the rank for $D$. Let $\nu$ be the common marginal. For any history $\tau$ through a batch,

```math
\sum_{v=1}^n I(F(v);\tau)\le T+n\log_2 e .
\qquad (1)
```

Indeed the output vector is a uniform balanced assignment. Its entropy is at least $`n\mathsf H(\nu)-n\log_2 e`$ by $`n!\ge(n/e)^n`$ and $`u!\le u^u`$ in the multinomial count. Bound its conditional entropy by the sum of the conditional coordinate entropies. This proves (1).

Write $`K_\tau(v,y)=\Pr[F(v)=y\mid\tau]/\nu(y)`$ under the base law. For a fresh uniform index independent of the protocol, the probability that the actual output has $`K_\tau\gt F_0`$ is at most

```math
\frac{T/n+3}{\log_2 F_0}\qquad(F_0\gt1).
\qquad (2)
```

Indeed the mean log likelihood is the average information in (1). The negative part costs less than one bit by $`x\log_2(1/x)\le1/(e\ln 2)`$ for $0\lt x\le1$, weighting by the prior. Use Markov on the positive part.

For $`1\le i\le l`$, call the actual hop at layer $i$ bad if its output likelihood, using the base posterior after batch $i$, exceeds $`F_i`$. Write $`F_0=1`$ from now on. Under the **test** law the probability of any bad hop is at most

```math
2\sum_{i=1}^l F_{i-1}^2\frac{T/n+3}{\log_2 F_i}.
\qquad (3)
```

For the first hop the raw first messages are independent of the requests for fixed bijections. Each starting index is marginally uniform even for fixed bijections under the test law. Thus (2) applies on each side.

For $i\ge2$ work under the base law weighted by $W$. Fix the history through batch $i-1$ and all true bijections **except** the two at layer $i-1$. Their input indices are now fixed. The two remaining posterior distributions are independent. On restricting each to its good outputs at the specified input, the resulting subprobabilities are bounded pointwise by $`F_{i-1}/n`$ each. These are ordinary permutation steps. The event that the next left hop is bad depends only on its input, the history and its own holder's true bijection. The posterior of that holder after batch $i$ uses only its own new message given the history, by simultaneous choice and independence. Hence after majorizing both subprobabilities by scaled uniforms, average $W$ over the opposite uniform index, obtaining one. For a next right bad hop average over the left index and $h$ instead. The latter is independent under the base law and never enters the protocol. In either case the remaining fresh uniform index gives (2) after averaging over the fixed data. This bounds each first bad event and proves (3). No claim of independence conditional on the test law is used.

## The final prediction

Under the base law condition on the history through batch $l$ and the final message of the $D$ holder. Call this record $M$. Its information about $D$ is at most $T$. The other holders remain independent of $D$ given $M$. Even give their full inputs to the decoder now. On restricting to good last hops, the subprobability of each pair $`(j,\gamma)`$ conditional on $M$ is bounded by $`F_l^2\mu(\gamma)/n`$. To see this fix all earlier chain bijections and use independence of the two final holders and their likelihood bounds. Dropping earlier good restrictions only enlarges the bound.

For a uniform rank index and uniform digit position, the mean absolute conditional bias of that digit given $M$ and its true prefix is at most

```math
\sqrt{\frac{T+n\log_2 e}{nH}} .
```

Use (1) for $D$, the entropy chain rule on the $H$ uniform digits per rank, $`1-\mathsf H_2(p)\ge (p-1/2)^2`$ by differentiation, and Cauchy–Schwarz. For each fixed $M,j,h$ and prefix, the likelihood weight $W$ depends on the rank only through that prefix. Thus even with the other inputs revealed the gain over a fair guess on this event is at most the absolute conditional bias. Multiplying the good pair bound by $W$ cancels $\mu$ and leaves only the matching prefix. Summing over prefixes with their conditional probabilities, and over uniform $h$, bounds the total test-law advantage by (3) plus

```math
F_l^2\sqrt{\frac{T/n+\log_2 e}{H}} .
```

Set $`\log_2 F_i=128l(T/n+3)F_{i-1}^2`$. Then (3) is at most $1/64$. If along any sequence $`T/n=o(\log_2^{(l)}H)`$, then $`F_l=H^{o(1)}`$. In detail, $`\log_2 F_1=o(\log_2^{(l)} H)`$. Whenever $`\log_2 F_i=o(\log_2^{(l-i+1)} H)`$ with $i\lt l$, squaring $F_i$ and multiplying by $`128l(T/n+3)`$ gives $`(\log_2^{(l-i)}H)^{o(1)}=o(\log_2^{(l-i)}H)`$. This proves the assertion for fixed $l$. The final gain tends to zero. The bound is uniform over tapes and contradicts success $2/3$ on each input, proving the claimed lower order. For one batch give all non-$D$ bijections and the requests after that batch. They are independent of $D$ under the base law and the raw $D$ message does not use the requests. The same final calculation now uses the unconditional uniform index and class given that message, with factor one, giving $`\Omega(nH)`$.

## Upper bounds and the adaptive escape

Each forward permutation or slot name at a specified label is available by reading the $S$ output at the top of the corresponding ring, at negative level offset and zero column offset. Its input is one ring farther out or a public exterior position. Any desired bit of the next index or slot costs one mask. Batch one finds the cut token by probing all $n$ indicated active cut copies on the active indicator. It also identifies $z$ by reading the name at $`S_1`$ with $\ell$ digit masks. Batch $i+1$ can therefore read both actual hops at layer $i$, including the final cut slot, in $`O(\ell)`$ bits each.

To finish in $r$ batches, set $`b_{l+1}=\lceil\log_2 n\rceil`$ and $`b_i=\lceil\log_2 b_{i+1}\rceil`$ backwards for large widths. In batch one also read $`b_1`$ leading bits of $`X_1`$ at every index. In batch $i+1$ the prefix of the true image at layer $i$ is known at its start, since the preceding index is now exact and its prefix query was included. For every candidate in that prefix class obtain $`b_{i+1}`$ leading bits of the next map, using full $D$ slot indices at the last step. Each class has at most $`2n/2^{b_i}+1`$ indices with zero-based encodings. Thus each extra list after the first costs $`O(n)`$ bits. This gives the stated upper bound. One batch can simply read all names by digit masks, since the nonunary records are public here.

Allowing one more batch, skip all prefixes and read the one required $D$ slot at the end. This costs $`O_r(n)`$. For a linear lower bound even with arbitrary adaptation, fix the bijections and a request $z$ giving rank $A/2$. Choose $w$ uniformly among cuts at depth at least one. Half precede this rank and half follow it. On a transcript without a cut, each probe touches at most one possible token. Truncate the transcript at the depth bound. The fraction touched is at most $`T/(n(1-1/H))`$, so average success is at most half plus that fraction, also with coins.

Full recovery with unrestricted batches costs $`O_r(n)`$ as well. After locating the cut, classify each outer index by whether its block is earlier, the same or later, by two exterior masks. Propagate these indicators inward, one ring per batch using the forward copies. The relative level offsets settle membership in the equal block. Account for the centre transposition and use public levels for the remaining sites. Whole observations can do this in $`O_r(1)`$ queries. To avoid digit reads, identify $z$ via the $P$ copy at offset $`(-1,-1)`$ in each leaf inner square on the singleton mask at label one. Move the selected cut token outward by testing $P$ copies on the negative diagonal of the next ring, then at the public exterior, on the singleton mask of the previous diagonal position. This locates the cut. The classification and inward masks then apply. Printed access always suffices by reading the $`\Theta(m\ell)`$ bits. The adaptive colour upper bound also works in $`O_r(m)`$ printed bits here since the cut records have two publicly known alternatives and ordinary name reads cost $\ell$ each. The one-batch lower bound applies to individual printed bits too.

Consecutive $k$ values have bounded ratio. Public zero padding extends the bounds to intermediate widths. None of the constants or estimates here is asserted uniform in a growing batch count.
