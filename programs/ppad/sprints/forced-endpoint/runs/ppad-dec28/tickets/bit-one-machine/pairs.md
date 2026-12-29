# Sharing advice across forced endpoint bits

**UNIFORM · candidate for the [uniform obligation](../../../../../../OBLIGATIONS.md).** Fix one locality $K$. A deterministic polynomial-time separator exists **if and only if**, for some fixed block size $`t\ge 2`$, a polynomial-time reader can always answer $t$ successively revealed forced bits with $t-1$ shared advice bits. This remains true if the reader sees every earlier description and its correct colour, and even if the guarantee is required only on arbitrarily widely spaced lengths as specified below. The advice may depend on the entire future block. This is an equivalence. The lower bound for the endpoint problem is open.

The point of using successive examples is that we can force the predictions on two different current descriptions to coincide for **every** possible earlier history at once. That gives a quantitative test on actual inputs with both colours available at every round.

## Domain and clock

Use the [source and promise conventions](../../../../../../CONTROL.md) at `42aa24a52fe90123a9fdf7eb7d71019900045588`. The input $x$ is the full explicit binary table and wiring description of $`S,P`$ with locality at most $K$. Charge $`N=|x|`$. On a well-formed description with $`s=0^m`$, require $`P(s)=s`$, $`S(s)\ne s`$ and $`P(S(s))=s`$. Keep only mutual edges. Write $`D_b`$ for the well-formed, valid-source descriptions on which every endpoint other than $s$ has first bit $b$. Endpoints have exactly one of an incoming and an outgoing edge. The path from the valid source has a last vertex, so the two sides are disjoint. No constraint is imposed on any other answer, including every mixed case.

Fix a deterministic binary program encoding for multitape machines. Let $`A_{p,d}(x)`$ be the bit returned by program $p$ within $`(N+2)^d`$ steps, with zero for invalid programs, missing bits or timeouts. We count the guest steps. A fixed clocked computation has a total polynomial-time simulation including the clock. Increasing the positive integer $d$ absorbs any fixed polynomial and its coefficient. Programs see all of $x$ and are free to redesign the computation. There is no randomness, advice or promise oracle here.

For $`s_0`$ a code budget let $`F_{s_0,d}(x)`$ list the answers for all binary codes of length at most $`s_0`$. A separator means $`\exists d\,\exists p\,\forall b\,\forall x\in D_b,\ A_{p,d}(x)=b`$. Clocking ensures the runtime requirement even off promise.

## The missing lower bound

To rule out uniform separation at some locality it is **necessary and sufficient** to establish

```math
\exists K\ge 1\ \forall d\ge 1\ \forall s_0\ge 0\space
\exists v\ \forall b\in\{0,1\}\ \forall L\space
\exists x\in D_b:\quad |x|\ge L,\qquad F_{s_0,d}(x)=v .
```

Here the sides depend on $K$. The vector $v$ may depend on the clock and code budget and stays fixed as the minimum length grows. Its dimension is $`2^{s_0+1}-1`$. In particular the two lengths need never coincide. An equivalent finite witness test for each $`d,s_0`$ asks only for one blue and one red with the same vector. One can insist the second length exceed any given function of the first. The required **all budgets** statement is the same in each case. No bound on the first successful lengths follows.

**Proof.** A separator is a coordinate of a sufficiently large vector, precluding even a single opposite-colour collision. Conversely, take any finite menu of total polynomial-time bit tests. If no profile occurs on both sides at unbounded lengths, each profile lacks one colour beyond some threshold. Use the complementary colour there and take the maximum of the finitely many thresholds. Patch the remaining finite set of strings individually. The decoder and patches are fixed finite tables. They give one polynomial-time separator. In particular, under failure of uniform separation, at least one profile for every menu occurs arbitrarily far out on both sides. This also proves the finite witness version by contraposition. The decoder can use up to $`2^q`$ table entries for $q$ tests plus the exceptional strings. There is no efficient synthesis or uniform bound on these constants as the menu changes.

Two consequences keep the interpretation precise.

* Ruling out one program or a single clock is insufficient. At each fixed $`d,s_0`$, absence of a separator implies one pair defeating **all** those codes simultaneously, including every Boolean decoder of their answers.
* The length charge belongs to the individual input. Composing a separator with a fixed, promise-preserving printer of time $T(n)$ and output length at most $M(n)$ costs $`O(T(n)+(M(n)+2)^d)`$ on a fixed multitape implementation with separate work tapes. A preselected, unpriced list of descriptions need not be printable at that cost.

## From pairs to an exact block test

Fix $`t\ge 1`$, a minimum length $L$ and a nondecreasing spacing function $`g(n)\ge n+1`$. A block has first length at least $L$ and every subsequent length at least $g$ of the preceding length. Fix a finite family $C$ of deterministic readers. A reader at round $i$ receives the current printed description and the earlier descriptions with their true labels. It may know $`i,t`$. Require a polynomial clock on **all** such inputs, including arbitrary histories, in the encoded bit length seen so far. It receives no future description, future length, current label or list of alternatives. For fixed $t$ and increasing lengths a simple delimited transcript costs $`O(t(N+1))`$ bits at the current length. A stateful computation can be replayed within polynomial overhead. A fixed common advice tape can be included by treating each possible content as a different reader.

Suppose no separator exists. Construct $t$ rows of pairs $`(x_{i,0},x_{i,1})`$, with $`x_{i,b}\in D_b`$, spaced by $g$ even when **both** entries of each row are read in order. At row $i$, numbered from one, the earlier rows have already been fixed. For each reader and each of the $`2^{i-1}`$ histories selecting one entry per earlier row, freeze the history. The bit the reader now outputs on a variable $x$ is a total polynomial-time predicate of $x$. All prior descriptions are finite constants. The profile has at most $`|C|2^{i-1}`$ bits. Apply the preceding argument to this entire menu, choose the blue member sufficiently far out, then the red member beyond the next gap with the very same profile. This fixes one pair for all histories. Repeat. The argument pays for all the tests in a row. With a fixed history of size $H$, a reader of exponent $a$ contributes at most a constant times $`(H+N+2)^a`$ to a direct sequential evaluation. The number of tests is fixed before the next input length varies.

For $`u\in\{0,1\}^t`$, present entry $`x_{i,u_i}`$ at round $i$. The reader still sees that entire entry. The pair equality makes the prediction $`f_c(u)_i`$ depend, on this array, only on the preceding letters of $u$. Thus

```math
E_c(u)_i=f_c(u)_i\mathbin{\oplus}u_i
```

defines a permutation of the $t$-bit words. At the first difference between two words the predictions coincide and the error bits differ. In particular, for arbitrary sets of acceptable error words $`B_c`$,

```math
\#\{u:\exists c\in C,\ E_c(u)\in B_c\}\space
\le \sum_{c\in C}|B_c|.
```

If the right side is below $`2^t`$, at least one **single promised block** escapes the whole family. No independence assumption on the readers or their mistakes is involved.

### The price of shared advice

Let $M$ programs each have $r$ shared advice bits, with an arbitrary choice of program and tape made after seeing the entire block. Tapes have exactly $r$ positions, with no timing or length signal. For each fixed program and tape the reader is deterministic. Even with feedback, at most

```math
M\,2^r\sum_{j=0}^e \binom{t}{j}
```

of the $`2^t`$ choices can have at most $e$ errors for some such reader, for $`0\le e\le t`$. This is a count on the constructed array, with no claim of efficient sampling. Taking $M=1$, $e=0$ and $r=t-1$ proves the hard direction of the opening equivalence for **each** prescribed $`t,L,g`$. The easy direction applies one separator to every current input with no advice. With $r=t$, replaying the true bits always suffices for any promise. For all codes of length at most $`s_0`$ with one fixed clock, $`t=s_0+1`$ and zero advice, at least one block defeats every code even with feedback.

Conversely, one actual separator does more than avoid some bad blocks. Its single code with a large enough fixed exponent gets every block right, at every length, without using any prefix. Thus a finite schedule of failed small clocks cannot establish the lower bound.

## Provenance and verification

* Brandt and Walter, [RAIRO 47 (2013), Theorems 6.7 and 6.14](https://www.numdam.org/item/10.1051/ita/2013042.pdf#page=13), give the qualitative background. An inseparable pair has infinite subsets whose union is cohesive under their countability and closure hypotheses. Polynomial-time languages satisfy them. Every polynomial predicate is eventually constant there. This already implies the finite-profile obstruction. The direct finite proof above also permits searching for each new pair without computing such a cohesive set.
* Böckenhauer et al., [extended abstract, Lemma 2 and Theorem 2](https://citeseerx.ist.psu.edu/document?doi=e56ff36f96e6eeb467e0957920e6ec2ce657188a&repid=rep1&type=pdf#page=7), [journal record](https://doi.org/10.1016/j.tcs.2014.06.006), give the known-history guessing volume. Here the extra step is to enforce the same prediction on two fully readable present inputs **simultaneously over earlier histories**. The proof applies to any disjoint promise. Priority for the combination is open.
* [Profile.lean](Profile.lean) checks the common profile, the construction of rows, causality, injectivity and the union bound, composed in `ForcedBit.blockTest`. The formal premise `miss` says each frozen finite decoder fails on every tail. The translation from the machine hypothesis to that premise, endpoint semantics, cost accounting and the binomial specialization are mathematical arguments above. The formalization uses arbitrary lower bounds per row and explicit gap inequalities. It duplicates histories by indexing with full words, which changes no equality.
* Run `bash programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-machine/replay.sh` from the repository root with the adjacent pinned math checkout. Lean 4.19.0 at trust zero with warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound` across the six declarations. This is author verification. There is no independent verdict or unconditional separation here.
