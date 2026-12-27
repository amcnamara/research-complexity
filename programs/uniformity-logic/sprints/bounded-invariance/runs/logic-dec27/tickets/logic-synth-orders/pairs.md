# A fixed sentence for exact counts

**Consequence for SYMMETRY.** With **both** order comparisons and both genuine successors, there is a single ordinary two-name sentence, with no additional predicates, for which the following pure counts are complete for $`\#\mathrm P_1`$. Here $`\#\mathrm P_1`$ counts accepting computations of polynomial-time nondeterministic machines on positive unary inputs. Use the natural first order on $`[N]`$.

| Count as a function of unary $N$ | Reduction |
|---|---|
| True choices of order two | Parsimonious polynomial-time tally |
| True choices becoming false upon exchanging the **first two ranks** of order two | Same parsimonious reduction |
| Arbitrary ordered pairs of choices giving different bits on that fixed input | One count and polynomial-time arithmetic |
| Same ordered pairs, also ranging over all labelled first orders | One count and polynomial-time arithmetic |

In row two count zero when $N=1$. That row specifies one particular adjacent exchange. It does not sum over possible locations. Rows three and four require an even output and cannot realize every tally count parsimoniously. These are exact-size claims. No lower bound on the cost of inclusive decision follows.

## Producing one fixed description

The underlying universal tally count is classical. Compare [Kuang et al., Lemma 2.2](https://arxiv.org/pdf/2508.11515v1#page=6) and [Kuželka, v1, Theorem 1(ii)](https://arxiv.org/pdf/2609.32959v1#page=2), which works even with a single tape and a stronger time bound. Here polynomial overhead suffices. To specify the multiplicities and avoid relying on a time-preserving change of machine model, use the following direct padding.

Index pairs of a machine and a positive integer $d$ by numbers $e$, for example by the binary string after the leading one in $`e+1`$, using an effective self-delimiting table encoding with polynomial parsing. Every tally counting machine has an index with time bounded by $`(m+2)^d`$ on all branches at each positive input length $m$. Use the unary length

```math
j=2^e\big(2(m+2)^d+1\big).
```

For fixed $e$ this is polynomial in $m$, including writing the output. A single unary-input interpreter recovers $e$ by counting factors of two and checks the displayed form for a positive $m$. Reject invalid indices. One may search $`1\le m\le j`$ with powered values capped at $`j+1`$ by repeated squaring. The root is unique. Simulate the indicated machine on $`1^m`$ for at most $j$ simulated steps with deterministic bookkeeping. Store configurations explicitly. There are at most $j$ steps on regions of length $`O(j)`$ per tape, with a description of length bounded by $`O(\log(j+2))`$. Use an explicit listing of tapes and instructions. The interpreter has a fixed polynomial clock. For transition choices, guess a fixed-width index into the decoded table, reject unused indices and inapplicable steps, and perform the chosen step deterministically. Test halts before guessing. Exactly one successful branch represents each accepting path, including duplicate indexed instructions.

Apply the blank timer in [the trace proof](trace.md#uniform-inspection-for-arbitrary-descriptions) to this interpreter. Use a fresh, fixed exponent chosen from the interpreter's clock. Before the timed phase a finite guess of $j$ has one realization. An earlier success waits deterministically until $`T(j)`$. The timer is strictly increasing, so no other guessed length contributes there. Now use the **one** resulting blank machine $M$ in the [history bijection](trace.md). The composite length $`N=P_M(T(j))`$ is computable in polynomial time on unary $m$ per source machine. At that length the true count is the original tally count. Every true order loses truth at the prescribed swap.

## Recovering the count from pairs

Write $`w=N!`$ and let $a$ be the number of true second orders. The [first-pair requirement](blocks.md#the-sentence) gives $`a\le (N-2)!`$ whenever a true order exists. In fact sizes with any truth have at least two entire blocks. Thus $`2a\le w`$ for every $N$. One fixed first order yields the pair count $`C=2a(w-a)`$, and varying it over labelled first orders yields $`wC`$. Divide first if necessary.

For $`0\le a\lt b\le w/2`$ the increase from $a$ to $b$ is $`2(b-a)(w-a-b)\gt0`$. Recover $a$ by binary search on $`[0,\lfloor w/2\rfloor]`$. All arithmetic uses $`O(N\log(N+1))`$ bits and only polynomially many operations. Without the half-size bound the two values $a$ and $`w-a`$ give the same answer. [Inverse.lean](Inverse.lean) checks strict increase and uniqueness on this interval with natural subtraction. From the repository root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/Inverse.lean")
```

Both declarations use `propext` and `Quot.sound`. The computation and syntax transfers are hand proofs. For membership in the counting class, guess each ordered list by a unique sequence of fixed-width ranks, rejecting repetitions and out-of-range codes. Compute successors deterministically and evaluate the fixed sentence. Guess one list or the requisite ordered tuple as appropriate. No guess of an ordering of auxiliary witnesses is needed.

## Scope of the comparison

[Kuang et al., Theorem 3.5](https://arxiv.org/pdf/2508.11515v1#page=13) and [Tóth et al., Theorem 3](https://arxiv.org/pdf/2608.10877v1#page=31) already give hardness for weighted model counting in a two-order setting. Their reductions use further predicates and a counting reduction. Our target supplies both successors as primitives and counts just choices of the orders without weights. Their statement does not give a parsimonious bijection on that pure signature. Conversely our argument does not remove successor access. The recovery from an arbitrary pair count uses the special forced prefix and is independent of the [neighbor test](counts.md#two-routes-from-single-evaluations).
