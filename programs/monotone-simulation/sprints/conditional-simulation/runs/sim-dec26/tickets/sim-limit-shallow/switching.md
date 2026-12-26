# Few relevant edges after restricting a shallow guard

We need a quantitative version of **Beame's clique switching lemma**. See [Chen and Flum, Section 4.1, Lemmas 4.4–4.5](https://arxiv.org/pdf/1606.08014#page=14) for the lemma and the level-by-level reduction. Their Lemma 4.4 already suffices with the parameters below. We give a self-contained encoding with loose constants to specify the failure probability and the remaining support used here. No originality is claimed for switching.

A restriction on $B$ vertices leaves a uniform set of $l$ vertices live. Only the edges with **both** ends live remain unset. Every other edge is fixed independently to a Bernoulli bit of parameter $`p\in[1/8,1/4]`$. The live set is part of the restriction, even for zero or one live vertex. A decision tree has vertex depth at most $s$ if on each root-to-leaf path the queried edges involve at most $s$ vertices in total. This is a path condition.

## A finite estimate

Let $`2\le s`$, $`1\le l\le B/2`$ be integers. For a DNF with signed terms each involving at most $s$ vertices, there is a decision tree for the restricted function of vertex depth at most $s$ except with probability at most

```math
2^{16s^2}(2l/B)^s . \qquad (5)
```

The same holds for a CNF by complementing. There is no bound on the number of terms.

Remove contradictory terms and repeated literals. Fix orders of terms, literals and vertices. Consider the first term not already falsified. If none exists, stop with zero. If it is satisfied, stop with one. Otherwise query **all** its unset variables in order, even on branches where it has just become false, and iterate. Consider a restriction with some path reaching at least $s$ distinct queried vertices. Choose a deterministic such path and stop after the first whole block of queries attaining that threshold. The union $W$ of queried endpoints has size $`s\le r\le 2s`$. There are fewer than $`2s^2`$ queries, all distinct.

**Encoding.** Remove $W$ from the live set. Among newly exposed edges, fix each queried edge to satisfy its literal in the block where queried. Complete the other newly exposed edges with independent Bernoulli bits at the same parameter $p$. Record the following code.

1. The number of blocks in unary.
2. In each block the positions, in the ordered vertex list of its term, of the previously unrecorded endpoints queried in that block. Use a continuation bit per position and a stop bit per block, with $`\lceil\log_2 s\rceil`$ bits for the position.
3. The chosen path answers in query order.

The first cost is at most $`2s^2+1`$, the second at most $`2s(1+\lceil\log_2 s\rceil)+2s^2\le4s^2`$, and the third at most $`2s^2`$. There are at most $`2^{9s^2}`$ codes, including variable lengths.

**Decoding.** In the smaller restriction find the first fully satisfied term. At each step use the path answers restored so far. Earlier terms were falsified by an old fixed bit or a query from an earlier block. The intended term is fully satisfied because its remaining unset variables were all queried in that block and were set to satisfy it. Arbitrary completions therefore introduce no ambiguity. Read the new vertex positions and adjoin them to the accumulated endpoint set. The block queries are exactly the term edges internal to that set which have not already been queried. Indeed all those endpoints were originally live, and every new query has both its endpoints recorded by this step. This also works if there are no new endpoints in a block. Restore the corresponding path answers and proceed. Finally add $W$ back to the smaller live set and forget every bit internal to the recovered live set. This recovers the original restriction.

**Counting.** Fix $r$. Suppose an original restriction has probability $a$. Sum the probabilities of its distinct completed images under the uniform $`(l-r)`$-vertex restriction measure. The sum is at least

```math
a\frac{\binom Bl}{\binom B{l-r}}\cdot 8^{-2s^2}.
```

Only the forced query values cost extra probability. The probabilities of the other completions sum to one. For a fixed code two sources have disjoint images by decoding. Thus the total source probability is at most $`2^{9s^2+6s^2}\binom B{l-r}/\binom Bl`$. The ratio is at most $`(2l/B)^r`$. Sum over the possible $r$ using $`s+1\le2^{s^2}`$ to obtain (5). This counts a superset of the restrictions requiring depth greater than $s$.

## Iteration and the support bound

Write $V$ for the ambient number of vertices and start at $`B=\lfloor V/4\rfloor`$. For a fixed $`A\ge1`$ consider a circuit with at most $`V^{A+6}`$ gates of unbounded fan-in and depth at most $h$, where

```math
1\le h\le\frac{\sqrt{\ln V}}{1000(A+16)} .
```

This includes every fixed depth eventually. This auxiliary circuit may use signed inputs. For application to the NOT wire the **function** is increasing. Depth here is measured before binary expansion. Define

```math
s=\lceil32(A+16)h\rceil,\qquad B_i=\lfloor B V^{-i/(8h)}\rfloor,\qquad U=B_h .
```

At each stage $i$ choose a uniform $`B_i`$-subset of the last live set and assign only the newly exposed edges, using fresh independent bits at parameter $p$. The composite restriction has exactly the one-step law at $U$.

Suppose all gates of height below $i$ have attained decision trees of vertex depth at most $s$. Leaves already have this property since an input touches two vertices. Each child has a DNF of width at most $s$ in vertices by listing its one paths and a CNF of the same width by excluding its zero paths. Thus an OR of those children has such a DNF by joining the lists. For an AND use their CNFs. Apply (5) conditionally to each gate of height $i$. Further restrictions of earlier trees cannot increase their depth. No independence among gate failures is required.

For large $V$, $`2B_i/B_{i-1}\le4V^{-1/(8h)}`$. Also $`s\le33(A+16)h`$, so $`s^2\le(\ln V)/100`$ and $`(16s\ln2+\ln4)h\le(\ln V)/16`$. Hence each conditional failure probability is at most

```math
2^{16s^2}4^s V^{-s/(8h)}
\le V^{-s/(16h)}\le V^{-2(A+16)}.
```

A union bound over all gates costs at most $`V^{-A-26}`$. When successful, every path in the output tree queries at most $`\binom s2`$ distinct edges, with repeated queries elided. Counting **all** internal nodes, the output has at most

```math
K=2^{\binom s2}\le V^{1/100} \qquad (6)
```

relevant edges. Decision trees here only prove a property of a restricted function. They confer no free gates on a circuit that later uses that function.

For a distribution of circuits with mean number of gates at most $`V^A`$, the mass above the size cutoff is at most $`V^{-6}`$. Thus for every fixed $p$ and such an independent draw, the probability of exceeding (6) is at most $`2V^{-6}`$. This conclusion charges even huge draws by their probability and still requires accounting for their actual gate cost when composing the law.

## Checks

[Switching.lean](Switching.lean) verifies recovery of a query block given its new endpoints, and the finite weighted counting step for a decoder with random completions. Printed axioms are within propext, Classical.choice and Quot.sound under the [pinned environment](tribes.md#checks). [switching.py](switching.py) replays 119 bad paths and all 1,848 completions in two five-vertex tests. Seeded signed DNFs on nine vertices exercise another 2,944 bad paths, 5,888 completions and up to four blocks. The reconstruction argument, code length, probability estimates and circuit induction are hand proofs.
