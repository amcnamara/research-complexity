# A common word in every history tuple

SYNTH · [Numerical obstruction](moments.md) · [Graph normalization](coefficient.md) · [Tuple lemmas](Calibration.lean)

**Transfer.** A fixed blank machine can place one word moment at each scheduled time. Under [CLOCK mass](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md), two such fixed machines give identical labelled middle coefficients at **every** graph size yet encode different numbers of distinct words at the same scheduled size. The projection is onto the word guessed inside a history. This limits what a stream of exact counts determines when used alone.

## Counting the right objects

Fix a polynomial-time nondeterministic data machine with indexed choices and a common polynomial deadline on length $r$. Take an explicit polynomial-time computable deadline or clock the machine itself to the bound. Use the single forced accepting halt convention. Write $`\mathcal H_w`$ for its finite set of accepting paths and $`H(w)=|\mathcal H_w|`$. Let $`k=k(r)`$ be polynomially bounded and computable in polynomial time from unary $r$. The objects for order $`0\le j\le k`$ are

```math
\coprod_{w\in\{0,1\}^r} \mathcal H_w^{\,j},\qquad
\text{of size}\quad M_j=\sum_{|w|=r}H(w)^j .
```

[Calibration.tuples and project](Calibration.lean) check the cardinality and the positive-order projection. An empty tuple exists once for **every** word even if there are no paths. For $j\ge1$ a word occurs exactly if it has at least one path, since one may repeat a path. Using distinct paths only would give falling factorials. Guessing a fresh word on each repetition would give $`M_1^j`$, a different number in general.

Use the unary index

```math
i=1+\frac{(r+j)(r+j+1)}{2}+j .
```

Consecutive diagonals $r+j$ tile the positive integers without overlaps. Invert by scanning triangular numbers. Reject $j\gt k(r)$. Guess the $r$ bits once including leading zeros, keep that word, and simulate $j$ ordered independent runs from it. Reject on any failure. Copying, resetting tapes, checking deadlines and making the final stop are deterministic. There is exactly one accepting computation per displayed object. This takes polynomial time in $i+1$ on every branch, with the cost of computing $k$ included. It realizes this schedule of power sums in $`\#\mathrm P_1`$.

In particular the first power need not be cheap to supply. For any unary path-count function in $`\#\mathrm P_1`$ let the data machine simulate it on $`0^r`$ only and reject every other word. Then $M_1$ is the original function at $r$. This comparison allows unrestricted polynomial-time branching. It does not impose the polynomial ambiguity cap of the witness pair.

## Two fixed sentences with the same entire middle coefficient sequence

Use the superlinear pair of [integer histograms](moments.md#a-smaller-integer-divisor) and its order $k$, taking $k=0$ whenever the fallback rule is used. Turn the preceding tally test into a blank machine by guessing $i$ and running the [joint timer](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger). Choose constants $C,p\ge1$ covering both tests by $`C(i+2)^p`$ transitions, including tape setup and conversion. With $d=p+C$ this fits strictly within $`(i+2)^d`$. Hold acceptance by deterministic waiting and allow only the final timed stop. Each $i$ has exactly one guessing prefix and the times

```math
t=T(i)=2i+3+(i+2)^d
```

are strictly increasing. Invalid orders and all unscheduled times give zero accepting paths. The time, side and graph size for each scheduled order are polynomial in $r+1$. This concerns the two new machines and the scheduled orders. The universal machine with arbitrary input descriptions can have other accepting times and answer other questions.

Both machines use **one common transition table with two possible initial states**. A stored flag chooses which histogram to use. Both initial states and all unreachable instructions are included in both compilations. A convention reserving initial state zero can use a permutation of state names. The table size, field cardinalities, alphabet numbering up to this renaming, timer, number of tapes and resulting scale $c$ are the same. Only the prescribed start changes. There is no information about the order hidden in the sentence.

Apply the original one-isolate compiler separately, with no reference branch. At $`s=T(i)+1`$, $`n=2cs^2`$ and a valid order,

```math
C_+(n)=n!\,A_s M_j^+(r)=n!\,A_s M_j^-(r)=C_-(n).
```

The first and last equalities assume the indexed mass identity, including rigidity and the full product alphabet. The middle equality is integer moment matching. Every other size has zero coefficient on both sides. One could also add the same reference construction to each side. That would supply equal positive reference coefficients at the extra sizes.

At a scheduled **positive** order recover the guessed word as a mathematical projection of a balanced graph. The corner fixes coordinates, the indexed tags fix the joint history, and the $r$ recorded guesses specify the word. Every tuple has at least one such graph because $A_s$ is positive. Relabelling and changing digit fields preserve the projection. Hence the two sizes of the projected word sets differ by $`2^{r-2}`$ for every sufficiently large $r$ at every $`1\le j\le k(r)`$. This is a difference in numbers of distinct words, with the same $`2^r`$ available. Sampling a graph uniformly would weight words by the sizes of their fibers.

This construction shows why equality of a **single number per size**, even across the full middle coefficient sequence, need not imply equality of the projected counts. It gives no identity for other coefficients or for the sets of balanced graphs. Both positivity languages in this pair coincide. The two sentences can be distinguished by looking at their start tests. A computation with access to the description, or a computation free to choose other graph queries, need not factor through these numbers.

## Obtaining a whole polynomial list from two calibrated evaluations

For *any* such fixed polynomial-time data machine choose a polynomial integer bound $p(r)\ge1$ with $`H(w)\le 2^{p(r)}`$ from the time bound and constant maximum branching. Put $`U=r+1+kp(r)`$, so $`0\le M_j\lt 2^U`$. On unary $r$ guess $j$ once in $`\lceil\log_2(k+1)\rceil`$ bits, rejecting excess codes. For $k=0$ use no choice. Perform the common-word test at this order, with $jU$ extra freely chosen bits on each successful path before one final accept. The tally path count is

```math
F(r)=\sum_{j=0}^k 2^{jU} M_j .
```

This is in $`\#\mathrm P_1`$ since even $kU$ is polynomial in $r+1$. Each digit fits without a carry and $F$ takes at most $`(k+1)U`$ bits. The [single augmented universal sentence](coefficient.md#one-fixed-complete-coefficient) therefore recovers the whole list at **two** nonadaptive unary sizes under the stated compiler and path assumptions. These queries use the description of the tally computation. They are different from the scheduled pair construction above. Charge both exact evaluations, both unary requests, both answers, the division and the reading of every digit. The work outside the evaluations is polynomial in $r+1$. In particular if a polynomial ambiguity bound $D(r)$ is known and polynomial-time computable, set $k=D$ and [interpolate](moments.md#recovery-and-cost-given-the-numbers) to recover the exact support census at that cost.

For an unrestricted NP census the ambiguity may be exponential. The polynomial-list argument gives no such general reduction of support to tuple counting. [Goldsmith, Ogihara and Rothe, Theorems 3.4 and 3.5](https://arxiv.org/pdf/cs/9809002v1#page=9) distinguish path counting from counting distinct outputs on unary inputs. Merely projecting to a word can identify many paths. Likewise in [COUNT](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/coefficient.md) the population consists of graphs, with local singleton votes. Its moment inversion does not supply a collection of synchronized history counts. For existing CLOCK queries at different sides the factors $`n!A_s`$ vary. One would have to obtain the normalized per-word data, or compile a joint test as here. The obstruction and the reduction concern exact numerical information. An unrestricted decision lower bound would require a separate necessary step.
