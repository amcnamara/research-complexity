# One fresh bit at each length

**Claim, conditional on failure of uniform separation at fixed $K$.** There is a restriction of the *same endpoint promise*, with exactly one red and one blue description at each represented length, on which one advice bit per length suffices but uniform polynomial time fails. Both restricted sides are decidable in deterministic time $`2^{O_K(N)}`$. On one sequence of its members every deterministic polynomial-time reader without advice has asymptotic accuracy $1/2$, even given the entire labelled past. For every fixed positive $t$ and every such reader augmented with $t-1$ shared advice bits there are infinitely many starts where **no tape** predicts all $t$ consecutive terms correctly.

The converse follows by restriction. This locates the difference between the uniform and advice tests **inside promised inputs**, without deciding which alternative holds for the full problem. The restriction need not be efficiently recognizable or efficiently generated.

## Format and two public examples

For $`m\ge\max(2,K)`$ use a header $`1^m0`$, then the $m$ successor and $m$ predecessor tables in order. Each uses $K$ distinct one-based coordinate names of $`\lceil\log_2(m+1)\rceil`$ bits each, then $`2^K`$ truth bits in lexicographic order. Thus

```math
N=m+1+2m\big(K\lceil\log_2(m+1)\rceil+2^K\big).
```

This is strictly increasing in $m$. To change from variable arities, pad by unused arguments, expanding each table to ignore them. Repeated names can first be identified. Both translations have polynomial cost for fixed $K$, preserve the two maps and can reject bad syntax. The omitted widths have finitely many inputs. Thus full uniform solvability is unchanged. Advice is analysed in this fixed format.

At each width fix two canonical prints, called anchors. In both, $P$ is constantly zero. Take $S$ constantly $`0^{m-1}1`$ for blue and constantly $`10^{m-1}`$ for red, with the same first $K$ names in every slot. In each graph the only mutual edge goes from zero to that constant. The prints are recognizable and their answers known in polynomial time. Excluding both templates at every width preserves failure of separation, since one could answer the exceptions directly.

## Choosing a single stream

Write $`(x_i,b_i)`$ for the chosen non-anchor and its true forced bit, with $`i=1,2,\ldots`$. Require $`N_i=|x_i|\ge(i+2)^3`$ and $`N_{i+1}\ge 2^{N_i+1}`$. Every round specifies a total polynomial-time vote on the candidate description, with all earlier history frozen. Some legal non-anchor beyond the requested minimum must disagree with that vote. Otherwise the vote with the two anchor rules and a finite patch would separate. Always take the first such disagreement in increasing length and then lexicographic order. This selection is a definition using finite tests of promise and colour. It does not give the voter those tests.

Enumerate deterministic programs with positive unary exponents by code length and then lexicographically, using default codes for malformed entries. Use a fixed unambiguous input framing. The $j$-th code and exponent have size and value, respectively, at most $`j+O(1)`$ and are recoverable in time polynomial in $j$. Clock by the exponent on the total input length plus two, returning zero on failure. Use this enumeration separately for ordinary readers and readers receiving block advice. The history consists of the preceding selected descriptions and true bits. A reader sees the current raw description before replying. Neither future sizes nor a membership test for the restriction are supplied.

### Occasional exact tests

For every integer $`k\ge 1`$, reserve the block starting at round $`2^k`$ as follows. List positive integer pairs $`(j,t)`$ by increasing sum, breaking ties by the first entry, starting at index one. Use pair number $`1+\nu_2(k)`$, where $`\nu_2`$ counts trailing binary zeros. Every pair recurs infinitely often, $`j,t\le k`$, and the $t$ reserved rounds fit before $`2^{k+1}`$.

Give advised reader $j$ the block round numbers and any one of the $`2^{t-1}`$ tapes of length $t-1$. Keep every tape still correct since the start of this block. At each round vote the majority of the surviving predictions, breaking ties and empty votes by zero. The chosen true bit leaves at most half the tapes, so none survives $t$ rounds. This works even with feedback from before the block. A computation with internal state can be replayed from its input transcript. There is no charge-free information from previous advice tapes. A fresh tape for the **whole block** may depend arbitrarily on the stream.

### Other rounds

Activate the first $`a_i=1+\lfloor\log_2 i\rfloor`$ ordinary readers on unreserved round $i$. For reader $j$, let $`z_j`$ be correct minus incorrect answers on its earlier active unreserved rounds, initially zero. Encode predictions $`p_j(x)`$ and truth $y$ by signs, with $+1$ for red. Vote the sign of $`\sum_j z_jp_j(x)`$ over the active readers, breaking ties by red. Add $`w_j=yp_j(x_i)`$ to each active score. Assign zero increments to all other scores and on reserved rounds. Since actual truth disagrees with the vote,

```math
\sum_j z_j w_j\le 0,\qquad\space
\sum_j(z_j+w_j)^2\le\sum_j z_j^2+a_i .
```

For a prefix of $T$ terms, include the first $`a_T`$ coordinates throughout, using zero increments until activation. Every such reader has absolute score at most $`\sqrt{T a_T}`$. Reader $j$ misses at most $`2^{j-1}-1`$ initial rounds and at most $`\sum_{1\le k\le\lfloor\log_2 T\rfloor}k`$ reserved rounds from this score. Thus its full correct-minus-incorrect count has absolute value at most

```math
\sqrt{T(1+\lfloor\log_2 T\rfloor)}+2^{j-1}-1+\space
\frac{\lfloor\log_2 T\rfloor(1+\lfloor\log_2 T\rfloor)}{2}
```

once active. Dividing by $T$ gives zero in the limit for each fixed reader. The constant readers also force balance of the true colours. This is an empirical frequency on a recursively specified sequence, with no distributional assumption.

## The restriction and its cost

At length $`N_i`$ keep only $`x_i`$ and the anchor of colour $`1-b_i`$. Keep nothing at other lengths. An advice bit $`b_i`$ selects the answer on the non-anchor. On an anchor return its known colour. This is one all-length polynomial-time advice reader, total on arbitrary inputs even with wrong advice. There is no uniform separator, since it would be an ordinary reader correct throughout the selected stream. The restriction is supplied as a promise on one print at a time. Giving both members of an active length together would reveal the non-anchor colour by complementation.

**Why a single exponential suffices.** To check a length-$N$ input, reconstruct selections considering candidates of length at most $N$ only. Stop if the next minimum exceeds $N$ or no disagreement occurs by $N$. Each selected term uses only current and past data. In particular, deciding if a term was selected never waits for its partner at a larger length. Cap the gap computation at $N+1$. At most $`2^{N+1}`$ binary strings are considered across rounds because the lengths strictly advance. Checking a proposed label in this definition is a finite computation. The two compositions on each of $`2^m`$ vertices cost at most $`2^m\mathrm{poly}_K(N)`$ in total, including checks for source validity and all endpoint colours. No efficiency claim for unrestricted separation is used.

On a round considered by this check, $`i\le N^{1/3}`$, all simulated indices and exponents are $`O(i+1)`$, and there are at most $`2^i+a_i`$ simulations per candidate. All transcripts have length polynomial in $N+2$. Even using a fixed polynomial overhead for universal simulation, this costs $`2^{O((i+1)\log(N+2))}`$ per candidate apart from the graph checks. In fact $`m=O_K(N/\log(N+2))`$ for every well-formed candidate up through length $N$. Thus the whole scan takes at most $`2^{N+O_K(N/\log(N+2))}`$ steps, including recognising either anchor at the selected length. The same bound on unary input $`1^N`$ suffices to generate the advice bit, taking zero at inactive lengths. It relies on selecting one disagreement at a time. A search for a blue-red pair with matching profile as in the [finite proof](pairs.md) has no corresponding bound here on how far to look beyond the first member.

## Limits of the test

* If the deadline is moved to **after** the largest print on a block with these gaps, one shared advice bit suffices regardless of separation. Use the bit for the last print. Each earlier width satisfies $`m\le N_{\rm earlier}\le\log_2 N_{\rm last}`$, so even the finite checks above on those individual graphs fit polynomial time in the final length. This change of deadline would make the one-bit saving test vacuous for $`t\ge 2`$.
* Supplying free advice per length destroys the lower bound on this restriction. It does not follow that one bit suffices on the entire endpoint domain. Conversely, allowing arbitrary mixed answers does not remove a single example used here.
* The [Lean bounds](Balance.lean) check the sum-of-squares step and finite prefix bound given the increments and dot-product inequality, and elimination given the halving inequality. The existence of successive disagreements, clock simulation, sequence schedule, asymptotics and graph restriction are proved above on paper. This is a necessary consequence of failure of uniform separation, with no asserted lower bound for any fixed $K$.
