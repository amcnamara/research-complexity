# One query for bounded invariance with an infinite polynomial hierarchy

**Decision for the oracle obligation.** Consider the proposed implication, for every fixed oracle $A$,

```math
\mathrm{PH}^A\ \text{infinite}
\quad\Longrightarrow\quad
\text{there is no uniform bounded inspector relative to } A.
```

It fails. In [Egidy’s second oracle](https://arxiv.org/pdf/2602.02294v1#page=20) a single deterministic inspector can use **one tally query**. Its length and the work to produce it are polynomial in the unary bound for each fixed clocked evaluator. The same construction permits polynomial-time proof translation even with no oracle calls by the translator. These are deductions about the specific oracle construction. The existence of p-optimal proof systems there is already Egidy’s result.

## Contract

* A description $e$ specifies a deterministic bit program with a syntactic polynomial clock. On a labelled digraph with $v$ vertices it sees the adjacency matrix in numerical order. Use an explicit monotone step bound $`b_e(v)`$ after accounting for the input length, and return zero on timeout. A bound of zero vertices is harmless. There is only one labelling of the empty graph.
* On $`(e,1^n)`$ the inspector must answer whether the value is unchanged under every permutation of each digraph of size at most $n$. There is one algorithm, polynomial in $n+1$ for each fixed $e$. No effective choice of its polynomial is required. Restricting both evaluations to directed paths also works by zeroing the evaluator elsewhere. This statement uses programs, with no assumed relativization of a logical capture theorem.
* Machines may read supplied finite descriptions and simulate them. Each machine, including simulated machines, uses the **same** membership oracle $A$. Writing a word of length $q$ costs at least $q$ steps, followed by a one-bit answer in one step. Universal simulation may incur polynomial overhead. Space bounds include the query tape. There is no oracle program, list of members, advice tape, randomness or free table access.
* A proof system for $L$ is a total $`\mathrm{FP}^A`$ function onto $L$. A p-optimal $P$ admits, for each such $G$, a translator $`T_G\in\mathrm{FP}^A`$ with $`P(T_G(x))=G(x)`$ on **all** proofs. Neither a selector from competitor codes nor a common translation degree is required.

## The usable bit

Use Fabian Egidy, [The SPARSE-Relativization Framework and Applications to Optimal Proof Systems](https://arxiv.org/abs/2602.02294v1), 2 February 2026, version 1, listed in the [CSL 2027 program](https://csl2027.github.io/program.html). We use the public preprint as an external dependency. The following locators refer to that version.

[Section 2](https://arxiv.org/pdf/2602.02294v1#page=7) relativizes the transducers and the simulations. [Definitions 15 and 17 and Observations 18–19](https://arxiv.org/pdf/2602.02294v1#page=13) supply a space-bounded acceptance language $`K^A`$ and tally codes. Use $A$ for the **whole** oracle, the union of the base on even numbers and the constructed tally set on odd numbers. The base misses the nonempty all-zero words under the paper’s encoding. [Validity V2](https://arxiv.org/pdf/2602.02294v1#page=14) and [Claim 34, Theorem 35 and Corollary 38](https://arxiv.org/pdf/2602.02294v1#page=19) give an infinite hierarchy and the following exact test at that same oracle.

```math
c_K(k,m)\in A
\quad\Longleftrightarrow\quad
\forall z\in\{0,1\}^{m},\ F_k^A(z)\in K^A.
```

This tests every clocked transducer, including unsound ones. For $`p_k(m)=m^k+k`$ the address is $`0^w`$ with $`w=\langle 0,k,m,p_k(m)\rangle`$ using the numerical encoding in section 4.1.
The tuple has twice the sum of its component bit lengths plus eight bits. Hence $`w=O_k((m+1)^{2k+2})`$ for fixed $k$. We charge the entire unary write. The address is longer than the $`p_k(m)`$ steps available to $`F_k`$. In particular the bit can summarize computations that themselves query $A$ without allowing those computations to read this bit.

Fix strings $`y_+`$ and $`y_-`$ coding a machine that immediately accepts and one that immediately rejects with ample constant space in Definition 15. Their membership and nonmembership in $`K^A`$ hold for every oracle. We will output only these two strings.

## One fixed index, all descriptions

Here is a way to handle uniformity without extracting a translator or even a new transducer index from each input. For any fixed deterministic oracle test $R$ below, encode a control string $d$, parameters $n,t$ and a payload length $s$ in the **length** of a transducer input. Use the integer

```math
m=1+\langle \mathrm{enc}(d),n,t,s\rangle.
```

Use the same shortlex numbering and tuple convention as above. The length formula makes $m$ exceed every component and bounds it by a fixed polynomial in the component **values** plus one. The value for $d$ can be exponential in its bit length. It is constant on a fixed slice. The encoding and decoding are effective.

One polynomial-time transducer on $z$ recovers these data from $`|z|=m`$, runs $`R^A(d,n,t,u)`$ on the first $s$ bits $u$ and outputs $`y_+`$ for success and $`y_-`$ for failure. Use $`y_+`$ on invalid control encodings. The tests use bounded simulation and cost a fixed polynomial in $m$, including every simulated query. Fix one index $k$ for this transducer in Egidy’s standard enumeration, with sufficient polynomial clock. Equivalently put the test choice in $d$ for the two cases below. For valid controls,

```math
A(c_K(k,m))=1
\quad\Longleftrightarrow\quad
\forall u\in\{0,1\}^{s},\ R^A(d,n,t,u)=1.
```

Every prefix has an extension. No input to the inspector contains $z$, and it need never run the transducer. The number of query bits is polynomial in $n+1$ whenever $d$ is fixed and $s,t$ are polynomial in $n+1$.

### Inspection

Take $d$ to hold the evaluator code and set $`t=b_e(n)`$. Let $`s=n+2n^2`$. Decode the first $n$ bits as $`1^v0^{n-v}`$, then take the first $`v^2`$ bits of each of the next two blocks of length $`n^2`$ for a graph and a permutation matrix. Ignore padding. Malformed size fields and invalid permutations pass the test. Otherwise check equality of the two clocked answers on the given matrix and its simultaneous row and column permutation. Use explicit nonnegative polynomial clocks. Cap the clock arithmetic at $t$ by saturating addition and repeated squaring, even on hostile codes. For the prescribed $t$ this preserves the per-size timeout exactly. It has a fixed polynomial simulation cost in $m$.

Any failure gives a genuine disagreement. Conversely any disagreement at a size $`v\le n`$ fits a payload. Thus the displayed bit is the desired answer, including at the very first failing size. In particular the exact-length test inside V2 implements an **inclusive** bound. The inspector computes the address from the finite description, its clock and $`1^n`$, and queries it once.

### Translation and the choice of language

Let $`L_A`$ be the valid explicitly wired Boolean circuits with oracle gates, true on every assignment. An oracle gate sends its ordered string of input bits to $A$. Charge every incident wire, and list inputs explicitly so there are at most as many independent variables as encoding bits. Malformed encodings are outside $`L_A`$. This is a $`\mathrm{coNP}^A`$-complete version of tautology. A falsifying assignment is checkable in polynomial time with $A$. Conversely unroll a fixed polynomial-time oracle verifier with witness inputs, negating acceptance. At a query step with length at most $T$, supply gates on all prefixes of lengths $`0,\ldots,T`$ and multiplex by the actual length, including the empty word. This costs $`O((T+1)^2)`$ query wires per step and preserves adaptive answers with polynomial total size. Constant padding of a query could change its answer.

Use the second test with $d$ specifying a competitor program, $n$ the proof length, $t$ a step limit and $`s=n+t`$. Simulate on the first $n$ bits for at most $t$ steps. On timeout use a fixed valid tautology. Otherwise require a well-formed output and evaluate it on the trailing bits, ignoring any excess. There are at most $t$ output bits and hence enough assignment bits. The bit tests soundness of this truncated producer on every proof of length exactly $n$.

Define $P$ on a tuple $`(d,x,1^t,1^m)`$ by checking the encoding and recomputing the prescribed length with $`n=|x|`$. If it matches and the bit is one, return the truncated output on $x$. In every other case return the fixed tautology. Check lengths by binary arithmetic **before** writing the tally query. The supplied unary $m$ pays for the entire write with one fixed polynomial, even on hostile descriptions. On timeout discard any partial output. Simulating the producer also costs polynomial time in the tuple length with access to $A$. The universal test gives soundness. A constant producer printing any given member with ample time proves surjectivity.

For a fixed competitor choose a polynomial clock that bounds it, use its value for $t$ and print the tuple. This translation is polynomial in $`|x|+1`$ and makes **zero** queries. Its code and polynomial may depend on the competitor. V2 guarantees the bit is one, so the image is preserved exactly. This is an adaptation of [Egidy’s Lemma 25, Claims 26–28](https://arxiv.org/pdf/2602.02294v1#page=15), which already gives the query-free padding translation for $`K^A`$.

## What cannot be inferred

Ordinary TAUT has no oracle gates. It too is in $`\mathrm{PSPACE}^A`$, so the cited oracle also grants p-optimality there with relativized machines. That fact alone does not encode a computation with unknown oracle replies. Even the variable-free circuit asking $A(w)$ changes truth when $w$ is flipped. Replacing the gate by an unconstrained Boolean variable instead tests both replies. Reading the finite evaluator program is legitimate, whereas substituting a circuit for the oracle on every possible query needs an additional justification. Neither the one-query inspector nor the translation above uses such a substitution.

For comparison, [Chen and Flum, Theorem 7 and Lemma 10](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=7) obtain their ordinary bounded result using an almost optimal algorithm and a parallel search for the first bad size. Here the bit comes from V2, a stronger input than abstract p-optimality. We have neither derived a one-query procedure from p-optimality alone nor inferred anything about a checker without oracle access. The implication tested at the top is refuted relative to the cited construction. No unrelativized separation or priority claim follows.
