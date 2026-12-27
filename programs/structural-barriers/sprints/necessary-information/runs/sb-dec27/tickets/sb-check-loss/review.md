# CHECK of the leading report length with vanishing row loss

**Lower bound confirmed.** For every nonnegative integer allowance $`b=o(D)`$, any protocol in the question needs at least $`(2^{-3/2}-o(1))h`$ report bits. This conclusion needs no hypothesis on the pair optimum.

**Conditional upper bound confirmed.** Put $`Q=h/2+\Delta`$ for the separately optimized deterministic exact pair and singleton report length. If $`\Delta=o(h)`$ and $`(D-1)\Delta/(h(b+1))\to0`$, at most $`(2^{-3/2}+o(1))h`$ bits suffice, including control. This covers $`b=0`$ when the hypotheses hold at zero. It gives no necessity claim for the condition.

**Scope.** I inspected the [published result](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-vanishing-loss.json) and five ticket files at `1621c53f7d03e3d46887b0ad239e16658a7fff07` with `git show` and verified all six digests. My verdict concerns the two statements in `sb-check-loss`. I give a direct argument for the partition step because the [parent proof](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md) cites an earlier source outside this pin. I used no other project proof as a premise.

There are $h$ rows, $h$ batches of size $`D\to\infty`$, degree $D$ at each row and at most one batch for each distinct pair. All singletons are also requests. The supplier sees $`x\in[h]^h`$ and sends $h$ private bits before the request. The observer receives those bits and knows the request $S$ and table $`V\in\{0,1\}^h`$. The reader has only the ordered addressed tuple, $S$ and a fixed-length report. The public tape is independent of every fixed input. Evaluate all late answers with the same tape and report. The success event is at most $b$ wrong rows on a batch and none on a singleton. Its probability must be at least $`2/3`$ on every input. Repetitions count by row. Local computation and public descriptions are free.

**Prior exposure.** Before the pin I froze an adverse test and disclosed fourteen previous reviews through the three-bit restriction test. I had seen related tuple, chain, pair, restriction and table prediction arguments, program material and searches. I had no identified prior review of this precise loss statement. I tested whether correlated tuples, asymmetric choices across seeds or concentrating errors on repeated letters could beat the lower bound. I also tested whether exceptional supports could defeat the upper bound on one fixed request.

## Independent lower bound by revealing answers successively

Use base-two logarithms for information in bits. Suppose on a subsequence the report length $q$ satisfies $`q/h\le R\lt2^{-3/2}`$. Fix constants

```math
R\lt\rho\lt2^{-3/2},\qquad
3/2\lt c\lt\log_2(1/\rho),\qquad
0\lt\epsilon\lt2/3-1/c .
```

Fix a tape, a possible supplier message $m$ and a batch $S$. For this test the reader may even know $m$. Call an address tuple good if its fixed decoding rule passes on at least an $`\epsilon`$ fraction of uniform tables. Complete the rule arbitrarily on impossible tuples. I will prove that under uniform independent addresses the fraction of good tuples is at most $`2^{-cD}`$ for large $h$, uniformly in these choices. The actual addresses conditioned on $m$ need not be independent.

### Count likely paths in one report class

Partition the tables by the observer report. Choose $`\lambda\gt0`$ with $`R+2\lambda\lt\rho`$. Classes smaller than $`2^{h-q-\lambda h}`$ have total mass at most $`2^{-\lambda h}`$. For each good tuple the classes in which its conditional success is at least $`\epsilon/2`$ have total mass at least $`\epsilon/2`$ by averaging. After discarding small classes this leaves mass at least $`\epsilon/4`$ eventually.

Fix one remaining class $C$, with the uniform law. Within it the predicted vector for each tuple is fixed. If conditional success is at least $`\epsilon/2`$, some exact vector of true table answers within the allowed ball occurs with conditional probability at least

```math
p=\frac{\epsilon}{2L},\qquad
L=\sum_{j=0}^b\binom Dj,\qquad \log_2(1/p)=o(D).
```

Indeed $`L\le2^{D H_2(b/D)}`$ eventually, with $`H_2`$ binary entropy in bits. Under independent bits of bias $`b/D`$ every pattern of weight at most $b$ has mass at least $`2^{-D H_2(b/D)}`$. For $`b=0`$ the ball has size one. Some answer patterns may be impossible when addresses repeat. This can only decrease the number of available patterns.

Reveal the chosen exact answers in row order. After every prefix the remaining class $C'$ has size at least $`p|C|\ge2^{h-(R+2\lambda)h}`$ eventually, since $`D\le h`$. At a node, consider all possible next letters $`i\in[h]`$ and both bit values $a$. Use the transition weight

```math
w(i,a)=\Pr_{V\in C'}[V_i=a]
```

and restrict the class to that answer. Set the weight to zero if the child falls below the displayed size threshold. Nodes below threshold have only zero weights. A retained path's product is its exact conditional probability in $C$ by telescoping.

For $`0\lt\theta\lt1/2`$, call a column biased if one of its two probabilities **before pruning** exceeds $`1-\theta`$. Entropy subadditivity for the uniform table on $C'$ gives

```math
\#\{\text{biased columns}\}\,(1-H_2(\theta))
\le h-\log_2|C'|\le (R+2\lambda)h.
```

A biased column contributes at most one to the sum of $`K`$th powers of outgoing weights. Any other column contributes at most $`(1-\theta)^{K-1}`$. Choose $`\theta`$ sufficiently small and then a fixed positive integer $K$ sufficiently large that at **every** retained node

```math
\sum_{i,a} w(i,a)^K
\le h\left(\frac{R+2\lambda}{1-H_2(\theta)}
            +(1-\theta)^{K-1}\right)\le \rho h .
\qquad (1)
```

The root alone is insufficient. On a class consisting of the all-zero and all-one tables, one answer determines every later bit even though all initial columns are fair.

Summing path weights to power $K$ over depth $D$ gives at most $`(\rho h)^D`$ by induction. Keep one path per qualifying tuple. Each contributes at least $`p^K`$ and paths of different tuples differ in a letter. Thus the fraction qualifying in any one large class is at most $`p^{-K}\rho^D`$. Average by the original table masses of classes. Since every good tuple qualifies on mass at least $`\epsilon/4`$, the good fraction is at most

```math
(4/\epsilon)p^{-K}\rho^D\le2^{-cD}.
```

[Paths.lean](Paths.lean) proves the moment induction and the count with an injection from qualifying tuples. The tree may change the transition law at every prefix.

### Charge all overlapping batches

For independent uniform letters $X$, fix the tape and let $`G_m(X)`$ count batches good for message $m$. For each batch use the local factor $`f_S=2^{c[\text{good for }m]}`$. Then $`\mathbb E f_S^D\le2`$. Generalized Hölder gives

```math
\mathbb E\,2^{cG_m(X)}
=\mathbb E\prod_S f_S
\le\prod_S(\mathbb E f_S^D)^{1/D}\le2^{h/D}.
```

Here one can integrate one independent letter at a time. Exactly $D$ batch factors use it, so ordinary Hölder replaces each with its conditional $`D`$-norm in that letter. Iteration integrates the $`D`$th powers over each whole batch. This counts the batch requests only.

Allow the supplier to choose the most favorable message for each word. Bounding its exponential by the sum over at most $`2^h`$ messages and using Jensen gives $`c\,\mathbb E G_{m(X)}(X)\le h+h/D`$. Average success on independent uniform words, tables and batches is consequently at most

```math
\epsilon+(1+1/D)/c\lt2/3
```

eventually, uniformly in the tape. Averaging over the tape now contradicts the fixed-input guarantee. The exponential bound is what prevents selective allocation of the supplier's budget from improving the constant.

## Independent derivation of small groups from the pair code

### From optimal cells to nearly independent draws

Use the optimal exact deterministic pair code only in this part of the proof. Let $X$ be a uniform word and $M$ its message. For each nonempty cell and row $u$, let $`A_u`$ be the support of its letter in this cell. Then

```math
|A_u|\le Q,\qquad |A_u\cup A_v|\le Q
\quad\text{if }u,v\text{ occur together}.
\qquad (2)
```

For a fixed message and pair, two tables differing anywhere on that union must have different reports. Choose a word in the cell witnessing the differing letter at one endpoint. Both tables then have the very same reader tuple and must give different answers there. Vary all bits on the union. The singleton argument is identical. This does not require all pairs of supported letters to coexist.

Using natural logarithms in this subsection, $`H(X\mid M)\ge h\ln(h/2)`$ since the message has at most $h$ bits. Also $`H(X\mid M)\le\sum_u\mathbb E\ln|A_u|`$. Concavity gives average support size at least $`h/2`$, so $`\Delta\ge0`$. Write

```math
\delta=\Delta/h,\qquad d_u=\mathbb E(Q-|A_u|)/h,\qquad
\sum_u d_u\le h\delta .
```

Pad every support by a fixed rule to a set $`P_u`$ of size $Q$. Conditional on $M$, let $Y$ have independent uniform letters on these sets. The average relative entropy of the true conditional law from this product law is

```math
h\ln Q-H(X\mid M)\le h\ln(1+2\delta)\le2h\delta.
```

Couple the two words so their expected Hamming distance is at most $`h\sqrt\delta`$. To do so, given the cell, expose the true word in order, coupling each next conditional law with the corresponding uniform padded letter by matching their common mass. The second marginal is fixed even given both pasts, so the padded letters remain independent. The mismatch probability is total variation. Its square is at most half the relative entropy in nats. For this last inequality merge the alphabet into the event realizing total variation and its complement by log-sum. Binary relative entropy as a function of its first parameter has second derivative at least four and minimum zero at the second parameter. The chain rule and Cauchy-Schwarz now give the stated cost.

One public split uses an **auxiliary** uniform word, its pair message and a fresh uniform letter. Split every current group according to membership of that letter in the corresponding $`P_u`$. This uses no information about the actual input. For a co-occurring pair, $`|P_u\cup P_v|\le Q+(Q-|A_u|)+(Q-|A_v|)`$ by (2). Its split probability is therefore at most $`2(d_u+d_v)`$.

### Why a large group must split

For any fixed group of $s$ rows put

```math
J(n,s)=n(1-(1-1/n)^s)=\sum_{j=0}^{s-1}(1-1/n)^j .
```

The true letters in the group occupy $`J(h,s)`$ distinct positions in expectation. The coupling shows that the padded draws occupy at least $`J(h,s)-h\sqrt\delta`$ in expectation.

Condition on the cell and choose one pivot $v$ in the group. Inside $`P_v`$, each letter is occupied with probability at most $`1-(1-1/Q)^s`$ by independence. Outside, count all draws landing outside, even if they repeat. Averaging the bound over pivots gives a conditional expected occupancy at most

```math
J(Q,s)+\frac{1}{sQ}\sum_{v,u}|P_u\setminus P_v|.
```

The expected number of ordered pairs separated by a split is twice the expected sum of these directed differences divided by $h$. Hence the expected number separated inside this fixed group is at least

```math
\frac{2sQ}{h}\left(J(h,s)-J(Q,s)-h\sqrt{\delta}\right).
\qquad (3)
```

For large $h$, $`1/Q-1/h\ge1/(2h)`$ and $`(1-1/Q)^h\ge1/16`$ since $`Q/h\to1/2`$. The difference of the $`j`$th powers in $J$ is at least $`j/(32h)`$ by factoring it, for $`0\le j\lt s\le h`$. Thus $`J(h,s)-J(Q,s)\ge s(s-1)/(64h)`$. [Cuts.lean](Cuts.lean) verifies the pivot inequality, the power-sum estimate and the summation of potential drops.

### Choose parameters and bound bad outcomes

Write

```math
a=\frac{D-1}{b+1},\qquad
t=((1+a)\delta+1/h)^{1/16},\qquad
L=\lceil t^{-4}\rceil.
```

We have $`t\to0`$, $`t\ge h^{-1/16}`$ and $`\sqrt\delta\le t^8`$. Fix as exceptional the rows with $`d_u\gt t^8/(1+a)`$. Their number $z$ satisfies $`z/h\le(1+a)\delta/t^8\le t^8`$. For ordinary co-occurring rows a single split separates them with probability at most $`4t^8/(1+a)`$.

Start the ordinary rows in one group. Make $L$ independent global splits. If some group before a step has $`s\gt th`$ rows, select such a group by a fixed rule. Conditional on all prior choices, the next split is fresh. By (3) the expected number of newly separated ordered pairs is at least $`s^3/(256h)\ge t^3 h^2/256`$ eventually. Indeed $`s-1\ge s/2`$ and $`ht^8=o(s^2/h)`$ uniformly in this range.

The number of ordered pairs still together starts at most $`h^2`$ and never increases. If the final partition has an oversized group, every earlier partition did too. Summing the expected decreases bounds the probability of any final oversized group by $`256/(Lt^3)\le256t`$. On that event use a fixed dummy protocol of the same lengths.

Now fix a request with at least one ordinary row, and choose its first ordinary row in public order as pivot. For a batch the expected count of ordinary requested rows outside its final group is at most $`4Lt^8(D-1)/(1+a)`$. Markov at the **integer** threshold $`b+1`$ makes the probability of too many at most $`4Lt^8=O(t^4)`$. This estimate is unconditional on group sizes. For a singleton this failure probability is zero. We have not assumed that the different splits within one step, or the mistakes at different rows, are independent.

## A fixed budget by balancing groups into bins

Use base-two logarithms again for bit lengths. On partitions with no oversized group, take $`g=\lfloor t^{-1/2}\rfloor`$ bins. Assign each group intact to a currently least loaded bin, in a fixed order with public tie breaks. The last assignment to each bin started at load at most $`h/g`$. Thus every bin has size at most

```math
B=\lceil h/g+th\rceil=o(h).
```

Choose a uniform set of $`r=\lceil(2/3+\sqrt t)g\rceil`$ active bins. Each is active with probability $`r/g`$ and the number of active rows is at most $`T=rB`$ on **every** draw. Here $`g\to\infty`$, $`g\le h^{1/32}`$, $`gt\to0`$ and $`T/h\to2/3`$. All of these choices precede the request.

### Private names

Spend $`e=\lceil\log_2\binom hz\rceil`$ bits naming a set of exactly $z$ letters containing the exceptional letters. Pad this set deterministically if letters repeat. This costs $`o(h)`$ by the binary entropy bound, including zero bits for an empty exception set. Define

```math
w=1+\lceil\log_2(1+h\ln h)\rceil,\qquad
\beta=\frac{h-e-gw}{T},\qquad p=2^{-\beta},\qquad
\ell=\lceil ph\rceil+B.
```

For large $h$, $`\beta\to3/2`$, $`p\to2^{-3/2}`$ and $`\ell\le h`$. For a bin with $s$ rows, a uniform $`\ell`$-subset contains all $d$ distinct addressed letters with probability

```math
\prod_{j=0}^{d-1}\frac{\ell-j}{h-j}\ge p^d\ge p^s
```

since $`d\le s\le B`$. With $`2^{\lceil\beta s+\log_2(1+h\ln h)\rceil}`$ independent lists, the probability of missing at least one of the $`h^s`$ bin words is at most $`h^s\exp(-1-h\ln h)\lt1`$. Fix a successful collection for each size in advance. Each active bin needs at most $`\beta s+w`$ bits for its list name. The total length is at most $`e+\beta T+gw=h`$. The bin order, field lengths and padding are public given the tape. The observer can recover all selected lists. The supplier learns neither the request nor the table.

### One report with no private side information at the reader

Keep the exceptional set and, when there is an ordinary pivot with active bin, the list of that bin. Their union has at most $`K=z+\ell`$ positions. Fix a public family of binary tables extending every assignment on at most $K$ positions. Such a family has names of length

```math
q=K+\lceil\log_2(1+h\ln3)\rceil.
```

Indeed $`2^q`$ independent fair tables miss any one partial assignment with probability at most $`\exp(-2^{q-K})`$. There are at most $`3^h`$ assignments, counting unspecified positions as a third option. The observer sends only the name of a table agreeing with $V$ on the union. The reader looks up the addressed letters there. Even repetitions across exceptional and ordinary rows require no control field.

If the pivot is active, all exceptional rows and the entire pivot group are right. Thus for a request with ordinary rows the probability of failing the joint guarantee is at most

```math
256t+4Lt^8+1-r/g\le1/3-\sqrt t+O(t)\lt1/3
```

eventually. For singletons omit the middle term. For an entirely exceptional request only the oversized-partition event can matter. The proof works for each fixed word, table and request, including any concentration of repeated letters. For finite fair coins one can approximate the finite public law to total variation below $`\sqrt t/4`$ by rounding to a sufficiently fine dyadic grid. The slack absorbs the loss. This proves the claimed upper bound since $`q/h\to2^{-3/2}`$.

## Checks of the pinned argument

I separately checked the relevant deductions in the [pinned proof](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md) and [result note](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/result.md).

* The parent selects cyclic starts by block beginnings. Extending the sampled interval by the largest block size minus one covers every selected block, including at wraparound. The exceptional list, active lists and common table names fit the two separate budgets. In particular the last name only has to agree on the protected indices. The reader never needs the supplier message.
* The pivot argument uses the probability of more than $b$ separated rows, followed by an activation probability conditional on the partition. It handles a batch consisting entirely of exceptions directly. It does not multiply marginal success probabilities of different rows.
* The adjustable partition estimate in the parent is imported. Given that estimate, its parameter choice is consistent. Each row has $`D(D-1)`$ distinct neighbors, so $`D(1+\ln h)/h=o(1)`$. The additional logarithmic term in the parent's $`\tau`$ is harmless, including at $`b=0`$. Its split loss divided by $`b+1`$ is the small parameter in its equation (8). The occupancy proof above establishes the partition control needed for the leading rate without invoking that import or verifying its particular constants.
* In the converse, drawing several tables inside the same report class keeps all predicted answers identical across draws for a fixed tuple. A nonconstant column costs at least one error **per row** referring to it over those draws. With a fixed number of draws, the total allowance remains $`o(D)`$. The exponentially small exceptional class term is negligible at the chosen exponent below two because $`D\le h`$. Weighting by class mass before applying convexity and conditioning the entropy argument on the supplier message both preserve the required quantifiers.

I found no failed implication in either requested direction. I did not assess the separate finite allowance constants, the other cited constructions or their transition regimes.

## Reproduction and limits

The pinned [Python tests](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/check.py) and [strict Lean driver](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/replay.sh) passed on extracted files at the pin. I reproduced 25,902 cyclic cases, 8,787 multiset cases, 663,552 common-report tests and 97,200 sampled protocol cases with minimum success $`272/405`$. The nine declarations checked in [VanishingLoss.lean](https://github.com/amcnamara/research-complexity/blob/1621c53f7d03e3d46887b0ad239e16658a7fff07/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/VanishingLoss.lean) include the joint success estimate and the charge for nonconstant columns. Both pinned Markdown files passed math preflight.

Run the independent controls from the repository root.

```sh
set -e
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-loss
python3 -B "$here/paths.py"
python3 -B "$here/masks.py"
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for unit in Paths Cuts
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/$unit.lean"
done
```

[paths.py](paths.py) checks all 255 nonempty classes of three-bit tables and 171 distinct nonempty classes of four-bit tables defined by up to two parity observations. Across 298,566 tuple cases it recomputes the exact optimal pass mass, allows repeated letters and compares the resulting counts to the path moment. In 1,673 class and threshold cases, replacing the maximum over prefix classes with just the root estimate underestimates the moment. The overlapping-pair control uses all private messages on a triangle and lets each word choose its best one.

[masks.py](masks.py) checks 3,569 multisets of padded supports, 11,172 legal padded pairs and 18,943 load and activation counts. It also uses three disjoint Fano planes on 21 rows. Row zero is exceptional. Activate two of three bins. First keep each ordinary part of a plane together. Then rotate the last row of each plane to the next bin. In the second layout at most one ordinary row in any line lies outside its pivot bin. A name for one exception letter and two list indices uses at most 21 private bits. Each list omits a disjoint pair of positions. The observer extends on the protected union to even parity, and the reader gets a 20-bit name. Across all requests and activations for four words and three tables, 3,024 cases in total, the minimum success was $`2/3`$ for each layout at its respective batch allowance zero or one. These finite checks exercise the mechanism only.

Strict Lean 4.19.0 passed with the pinned Mathlib build. All printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`. The independent formal checks cover the indicated counting and occupancy inequalities. Entropy, probabilistic coupling, the implementation of the lists, integration over overlaps and the limiting estimates are hand arguments.

## Attribution and decision

The project, history and public searches covered subset recovery, vanishing distortion, conditional entropy and covering arrays. I also searched the academic graph and checked primary statements. The following comparisons place the argument in context.

* [Wullschleger, v2, Corollary 2](https://arxiv.org/pdf/1012.2291v2#page=3) gives exponentially small exact success for a random subset when storage is below full length by a fixed fraction. Here the supplier can bias the tuple, and equal addresses may be requested several times. The passage from uniform tuples to actual messages matters.
* [Pelekis, Ramon and Wang, v1, Theorem 2.1](https://arxiv.org/pdf/1511.07204v1#page=3) state Finner's inequality for hypergraph-correlated variables. Equal edge weights $`1/D`$ give the product estimate used here. The parent's conditional entropy estimate instead follows by applying [Madiman and Tetali, v2, Proposition I](https://arxiv.org/pdf/0901.0044v2#page=1) at each fixed message with regular degrees.
* The padded-mask comparison uses the product-measure coupling behind [Marton's inequality, Duchi, Corollary 7.2.5](https://web.stanford.edu/class/ee377/lecture-notes.pdf#page=172). The application here converts a bound on relative entropy into a lower bound on separations inside any fixed large group.
* [Sarkar et al., v1, page 1](https://arxiv.org/pdf/1605.02131v1#page=1) define the covering arrays used by the final reader. Full coverage is needed on every possible protected set. The covering estimate and the private list budget were derived separately above.

The local and DOI vectors were stale. The offline discovery graph reported S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref links and arXiv release 316 through 25 December 2026. Searches in both directions under preprint and publication identifiers returned respectively one citation and zero references in S2AG for the random subset paper, nine and zero for covering arrays, and 31 and zero for subset entropy. The random subset identifier also had two incoming and three outgoing Crossref links. The Finner and Pelekis et al. searches did not resolve S2AG endpoints. These partial records do not settle priority.

**Decision.** Accept both statements under the reuse obligation. A smaller sufficient allowance outside the stated condition remains a separate question. There is no consequence here for unrestricted computation.
