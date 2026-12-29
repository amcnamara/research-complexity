# Boundedly many chosen labels need direct observations

[Local path](prefix.md) · [Control experiment](../bit-redundant-seeds/prediction.md#the-experiment) · [Finite checks](check_contests.py) · [Counting lemmas](Cuts.lean)

Here is an adverse example with a **unique varying answer**. A predictor cannot choose a more convenient name. Given any direct budget $`B(k)=o(k)`$, one sequence of synthetic controls at target locality two defeats every fixed number $T$ of chosen labels with success tending to zero. It uses the actual address prints, deterministic common coins and $`p+4q+e=o(N)`$. Two limitations are decisive. The specified larger direct budget $`\lfloor w/4\rfloor`$ predicts perfectly for large $k$. The transformation always reports red, so fails the promised blue side.

## Contests with shared pins

Let $m$ be an integer tending to infinity with $m=o(k)$ and $B=o(m)$. For example take $`m=\lceil\sqrt{k(B+1)}\rceil`$. For every $h\ge2$, allocate
```math
E_h=\binom h2,\qquad L_h=\left\lfloor\frac{m}{2^h E_h}\right\rfloor
```
contests of size $h$. Only finitely many occur and $`\sum_h E_h L_h\le m`$. Each has one bit per unordered pair, with $`b_{ij}=1`$ for $i\lt j$ meaning that $j$ beats $i$. These bits need not define a transitive order.

In each contest admit the participants one by one. The first wins initially. Each newcomer plays the current winner and the survivor continues. Encode all winners in the [gate trace](prefix.md#gate-access), as follows.

1. Store the current winner by a one-hot vector $z$. Give participant one colour zero. Just before admitting $j$ compute its permanent colour bit $`c_j`$ as the complement of $`\bigvee_{i\lt j}(z_i\land c_i)`$. Each colour has exactly one designated gate.
2. For every $i\lt j$ use the variable gate $`b_{ij}\land(c_i\oplus c_j)`$ on these two designated pins. AND with $`z_i`$ and OR the resulting bits. This gives the winner bit of $j$ because its colour differs from the incumbent's. Clear the earlier winner if $j$ wins.
3. Use chains of binary gates, the first activity gate as the active one, and XOR against that gate for complementation. All later fixed tables are zero preserving. A length $O(m)$ ordered trace suffices by summing $O(j)$ per entrant. Include each contest's final one-hot vector in the trace.

Apply the path at `5407b02397d7ee5ac37713a37583e20e7c7e5b4a`. The only nonzero endpoint contains **all** the winners. A chosen label returning both proposals, however malformed, reveals at most three cuts simultaneously over all contests. For a cut, the predictor may choose an arbitrary binary colouring separately in every contest and read every crossing edge. We can even allow the three cuts sequentially.

## Actual printed positions

Use the [address layout](../bit-three-to-one/bits.md#put-many-encodings-on-each-row) at `2b89cf0f1af9475c1a7ffc09e79913031baa5163` and [ordered projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6`, with $`2^k=4n`$, $k$ a sufficiently large multiple of 32, $w=k/16$ and $`N=\Theta(nk)`$. Assign a distinct one of the first $m$ positions of the first forward address field to each contest edge across all contests. Define its bit by XOR of this position over all $n$ active red rows. The aligned block uses the address as the low bits of an argument name. The variable taps in the ordered projection retain printed copies of these positions. One such copy per position suffices.

Take $p=e=0$ and $q\le 2nm$, counting probes to **printed bits per whole proposal**, using the fixed width and reporting the first answer bit. On each cut, read exactly the indicated positions of the crossing edges in fixed order. Even the list of addresses and returned bits on this evaluation can be simulated using the cut when all but one row are known. No setup information or input-dependent advice is used. The target is source-valid for every word. There is a single seed used on both sides of every ordered choice. Equivalently one can draw independent coins and ignore them. All red promises succeed and all blue promises fail, even with arbitrary failure multiplicity allowed. The example is a test on controls, with no guarantee of colour agreement in general.

Fix either side of any ordered choice of [the two controls](../bit-redundant-seeds/exchange.md#two-controls-two-promised-tables) at `a495f69c2e934b50818f2b03f7206b1288ef1476`. Its hidden rows include an active red row. Give away every address bit except that row's specified field. Independently uniform fillings of the prescribed fields make any fewer than $w$ positions of this field independent fair bits, even given all the granted data. This follows by deleting the corresponding columns from the full-rank address matrix whose nonzero row combinations have weight at least $w$. Hence **all** contest orientations are independent fair bits after conditioning. The full answer transcripts of crossing-edge reads are recoverable by XOR with the known rows.

## Counting correct predictions

Fix $T$ and put $D=3T$. Choose a fixed $`h\gt 2^D`$ and give away every orientation outside that size. First disallow the $B$ direct bits. For a single contest consider even a deterministic strategy using $D$ adaptive cuts to predict just the final winner.

Restrict to transitive orders and maintain a set of possible top participants, initially everyone. Its internal comparisons are unexposed. Split it by the next cut and retain a larger side, breaking ties arbitrarily. Place all discarded participants from this step immediately below the retained set in any fixed order, above previous discards. Answer crossing comparisons according to this partial order. Earlier answers remain unchanged and no internal edge of the retained set has been read. After $D$ cuts at least two possible maxima remain. Each can be realized without changing any answer. On a transitive input the winner is exactly the maximum. Thus at least one of the $`2^{E_h}`$ orientations defeats this strategy.

This is the independent-set adversary for parallel maximum specialized to bipartite comparison graphs. See [Valiant, 1975](https://doi.org/10.1137/0204030) for the processor-bounded model and [the independent-set argument on page 9](https://www.renyi.hu/~dezso/budsem/03fall/graphhandout7.pdf#page=9). Here we use a restriction on comparison patterns allowing arbitrarily many comparisons across a cut.

For independent contests and the same fixed allowance in **each**, simultaneous exact success is bounded by the product of the single-contest optima. To see this, count correct inputs on rectangular sets of possible orientations. At zero remaining rounds, the largest class of any tuple of winners has the product of the largest single-class sizes. At a deterministic first move the classes for the tuple of replies are still rectangles. Bound each continuation by induction even though it sees all the replies. Summing the products of the child bounds gives the product of their separate sums, each at most the corresponding single-contest optimum. This proves the claim for arbitrary adaptive joint strategies. Fixing all private randomness before applying the proof also bounds randomized strategies. Compare the conditional independence argument in [Drucker, v2, Lemma 3.2 and section 10](https://arxiv.org/pdf/1005.0644v2#page=12). Only a fixed per-contest allowance is used here.

Finally, for every binary tape of length $B$, simulate the prediction rule answering its direct probes from that tape, padding as necessary. This is a pure cut strategy once the granted data are fixed. Whenever the real prediction is correct, one tape succeeds. No distributional assumption on the direct observations is needed, including when they are correlated with the orientations. A union bound yields
```math
\Pr[\text{correct name}]\le
  2^B(1-2^{-E_h})^{L_h}=o(1).
```
Indeed $`L_h=\Theta_h(m)`$ for this fixed $h$. The bound holds conditional on every granted exterior and every choice of side. If one also supplies a bounded number of affine helper evaluations and their transcripts, increase $D$ by three per extra pair before choosing $h$. The same family works.

## What fails at the assigned budget

Only three active red rows at most are hidden by the experiment. Directly probing at most $3m$ address bits and using the exterior reconstructs every orientation. This eventually fits $`\lfloor w/4\rfloor`$ and determines the endpoint without any target calls. Reading whole pointers treats the redundant positions differently, while reading the complete explicit descriptions already pays linear cost. Thus bounded labels alone, even supplemented by any preassigned sublinear direct allowance in $k$, cannot establish the assigned principle from control validity and sublinear printed cost alone. This leaves the actual direct allowance and the promise-preserving question open.

## Verification

[check_contests.py](check_contests.py) compares masked and direct winners on 33,866 orientations of sizes two through six, checks 260 online cut histories through all permutations of the final retained set and tests 32 conditional laws of a toy parity field. It computes exact adaptive optima for one contest of sizes three through five and for a pair of size three, including a test with one extra adaptively placed arbitrary linear observation. At five participants two cuts suffice on 1,008 of 1,024 inputs optimally. At three participants one cut suffices on six of eight, with joint scores 36 of 64 without extra data and 56 of 64 with that linear observation.

[Cuts.lean](Cuts.lean) proves the survivor count from the halving recurrence, the two-factor summation step for arbitrary joint continuation scores and the answer-tape bound. The pinned Lean check at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The contest implementation, adversary, reduction to these counting steps, printed distribution and limiting argument are hand proofs.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_contests.py
```
