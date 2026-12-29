# When the next rank needs a fresh observation

**PRIOR · compare · candidate obstruction.** There is a cubic price for a class of sequential records even with arbitrary computation, changing observations, free reuse of each wire, and just **one** final bit on the [exact middle promise](matrix.md). There is a nearly cubic price allowing a logarithmic number of names together. The restriction is on the information made available to a continuation. We do not charge a separate table merely because the time or name changed.

The question is whether the [image trial](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md) can carry $`n^{1-\delta}`$ scalar bits about each image, obtaining the other measurements by limited access to its history. The conclusion here requires either a large record, a large interaction with earlier computations, or a change of which images can be used together. It gives no lower bound for unrestricted positive decisions.

## The sequential model

Use the two-switch matrix, either orientation, and a fixed weight in its interval. Recall $`n=2M`$, $`d=\lfloor P/(128b)\rfloor`$. In the following test the prefix variables are $x,z$ and the continuation specifies a time $i$ by ending the run of the first kind of time columns, a name $c$ and a parity query $u$. All cuts with the same $x,z$ lie on **one** path of the prefix scan. The prefixes through time $i$ agree for every stopping time at least $i$. A wire already available at that cut takes the same value on all those continuations. If a computation depends on later permissions, its source cannot be counted as already present there merely because its value is known on one chosen suffix.

At each time $`1\le i\le d`$ choose a basis $`c_{i1},\ldots,c_{id}`$ of the name space before the trial and the switches. These bases may change between times. Standard units suffice. Put $`e=(i,j)`$ for the request with $`c=c_{ij}`$. The circuit has to work for every $u$ and every $e$. We can give the decoder $z$, $i$, $j$, all design constants and the trial seed for free. Giving it $z$ is just a relaxation in the lower test.

For each trial fix the following resources.

1. A record $`I_e`$ is a collection of **physical sources** available at the cut. Its addresses may depend on the public information just specified. They may not depend on the hidden word $x$ or the query $u$. All sources, including literals and gates, are counted just once globally irrespective of where or how often they are used. Duplicate copies of a wire within a record give no additional information. A gate with many outgoing wires is one source.
2. For the physical bound the record is a function of the genuine images $`Y_i(c')`$ for $`c'\in S_e`$, with $`c_{ij}\in S_e`$, $`\dim S_e\le b`$. First fix a menu of at most $B$ such subspaces for each request before seeing the switches. After seeing $z$ one may use any one of them. Other than this locality, the joint function is arbitrary. In particular any selection of linear observations, changed at every time and every label, is allowed. All labels and observed values of these images can be used jointly, with adaptive computations on them, arbitrary coding, and no limit on how much older computation is consulted to **produce** them. Other coordinates of these prefix images are fixed by $`i,z,c'`$. The single-record bound below does not require locality at all.
3. In addition to receiving the record, the continuation may have $h$ bits of arbitrary two-way communication between the side knowing the whole prefix and the side knowing the suffix. This allows arbitrary side information, checks and deferred refresh. For example, $t$ adaptive one-bit probes into any previous data of size $Q$ are covered by $`h=t(1+\lceil\log_2 Q\rceil)`$, including the addresses. An arbitrary one-way message of $h$ bits needs no address charge. Access to a different collection of nonlocal prefix sources chosen after the query must be accounted for here. If a decoder needs only some wires on a fixed unrestricted list, sending that whole list is always allowed at its bit length. All actual gates are charged in an upper bound. Communication is only a way of giving more power in the lower test.

One can first read the theorem with exact records. More generally, for each request the **whole** record may disagree with its local function with probability at most $`n^{-16}`$ over the trial and uniform independent $x,z$. Require the final decision to have error at most $`n^{-16}`$ per mask. It suffices that this last guarantee hold on average over $`x,z,u`$ separately for each request. No output besides the decision is required. The test does not assume amplification of a failing prefix.

This covers sequential implementations delivering short descriptions of a single response and refreshing them by limited reads, including a bank of other cached data. The projection defining the response is the triangular one in [the experiment](matrix.md#prefix-and-suffix-columns). Arbitrary functions of the entire prefix need not be functions of those responses. A proof for the local class would not automatically cover a change of projection that mixes all the requests.

## Bounds

For an unrestricted record of length $r_0$ at even one request, if the total communication is always bounded by $`r_0+h`$, then

```math
                         r_0+h\ge d-O(1).                            \qquad (3)
```

In fact short transcripts cannot occupy a substantial fraction of public choices at the stated accuracy. For the local records let $s$ be the maximum number of physical gates of a trial, and assume $`h\le d/4`$.

* At $`b=1`$, all requested record positions together require $`s=\Omega(P^3)`$. This allows all choices of bases above and fully nonlinear observations.
* At general $b$, put $`H=b+2\lceil\log_2 B\rceil+8\lceil\log_2 n\rceil`$. Then

```math
                   s+n+2=\Omega\left(\left\lceil d/H\right\rceil
                                           d^2/b\right).            \qquad (4)
```

For any fixed polynomial menu size and $`b=\lceil\ell\rceil`$ this gives $`s=\Omega(P^3/\ell^5)`$. Even at $`B=2^{P^{o(1)}}`$ it gives $`P^{3-o(1)}`$ at logarithmic $b$. Counting a whole bit rather than one of its two value flags only makes the test easier.

### The one-bit demand

For fixed $z,e$, let $`y=Y_i(c_{ij})`$. It is uniform on $d$ bits, since $`a_i(c_{ij})`$ is nonzero. The required answer is parity $`u^\top y`$ or its opposite. The same is true after conditioning on any other known data $W$ for which $y$ remains uniform and $u$ remains independent uniform.

Here is the communication estimate. A deterministic protocol of cost $q$ has at most $`2^q`$ rectangles at its leaves. A final output chosen locally by the suffix party can be sent for one extra bit, counted in $q$. Condition on public data as above. Write $`N_0=2^d`$. For a rectangle of probability $`\alpha\beta`$, let $`a_y`$ be the probability of its prefix side given $y$, and $`b_u`$ the indicator of its suffix side. Thus $`\sum a_y^2\le N_0\alpha`$ and $`\sum b_u^2=N_0\beta`$. The sign matrix $`L_{yu}=(-1)^{u^\top y}`$ has orthogonal rows of squared norm $`N_0`$, by pairing opposite signs at a differing coordinate. Its contribution in absolute value is at most

```math
 N_0^{-2}|a^\top L b|\le \sqrt{\alpha\beta/N_0}.
```

Summing and using Cauchy–Schwarz on the leaf masses gives absolute correlation at most $`2^{(q-d)/2}`$. This works for a prefix with many preimages of the same $y$. The count is independent of the decoder's computation. Averaging over public data proves (3). In particular, for a fixed trial and $z$ achieving error below $`1/8`$ at this request under uniform $x,u$, we need $`q\ge d-1`$.

A consequence without any restriction on the choice of equations is that providing $`n^{1-\delta}`$ bits for the requested image, then reading $`n^{1-\delta}`$ other bits adaptively from a polynomial bank, fails at $`b=1`$ for each fixed $`\delta\gt0`$. It fails even when the bank has already computed arbitrary answers about the mask. The next issue is whether using a long description actually costs fresh physical sources.

## What a wire can share

Fix the trial seed and $z$. For all except $`O(n^{-8})`$ probability in this choice, the record error over $x$ and the decision error over $x,u$ are each at most $`n^{-6}`$ at **every** request. Use Markov's inequality and union over the $`d^2`$ requests. Call this choice accurate.

For request $e$ put $`V_e=a_i(S_e)`$, the graph of the truncated linear transformation on its subspace. Its record is determined up to the stated error by $`F_x|_{V_e}`$. For two requests $e,f$ the sum of their spaces has dimension at most $`2b`$. By [property 2](matrix.md#two-arrays-of-fixed-linear-maps), the restriction of $F_x$ to this sum is a uniform linear map. Choose a basis of the intersection, extend separately to the spaces and take the union. It follows that the two restricted maps are independent conditional on

```math
                             F_x|_{V_e\cap V_f}.
```

Consider **all** physical wires in $`I_e\cap I_f`$ as a single vector. Their actual values agree on the common path. In the exact case they are determined by the displayed restriction alone. Indeed, once this restriction is fixed, every pair of remaining local arguments can occur. Two functions agreeing on all such pairs must be constant conditional on the intersection.

In the approximate case the two local predictions for the vector agree with probability at least $`1-2n^{-6}`$. Conditional on the displayed restriction they are independent. For two independent random variables the probability of agreement is at most the largest point probability of the first. Use a most likely first prediction as a function of the restriction. On average it errs against the first prediction with probability at most $`2n^{-6}`$ and against the actual vector with probability at most $`3n^{-6}`$. This argument pays the error once per pair regardless of fan-out or record length.

### Charging only fresh wires

Select a sequence of requests with the following property. For each selected $e$, its direction $`a_i(c_{ij})`$ lies outside

```math
               W_e=\sum_{f\ \mathrm{earlier\ selected}}(V_e\cap V_f).
                                                                  \qquad (5)
```

Here earlier refers to the accounting order, which may order several requests at one time. The prefix trajectory is unchanged. The sum in (5) lies inside $V_e$, so property 2 implies that $`Y_i(c_{ij})`$ stays uniform after revealing $`F_x|_{W_e}`$ for free. The accounting choices will depend only on public data. This free information supplies all repeated wires by the preceding argument, with total error at most $`3d^2 n^{-6}`$. If more than one prediction is available, use the first.

Send the remaining fresh wires of $I_e$ as one message, then run the allowed interactive protocol. With the extra final output bit this decides the parity at error below $`1/8`$. Thus at least $`d-h-2`$ fresh sources are necessary at **each** selected request. We never sum a per-use cost for a common gate. The sets of fresh sources are disjoint by construction. Inputs and constants account for at most $`n+2`$ sources in all. This proves a physical price as soon as there are enough such requests.

## Selecting times and names

At $`b=1`$ take all requests with $`(Zc_{ij})_i=1`$ in time order. Each graph direction is different from every earlier direction. Its first part identifies $c_{ij}$, its latest nonzero time coordinate rules out every earlier time, and the basis has no repeats at a fixed time. Over the binary field two distinct nonzero directions have disjoint one-dimensional spans. Hence (5) holds. By property 1 the expected number of selected requests is $`d^2/2`$. Discarding inaccurate choices loses at most $`O(n^{-8}d^2)`$ in expectation. Some accurate choice selects at least $`d^2/3`$, proving the cubic conclusion. For exact locality this also gives the same order of lower bound in expectation over the trial seed.

At general $b$ take the times $`1,1+H,\ldots\le d`$. For two requests at times $`i\lt i'`$ and two fixed menu choices, a nonzero intersection requires some nonzero $c$ in the first subspace to satisfy $`(Zc)_{i+1,\ldots,i'}=0`$. The first part of the graph vector forces the same $c$ for both times. By property 1 and a union bound this has probability at most $`2^{b-H}`$ over $z$. Fix the seed before taking this probability. All tested cross-time intersections vanish except with probability at most $`d^4 B^2 2^{b-H}\le n^{-4}`$. Thus one can take an accurate choice for which disjointness holds for every menu selection, even after the actual $z$ is known.

At a single selected time greedily choose any demand outside the span of the subspaces of previous choices at this time. Each choice adds at most $b$ to that span. Since the demands are a basis, at least $`\lceil d/b\rceil`$ can be taken. The map $a_i$ is injective and linear, so the new graph direction is outside the span of those previous spaces at this time. Earlier tested times have zero intersection with its space. This proves (5) and hence (4). No independence of all selected spaces jointly has been assumed. Only two at a time, and then subspaces within the current one, enter the argument.

## Refresh interpretation

For example, at $`b=1`$ take the selected accurate choices in the proof. If $`r_e`$ distinct fresh sources are used for request $e$ and $`h_e`$ further bits of interaction suffice, then

```math
        \sum_{e\ \mathrm{selected}} h_e
           \ \ge\ (d-2)\,\#\{\mathrm{selected}\}-(s+n+2).
```

A subcubic circuit in this model would therefore need linear information from outside the local records on a positive fraction of these requests. A single bit stored in many records does not count again. The sum of interactions is a traffic bound only. One circuit can reuse a large nonlocal computation across many different continuations, so an unrestricted gate lower bound does not follow from that sum. In particular, the restriction is **not** that every intermediate answer be a full stored vector or that a fixed list of future equations have small rank.

## A cheap escape on the test closures

On the requested inputs themselves, a deterministic positive circuit of size $`O(P^2)`$ can ignore the records. Use the two positions for each switch, time, selector and query as the two flags of the corresponding bit. This includes the plain time column as the zero flag of the paired time column. Evaluate $`Ec`$, multiply componentwise by $z$, apply $D$, keep the time positions with high time flag, prepend $c$, apply $G$, multiply componentwise by $x$, apply $U$ and take the inner product with $u$. Use its zero flag. All these operations are ordinary linear transforms or componentwise binary products on exact flags, implemented by AND/OR truth tables in both signs. Dense linear transforms use at most quadratic size in the total dimensions. For the other orientation dualize this whole circuit. The top lift and unused columns need no tests for this restricted purpose.

Monotonicity gives correctness on the upward closure of the tested positives and the downward closure of the tested negatives, including all tested widths and overlaps. This circuit retains raw data for broad later use. It pays for every physical gate. It is not offered as a supplier on every promised mask of the matrix. The example shows exactly why the interaction bound is necessary. The output can use a linear number of raw wires after seeing the query. Charging those wires afresh at every possible time and requested name would give a fictitious cubic price.

[Sharing.lean](Sharing.lean) checks exact common information under the join condition, the modal probability bound, the subspace exclusion and counting disjoint fresh sources. [Parity.lean](Parity.lean) checks the rectangle and leaf estimates from orthogonality. [overlaps.py](overlaps.py) exercises both arguments including cases with genuine common information. The proof of application to the matrix and all asymptotic bounds are by hand.
