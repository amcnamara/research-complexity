# A linear bit cost at locality two

[Promise obligation](../../../../../../OBLIGATIONS.md) · [Underlying exchange](exchange.md) · [Lean](Transport.lean) · [Checks](check_bits.py)

**Result.** For infinitely many printed lengths $N$ at $K=2$, reducing exactly three other endpoints of one colour to exactly one costs $`\Omega(N)`$ input **bits** somewhere in checking a single proposed target answer, including preprocessing and decoding. In particular, in the notation of [the pointer bound](exchange.md), with costs now in individual bit reads,

```math
p+4q+e=\Omega(N). \qquad (4)
```

This includes arbitrary preprocessing, sharing its results, probes to table entries or names, adaptive jumps, nonuniform tests and targets of any fixed locality. Here $q$ pays for one whole target proposal. With $h$ target bits produced at cost $a$ each, one can use $q=ha$. Only observation of the source is charged. There is no input-dependent advice. All bounds are worst case over promised inputs, names and coins. A uniform polynomial-size output is allowed.

The bound holds even with independent random coins if the target always has exactly one other endpoint on promised inputs and its colour is right with probability at least $2/3$. A reduction allowed to produce arbitrarily many endpoints on its failure event need not meet this hypothesis.

**Scope.** Reading the whole description pays this cost. An unrestricted polynomial-time transformation could do so. This gives an obstruction to restricted transformations and leaves the general map open. The point of (4) is that observing a *guessed answer*, with no cost for choosing its name, still requires this budget. An ordinary deterministic decision-tree bound for computing the bit would not imply that.

## Put many encodings on each row

Use the pointer graphs in [the exchange proof](exchange.md), including all controls and completions. Take $k$ a positive multiple of $32$, $`L=2^k=4n`$ and $`w=k/16`$. Keep their original $k$-bit labels with the colour first. Each row has two pointers. Split each pointer into four consecutive fields of $k/4$ bits. For each field value $v$, permit **every** $k$-bit address $x$ with $Dx=v$, independently for each of the eight fields per row. Here $D$ is a fixed binary matrix with $k/4$ independent rows and $k$ columns. Choose it so every nonzero linear combination of rows has weight at least $w$.

For completeness, choose each next row outside the Hamming balls of radius $w-1$ around the current span. One ball has size at most

```math
\sum_{j=0}^{w-1}\binom{k}{j}\ \le\ 4^{k/16}(1+1/4)^k\ \lt\ 2^{k/2}.
```

The span has fewer than $`2^{k/4}`$ words before each addition. The greedy choice exists, keeps the weight property and can be found by enumeration in time polynomial in $L$. No per-length advice is needed.

Call the set of all permitted address strings for a graph its fibre. Use the uniform measure on it only for counting. All fibres have the same size. In one field, fixing any $`r\lt w`$ address positions to any bits leaves exactly $`2^{k-k/4-r}`$ choices, independent of $v$. Indeed, deleting those columns leaves full row rank, since a dependence would give a nonzero row combination supported on the deleted positions. This is the elementary dual-distance property of linear orthogonal arrays, also stated in [Guruswami, Coding Theory, Fall 2018, problem set 1, exercise 3](https://www.cs.cmu.edu/~venkatg/teaching/au18-coding-theory/pset1.pdf#page=2).

In a partial bit assignment call a row **heavy** if it fixes at least $w$ address bits in total in that row. All other rows are light. By independence, if two graphs differ only in rows light for that assignment, it holds on the same fraction of both fibres. This statement concerns an individual assignment. Different tests may read different bits.

## Print the addresses without revealing their values elsewhere

First build a joint ordered binary circuit array on the old $k$-bit label $z$. The last $2k$ wires supply the two pointers. Its only varying bits will be low bits of gate argument names.

1. Compute all indicators $[z=j]$ and all indicators that field $c$ of $z$ equals a specified value. Binary prefix trees use $O(L)$ gates in total. For each field position $c$, lay out an aligned block of $L$ separate copies, the copy at offset $x$ being the indicator that field $c$ equals $Dx$. Use zero-based names and start each block at a multiple of $L$. Every wire in these blocks is fixed by the size.
2. For each possible successor $j$, take one tap per field at the address printed for that field of $P(j)$. AND the four values with $`[z\ne j]`$. This gives exactly $`[P(j)=z]\land[z\ne j]`$. On our reciprocal tables the vector has a one just at the nonself successor of $z$, or is all zero if that port is missing. Swap $S,P$ for the predecessor. The self exclusion is important because a missing reverse proposal uses self. All gates have fixed truth tables. Each tap can be a copy ignoring a second, fixed argument.
3. Convert the zero-or-one-hot vector to an index, defaulting to $z$ when it is zero. A subtree of height $i$ outputs presence and an $i$-bit suffix, all zero on absence. OR the presences, use right presence as top bit and OR corresponding lower bits. The gate cost is $`O(\sum_{i=1}^k i L/2^i)=O(L)`$. Select the default by the root presence bit. Add output copies and pad before them to a power of two $s$ of order $L$, with $`s\ge3k`$.

Only the low $k$ bits of each tap name vary. Those are exactly the address bits. This is a uniform generator of descriptions. It never needs an endpoint or even the decoded fields to print a particular choice of addresses.

Apply [the bit projection for ordered circuits](../bit-map-cost/transfer.md), Sections 1–4 at `487445313c539bb2e769e060594e1c6f533e2ac6`. Its hypotheses hold with $k$ primary inputs, $s$ wires in earlier-parent order and the two outputs in fixed positions. Its auxiliary source starts from an empty trace. Thus it need not print a source trace containing values of our variable taps. The aligned copies of the original wire arrays in its Section 4 keep each varying name bit as a single copied bit. Slot and event tables are fixed here because all original truth tables are fixed. The result has $K=2$, $`m=\Theta(L)`$, $`N=\Theta(Lk)`$ including every name and table, and it preserves every other endpoint, its orientation and colour. A fixed size header would add only $O(k)$ bits. This step uses the cited candidate, including its treatment of arbitrary corrupt words. The bound for ordered circuits before this step is independent of it.

Consequently a partial assignment of at most $B$ printed bits either is inconsistent or pulls back to an assignment fixing at most $B$ individual address bits. Repeated copies are identified. In particular, the number of heavy rows is at most $`d=\lfloor B/w\rfloor`$. There is no assumption about which bits receive attention.

## Weighted bound

Consider a finite list of red or blue partial assignments of width at most $B$, with nonnegative weights. An assignment contributes its weight when satisfied. Allow repeated entries with their own indices. Use the following requirements.

* Every encoding of every single-path control $`I_f`$ receives total weight at least one.
* On every encoded exact-three graph in the promise the total is at most $`\lambda`$ and wrong-colour weight is at most $`\epsilon`$. Take $`\lambda\ge1`$ and $`\epsilon\ge0`$.

Only the completions and joint deletions used below need the second condition. The second condition places no lower bound on the promised weight. For $`d\le n/4`$ put

```math
\delta=\frac{\epsilon}{1-2d/n}+\frac{\epsilon}{1-3d/(2n-1)}.
```

Then

```math
(n-1)(2-\lambda-\delta)\ \le\ 4d. \qquad (5)
```

In particular any fixed $`\lambda+2\epsilon\lt2`$ implies $`d=\Omega(n)`$ and hence $`B=\Omega(N)`$. If $`\lambda=1`$ and $`\epsilon=1/3`$, supposing $`d\le n/32`$ gives both denominators at least $15/16$, hence $`\delta\le32/45`$, whereas $`4d/(n-1)\le1/6`$. This contradicts (5). Thus $`B\gt nk/512`$. When $`\lambda=1,\epsilon=0`$ the stronger $`4d\ge n+1`$ holds.

### Control weights

For clarity recall the controls. The blue source is $`s_0`$, reserving $s$ above for the circuit length. For each permutation $f$ on $`\{s_0\}\cup R`$ with $`f(s_0)\ne s_0`$ and $n$ active red vertices $R$, cut the edge from $`t=f^{-1}(s_0)`$ to $`s_0`$. Keep all other edges of the permutation and loops on the $n$ red and $2n-1$ blue spares. The source and $t$ are the only endpoints.

For each assignment index $i$, multiply its weight by its fraction of the control fibre. Divide these products by their sum to obtain masses $`\mu_f(i)`$ adding to one. The divisor is at least one. Whenever an assignment is light on all changed rows, its mass is therefore at most its original weight times its fraction on the changed graph.

* Join two distinct uniformly sampled red spares. Both spares are light for a given assignment with probability at least $1-2d/n$ by the union bound. For that event the mass of a blue assignment transfers to wrong weight on the red completion. Summing over assignments and averaging over the edge bounds the blue control mass by $`\epsilon/(1-2d/n)`$.
* Append a uniformly chosen blue spare to $t$ and join two further blue spares, sampling all three without replacement. For a red assignment light on $t$, the probability all changed rows are light is at least $`1-3d/(2n-1)`$. This time it transfers to wrong weight on a blue completion. The total red control mass light on $t$ is at most $`\epsilon/(1-3d/(2n-1))`$.

Thus control mass light on $t$ is at most $`\delta`$, separately for each permutation. The averaging uses only fixed assignments, even for adaptive tests.

### Exchange and charge

For an ordered choice $`r\in R\setminus\{t\}`$, put $u=f(r)$ and exchange rows $t,r$ in the permutation to obtain $g$. Its cut row is $r$. Call an index hit from $f$ if $r$ or $u$ is heavy for it. Write $H(f,r)$ for its total hit mass. From $g$ the test for a hit uses $t$ or $u$. We claim

```math
H(f,r)+H(g,t)\ \ge\ 2-\lambda-\delta. \qquad (6)
```

For $u=t$ all misses on the first side are light on its cut row. Their total mass is at most $`\delta`$, and the other side has mass one. Use $`\lambda\ge1`$. The case $u=r$ is symmetric.

Otherwise delete $`r\to u`$ from the first control, or equivalently $`t\to u`$ from the second. The resulting graph has exactly the three red answers $u,t,r$. This includes the case in which a cycle is opened. For each index consider its two miss contributions, counting a hit as zero. Each contribution is at most the **same** quantity, its weight times its fraction of the deletion fibre, since only light rows changed on that side. These common upper bounds sum to at most $`\lambda`$.

An index contributing on *both* sides must be light on $t$ because it missed from $g$. Charge one contribution to the common upper bound and any extra first-side contribution to the first control's light mass, at most $`\delta`$ in total. Hence both miss masses together are at most $`\lambda+\delta`$. This proves (6). No coupling of full encodings across the controls is needed.

For fixed $f$ and a fixed assignment, at most $2d$ choices of $r$ hit, by injectivity of $f$. Weighting by $`\mu_f`$ gives $`\sum_r H(f,r)\le2d`$. Sum (6) over all controls and their $n-1$ choices. The exchange is an involution, so the two hit totals coincide. Cancelling the number of controls gives (5). With zero error every positive control mass is heavy on $t$, so there are at most $2d-1$ choices hit, since $r=t$ is excluded. At $`\lambda=1`$ this gives $`4d\ge n+1`$, also true immediately when $`d\gt n/4`$ by integrality here.

The coefficient two has a simple obstruction. On the normalized pointer graphs count one unit per sink. A sink can be certified by its row, namely self successor and nonself predecessor. This gives one unit on controls and two correct units on exact-three instances. In the ordered arrays each such test reads the eight addresses of that row using $8k$ bits. Thus one cannot extend the weighted conclusion to $`\lambda=2,\epsilon=0`$ on these source arrays. This is a counting example, without a claim that two other answers are possible in a valid target.

## Why a three-to-one map gives such weights

For fixed randomness and each candidate target name take all accepting deterministic transcripts, including the reported colour. A transcript's probed bits form a partial assignment. On any input satisfying it, the same adaptive run follows by induction. Distinct paths of a given test are disjoint. Give every transcript that seed's probability. Reusing coins across tests causes no problem since only sums of contributions are used.

Use the target endpoint tests and single failure name of [the pointer proof](exchange.md#consequence-for-three-to-one). The target description and width must be consistent across probes on the promise. Charge $p$ for shared preprocessing, $q$ per whole pointer, $e$ to decode. A test of a nonzero target vertex needs at most four evaluations. With a fixed valid source there is another endpoint. Otherwise a failure name checking the source or malformed setup suffices on controls. Even if costs are promised only at three, cap each deterministic procedure at its budget and complete the resulting trees by default outputs. These give total pointers and colour reports for the fixed setup, or an explicit setup failure. Thus the total weight is at least one on each control. All names can be indexed in a common finite set with unused names rejected. No input-dependent information enters except through counted probes.

On promised inputs there is exactly one endpoint and no failure for every seed. Hence $`\lambda=1`$ and $`\epsilon`$ is the colour error. Use $B=p+4q+e$ in (5). This proves (4). Exact transformations use one seed. For an expected multiplicity variant one must actually bound the **expected count** of active names and wrong names. A probability of violating uniqueness by itself does not give those bounds.

## Verification and failure tests

[Transport.lean](Transport.lean) checks the inequality for the two miss contributions (`weightedPair`) and the involution sum (`weightedAggregate`) over real weights. The fibre property, the two completion averages and the per-control hit cap are supplied by hand. The Lean file also checks a weaker finite-set route (`transport`, `pairedHits`, `aggregate`). To use that route at zero error and unit weight per accepted name, lower the heavy threshold to $w/2$ and suppose $`d\le n/4`$ with that threshold. Two accepting names on a control would both survive joining two red spares light for both, by extending their joint partial assignment. Existence then gives a partition by control transcripts. Two misses from one side realized together on the deletion fibre would extend back since together they fix fewer than $w$ bits per changed row. Misses from opposite sides cannot coincide since $t$ must be heavy on one side and light on the other. Transport disjoint unions and count hits. The weighted proof avoids the halving of the threshold. All five Lean statements report `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19 and trust zero.

[check_bits.py](check_bits.py) checks the greedy matrix for $k=32$ without instantiating a graph of that size. It checks a toy two-output eight-bit matrix on all projections of up to three bits and an adaptive family of partial assignments. The two-bit even and odd parity classes illustrate why one-bit marginals alone cannot transport arbitrary disjoint unions. The sets $`x_0=0`$ and $`x_1=1`$ are disjoint in the even class and intersect in the odd one. The script also builds 864 ordered arrays of 512 wires for the $k=4$ toy case using parity for each one-bit field. It checks every proposal at every label and verifies that only the intended address bits vary. It does not run the subsequent published projection. These are author tests, with no independent review claim.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one
python3 -B "$d/check_bits.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Transport.lean")
```
