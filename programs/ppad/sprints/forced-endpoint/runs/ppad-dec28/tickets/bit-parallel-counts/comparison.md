# The price of replacing a pair by a single comparison

The [two-board parity bound](lists.md#consequences) uses a product that may cost $`2^{O(\log^2 K)}`$ active units for two boards of cap $K$. Is that loss avoidable by a better **general** conversion? On the very same sparse domain there is a matching example. It asks for a conjunction of two cutoffs, a different predicate from total parity. The difference matters when interpreting the parity bound.

## A test on two halves of the address space

Use an even mark bound $`n=2N`$ with $`M=4^n`$. Split addresses by their leading bit. Take $u$ the largest odd integer at most $`\sqrt N`$ and $`c=(u-1)/2`$. Let $`a_0,a_1`$ be the mark counts in the two parts. Ask for

```math
 [a_0\gt c]\land [a_1\gt c].                                \qquad (1)
```

No separate cap inside either part is imposed. The two comparisons in (1) use one positive word per mark of the appropriate part and $c$ distinct negative dummy words. The [parent layout](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#to-a-board) gives $`F_i=6(a_i+c)+3=O(n)`$, with $`d_i=3(a_i-c)-1`$. The word test checks the part tag and at most one membership bit. Both boards have polynomial print, $`t=2,R=0`$ in the geometric notation and the same fixed exterior face available. A reduction can always print this face.

**Claim.** One signed comparison or one board for (1) with polynomially many membership queries per unit, setup and decoder requires $`2^{\Omega(\log^2 n)}`$ active units on some input. This holds even with a supplied face, variable descriptions, and any deterministic one-bit postprocessing. It is sharp up to constants in the exponent.

### External input

Use Sherstov, *The intersection of two halfspaces has high threshold degree*, [v1, 12 October 2009, Theorem 1.10](https://arxiv.org/pdf/0910.1862v1#page=10), [SIAM Journal on Computing 2013](https://doi.org/10.1137/100785260). The required published result, taken as external and not reverified here, is that a real polynomial whose strict sign represents the conjunction of independent majorities on two disjoint $u$-bit blocks must have degree $`D\ge c_0\log_2 u`$ for some absolute $`c_0\gt0`$ and all sufficiently large odd $u$. Affine changes from sign variables to bits, flipping the answer orientation, and the absence of ties on odd block sizes do not affect the lower bound. The [same source, Section 6.2 and Theorem 6.4](https://arxiv.org/pdf/0910.1862v1#page=58), already gives the analogous quasipolynomial threshold density for majorities in the parity basis. One cannot simply count those monomials here. One positive transcript of width $j$ can have $`2^j`$ parity coefficients.

### From degree to active faces

Use the [joint restriction](restriction.md#paying-for-both-boards-on-the-same-input) for a **single** question and its two possible decoder branches. Choose independently and uniformly $N$ addresses in each part, taking their union $A$. The same proof applies with $`\epsilon=Nq/(M/2-N)`$ and decoder failure term $`2NQ/M`$. Indeed conditional on all required positives, each further address in its own part has inclusion probability at most $`N/(M/2-N)`$. If a leaf asks for too many positives in one part, it can never occur on this subcube. The expected spoilage cost uses mean top activity for this balanced choice of $A$. All subsets of $A$ are promised.

On any good $A$, take arbitrary $u$-subsets $`T_0,T_1`$ of its two parts and set all other variables to zero. The restricted target is a conjunction of two ordinary majorities. It takes both values, so the frozen decoder is an identity or a negation. By Theorem 1.10, with $`D=\lceil c_0\log_2 u\rceil`$, the score must contain a support of size at least $D$ inside $`T_0\cup T_1`$. For a fixed support with $`b_i`$ elements in part $i$, the probability for uniform independent choices of these two subsets is at most

```math
 \prod_{i=0}^1\frac{\binom u{b_i}}{\binom N{b_i}}
       \le (u/N)^{b_0+b_1}.
```

It is zero if either part is too large. Every pair of subsets has to be hit. Hence every good $A$ has at least $`L=(N/u)^D=2^{\Omega(\log^2 n)}`$ active units. As $`L=2^{O(\log^2 n)}`$, the expectation calculation in (4) of the restriction note gives mean top activity at least $`(1-o(1))L`$. An integer word comparison uses twice the original active count plus one. This change leaves the asymptotic lower bound intact.

For the upper bound, use the [two-answer weights](lists.md#an-unsigned-bound-for-arbitrary-decoding) with $e=2$ and the full range of scales. Set the decoder sign positive on acceptance and negative on rejection. Their dominance argument applies to this predicate too. The expansion has at most $`2^{O(\log^2 n)}`$ active signed units, and the same bound holds after the seam construction. A unit address records the proposed pair and $`O(\log n)`$ choices of one constant or one normalized word, with unique padding. There are polynomially many bits and gates since a constant has at most $O(n)$ copies and a word uses $O(n)$ address bits. The circuit checks membership, tags, multiplicity ranges and the product sign. Each physical gate and wire address is charged. This upper bound allows a quasipolynomial cap. It does not meet the original polynomial cap on a polynomial-length print.

In particular there can be no uniform replacement of every pair of polynomial-budget questions and decoder by one comparison of polynomial activity in this observation model. Even the two direct thresholds (1) defeat it. A bound obtained solely by converting **all** pairs and then applying the single-comparison parity price cannot replace the quadratic dependence on log cap by a linear one at polynomial cap in $n$. The example says nothing against a conversion that exploits the specific requirement to compute total parity.

## A single oracle distinguishes the three resources

For a fixed membership oracle $O$, let $`\mathcal C_r^O`$ denote the **total languages** reducible in deterministic polynomial time with $O$ to at most $r$ parallel threshold boards, followed by a deterministic polynomial-time decoder with $O$. Every board must be individually promised on every input. Label circuits may use $O$ and charge every oracle input wire. Circuit sizes, address fields and all calls have polynomial bounds. The argument also works for strict comparisons of two polynomially bounded verifier counts. The [parent equivalence](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#precise-comparison) works question by question in the presence of the oracle. A supplied face can be ignored or a fresh fixed one produced after re-encoding. Simulate the original setup and decoder with their original data. Neither variant lets an outside party encode advice by choosing favorable faces.

For one oracle $O$ the following relations hold.

```math
 \mathcal C_1^O\ \subsetneq\ \mathcal C_2^O
 \ \subseteq\ \bigcup_{r\ge1}\mathcal C_r^O
 \ \subsetneq\ \mathrm{Few}^O.                               \qquad (2)
```

Here $r$ in the union is fixed for each machine. For any fixed $r$ the two counts for each of the $r$ outputs can be placed in separate digits of a common polynomial radix larger than every count. This single accepting-path count is polynomially bounded for that machine. Use tagged witnesses and as many distinct copies per digit as its place value. The [Few predicate](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/few.pdf#page=3) recovers the counts, simulates the setup and evaluates the decoder. This proves the inclusions for ordinary prints as well. For one question, identity, negation or a constant chosen by simulating both branches can be absorbed in one comparison by swapping the counts and adding one for negation. XOR of two answers can likewise be absorbed using the product of two normalized integer scores. These conversions preserve polynomial activity.

For strictness reserve two kinds of disjoint blocks, encoded as $`b\,1^m0x`$, where $`b\in\{0,1\}`$, $m$ is positive and even and $`|x|=2m`$. Put at most $m$ marks in each. First take $n=m$. One unary language asks (1) in block zero on input $`1^m`$, and another asks parity in block one. Reject other inputs. The first is in $`\mathcal C_2^O`$ by the two direct tests. The second is in $`\mathrm{Few}^O`$ by guessing $x$ with one path per word and taking the parity of the count. It even has a polynomial list of individually valid queries by [asking every cutoff](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#relation-to-few-and-fewp).

Enumerate clocked oracle procedures and polynomial output and activity bounds, with tasks to defeat every one-question procedure on the first language and every fixed-list procedure on the second. Include all preprocessing, labels, gate evaluations on all possible addresses, padding checks and postprocessing. At a stage choose a fresh even length beyond all commitments, sufficiently large for the relevant bound to exceed the claimed polynomial cap. Fix the other uncommitted bits through a bound on all query lengths to zero. If some sparse filling makes an output invalid, exceeds its budget or gives a wrong answer, use that filling. If every filling worked, the first task would contradict the lower bound for (1), or the second would contradict [the list bound](lists.md#consequences). Freeze that block and every bit through the length bound, including the whole current block. Future stages cannot alter this failure. Set all remaining bits to zero. This is an existence argument and requires no effective value for the external constant $`c_0`$.

For the parity task alone the argument works with any polynomial-time computable, polynomially bounded $`n(m)=\omega(\log^2 m)`$ using addresses of width $`2n(m)`$ and cap $`n(m)`$ in the parity blocks. For $n=m$ it even defeats every polynomial-budget list of length $`o(m/\log^3 m)`$. To diagonalize against that last family, index the same clocked machines and budget exponents. At each such stage pick a fresh length where the proposed short list bound would violate (3) in the list note. If a candidate tries to use a longer list, fix a filling forcing that many queries instead. Repeat each requirement infinitely often with a positive constant times $`m/\log^3 m`$ small enough for its fixed polynomial exponents. Thus a surviving correct promised procedure cannot have a little-oh list length on this oracle.

These are relative separations. No conclusion about strictness for ordinary printed inputs, or lower bound on every separator of the forced endpoint bit, is inferred.
