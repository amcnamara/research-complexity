# Cheap verification with nearly full mean identification cost

[Small exact trees](check_partition.py) · [Deficit bound](Partition.lean) · [Earlier worst-case comparison](../bit-redundant-seeds/recovery.md)

For the synthetic controls we need ambiguity to survive **typical** short adaptive transcripts, with no large padding of the printed input. This note gives a component for that purpose.

## Claim

For every $\eta\gt0$ there are partitions of arbitrarily large binary cubes of dimension $L$ into subcubes of a common codimension $`s\le\eta L`$, for which identifying the containing piece on a uniform word has minimum expected exact decision-tree cost at least $`(1-\eta)L`$. We can take $`s\ge\log_2 L`$. Width here is the number of fixed sites in a piece. There are exactly $`2^s`$ pieces. Given a piece index its membership costs at most $s$ probes on every word. No complexity bound is imposed on computing the trees or the partitions from their parameters.

The two important features together are small maximum width and mean identification cost close to the entire input length. A worst-case depth gap alone need not supply either density on uniform inputs or control of the length including storage.

## A matching with a hard-to-skip coordinate

For large $d$ let $`u=\lceil3\log_2 d\rceil`$. There is a partial matching of the $d$-cube that covers at least $1/10$ of its vertices and has the following property. On every axis-aligned subcube with $u$ free coordinates, at most a $`2u/d`$ fraction of its vertices are matched **along a free coordinate**.

Select each edge independently with probability $1/d$ and retain only isolated selected edges. The expected covered fraction is $`(1-1/d)^{2(d-1)}`$, tending to $`\exp(-2)`$. In one specified subcube the initial number of selected internal edges is binomial of mean $`u2^{u-1}/d`$. By the multiplicative Chernoff bound its probability of exceeding twice the mean is at most $`\exp(-u2^{u-1}/(3d))`$. Even after a union bound over at most $`3^d`$ subcubes this tends to zero. As the covered fraction is at most one, the required two properties coexist. Each internal edge covers two vertices.

Use $`r=\lceil\log d\rceil`$ successive sections of $d$ bits and one final bit, in total $`D=rd+1`$ bits. At the first section in which the word belongs to a matched pair, flip its matched coordinate. If there is no such section, flip the last bit. This is a fixed-point-free involution. Its pairs form a partition of width $D-1$. Call the coordinate within a pair the wildcard.

In an ordinary tree identifying the pair, to save a read in one particular section the algorithm must leave the actual wildcard unread there. Stop when $d-u$ distinct coordinates in this section have been read, completing the order arbitrarily if necessary. Even with every other section given, the remaining bits are uniform, so the chance of such a skip is at most $`2u/d`$. The probability of falling through all sections is at most $`(9/10)^r`$. Thus the expected saving is $o(1)$ out of $D$, while every piece saves one site in its verification. We next make this estimate robust when the algorithm can read partial information about each of the $D$ bits.

## Replacing a bit by many independent copies

Let a child partition on $L$ sites have width $s$ and optimal uniform mean identification cost $`\lambda L`$. Take $B$ independent copies. Colour each tuple of their piece indices by a bit. We can choose a fixed colouring so that, after **any partial assignment** leaving at least $`\epsilon B/2`$ copies with undetermined indices, the conditional mean of the bit is within $\nu$ of $1/2$. Here $`\epsilon,\nu\gt0`$ are fixed before choosing $B$ sufficiently large, with $\nu\lt1/2$.

Indeed the posterior is product. An undetermined piece index has all atom masses at most $1/2$ because the intersection of a piece with the remaining subcube, if proper, has at most half its size. Thus the maximum tuple mass is at most $`2^{-\epsilon B/2}`$. For independent fair colours the weighted sum of the colours is outside the desired range with probability at most
```math
2\exp\!\left(-2\nu^2 2^{\epsilon B/2}\right).
```
This is Hoeffding's bound, using that the sum of squared weights is at most their maximum. There are at most $`3^{BL}`$ partial assignments. The union bound tends to zero with $B$ for each fixed child. We use this colouring as the value of a **packet** of $B$ child words.

Here is the cost of reaching a state where the colour guarantee might fail. For **every** adaptive procedure, except with probability at most
```math
\frac{4(L+1)^2}{\epsilon^2 B L},\qquad (1)
```
at every time with fewer than $`(\lambda-\epsilon)BL`$ reads of the packet, there are at least $`\epsilon B/2`$ undetermined child indices. The procedure can interleave other independent packets. Fix their input bits and any coins first, leaving an adaptive procedure on just this packet. This is a bound for each procedure with one common chosen colouring.

For one child under a restriction let $V$ be the least expected additional cost to identify its piece. If the next read leaves values $`V_0,V_1`$, then $`V\le1+(V_0+V_1)/2`$ by following that read by optimal continuations. The posterior within each child is uniform on the remaining subcube. At local time $t$ set
```math
X_t=\lambda BL-t-\sum_{j=1}^B V_j(t).
```
Start at zero. A step changes the deficit by at most $L+1$ in absolute value and has nonpositive conditional mean increment. Eliminate repeats and stop at the first violation, padding by zero increments to $BL$ steps. If there is a violation, the remaining sum is at most $`\epsilon BL/2`$ and the stopped deficit exceeds $`\epsilon BL/2`$. For any increment $v$,
```math
((x+v)_+)^2\le(x_+)^2+2x_+v+v^2,\qquad x_+=\max(x,0).
```
The final expected squared positive part is at most $`BL(L+1)^2`$. Markov gives (1). This argument controls the first dangerous time even if probing order uses the colouring.

## Composition

Use $D$ independent packets. Feed their colours to the matching partition. For each matched pair, specify exactly the child piece indices in the $D-1$ nonwildcard packets so that their colours match the pair. Leave the entire wildcard packet free. The resulting sets are disjoint subcubes covering the whole input. Indeed every full input has one outer pair and one tuple of indices for its specified packets. The new length and width are
```math
L'=DBL,\qquad s'=(D-1)Bs .
```
Take $`\epsilon=\nu=D^{-2}`$ and choose $B$ so large that (1) times $D$ is at most $`D^{-2}`$. Also take $B$ large enough that $`s'\ge\log_2 L'`$. Call a packet charged when at least $`(\lambda-\epsilon)BL`$ distinct positions in it have been read. We only use stages with $\lambda\gt\epsilon$.

Consider any tree identifying the new piece exactly. With probability at least $`1-D^{-2}`$ no packet ever violates the count in (1) before charge. On that event all but possibly the wildcard packet are charged at termination, because all their child indices must be determined.

For one particular section of $d$ packets stop when $d-u$ of them are charged. Extend the reading order on a terminated path if needed. If this section contains an uncharged wildcard at successful identification without any violation, the stop occurred before or at termination and the matching edge went along a then uncharged coordinate. For each stopped transcript at which the $u$ uncharged packets have the specified count of undetermined indices, **without conditioning on future good behaviour**, their colours are independent with each bit probability at most $`1/2+\nu`$. This follows from the rectangular restrictions of the transcript and the simultaneous colouring guarantee. We can further fix the charged packets and the other sections before applying the bound. The remaining colour law has density at most $`(1+2\nu)^u`$ relative to uniform. Thus the unconditional probability of this type of skip with no violation is at most $`(1+2\nu)^u 2u/d`$.

For the last coordinate, the probability of reaching it in the matching, before any observations, is at most $`(1+2\nu)^D(9/10)^r`$ by the same density comparison at the empty restriction. Put
```math
\sigma_d=r(1+2\nu)^u\frac{2u}{d}+(1+2\nu)^D(9/10)^r=o(1).
```
The expected number of charged packets is at least $`D-\sigma_d-D\cdot D^{-2}`$, since a skip saves only one packet on a good run. Dividing the expected number of reads by the new length gives
```math
\lambda'\ge(\lambda-\epsilon)(1-\sigma_d/D-D^{-2})
\ge\lambda-2D^{-2}-\sigma_d/D .
```

Start from a single bit with its two singleton pieces. Fix a positive integer $C$ large enough that $`\exp(-C)\lt\eta`$. Take $d$ sufficiently large that $`C(2/D+\sigma_d)\lt\min(\eta,1/2)`$. Use $CD$ stages, keeping this $d$ fixed and choosing new sufficiently large packet counts at each stage. The ratio of width to length falls to $`(1-1/D)^{CD}\le\exp(-C)`$ while the loss in normalized mean cost is at most $`C(2/D+\sigma_d)`$. This proves the claim, including arbitrarily large final dimensions by the last packet choice.

## Consequence and comparison

For the application it matters that **many** candidate pieces can remain. If at some time only $j$ possibilities remain in a restriction, then $`V\le js`$ by checking them individually. Hence the packet estimate also limits how quickly one can generate very short lists on all its independent copies.

The same packet argument gives a Boolean consequence. Take one final packet of many copies of the constructed partition and output its colour, with $\nu\lt1/2$. An exact tree cannot stop while the colour law is within $\nu$ of fair at its actual transcript. By (1), the mean cost of computing that bit divided by the packet length is at least $`(\lambda-\epsilon)(1-o_B(1))`$. Yet specifying all child piece indices gives a monochromatic subcube partition with the same small width ratio $s/L$. Thus along a sequence with $\eta,\epsilon$ tending to zero the uniform mean exact decision cost divided by length tends to one and even the maximum width divided by length tends to zero. This is a consequence of the verification component. The later control only needs identification of piece indices.

* [Kothari, Racicot-Desloges and Santha, Theorem 1 and section 4](https://arxiv.org/pdf/1504.01339v1#page=10) use recursively composed four-input majority with a specially chosen hard distribution for a separation in randomized query complexity. Their estimate does not give the uniform density needed here.
* [Köhler-Schindler and Steif, v1, Theorem 5.3 and the following discussion](https://arxiv.org/pdf/2408.12995v1#page=28) distinguish expected algorithmic cost and expected subcube partition cost on product inputs. The discussion on page 29 proposes an iteration with parity to separate them. The Boolean consequence addresses that comparison on fair bits by varying the colouring and the number of copies with the stage. It does not answer their Question 8.1 about a fixed iteration.
* [Suruga, v1, Theorem 1](https://arxiv.org/pdf/2608.04152v1#page=3) concerns amortized costs of independent instances. Here the stopped deficit bound is elementary and we also need one colouring that works simultaneously on every high-uncertainty restriction. The proofs above do not assume a separation or a direct product theorem from these works. These comparisons establish no priority.

## Checks

[Partition.lean](Partition.lean) proves the one-step squared positive-part bound, the stopped binary-tree tail under the stated drift and increment hypotheses, the conversion from residual work to remaining copies and the cost arithmetic of a stage. Pinned Lean at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The matching and colouring existence arguments, restriction laws, recursion and identification lower bound are hand proofs.

[check_partition.py](check_partition.py) computes optimal exact mean costs by dynamic programming over all ternary restrictions of small examples. A partial matching in a three-bit section with a fallback bit gives cost $13/4$ at width three, and two sections give $101/16$ at width six. The four-bit example lifted with two-bit parity packets gives cost $13/2$ at width six on eight inputs. The script visits 8,829 restriction states in these computations. It also checks the posterior atom bound on 729 restrictions of two three-bit partitions and the quadratic step on 1,458 adaptive choices in a separate example with two three-bit ANDs.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_partition.py
```
