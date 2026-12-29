# A polynomial choice between two parallel question budgets

[Sixth review](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md) · [Routing lemma](Routing.lean) · [Length and decoder checks](pack.py)

**Structural comparison for total languages.** The proposed intermediate budget sits between two ordinary levels of parallel NP queries. It reaches the higher one exactly if the two ordinary levels coincide. Reaching the lower one has a different criterion, given by the time available to reduce a batch of small circuits by one question. Both statements follow from the explicit translations below. Neither asserts a separation or priority. They are independent of the realization of the questions by a signed grid.

## Models

Fix $`j\ge1`$ and $`d=b-1\ge2`$ as integers. Write $`p(n)=\lceil\log_2(n+2)\rceil`$. A machine has uniform deterministic polynomial preprocessing, one parallel batch and polynomial postprocessing. There are no errors, random coins or advice. Every time and length bound holds on every input. A short question has only fresh existential bits and constants as inputs. Any dependence on the original input is compiled into the question before the batch. The truth table used in the final decision may depend on the original input.

* Write $`T_k`$ for polynomial time with at most $k$ parallel questions to a fixed NP language, equivalently to Circuit SAT with polynomial printed lengths. Thus $`T_0=\mathrm P`$.
* Write $`S_{k,d}`$ for at most $k$ parallel existential tests, each on a Boolean circuit of $`O(p(n)^d)`$ physical binary gates. Arbitrary binary tables, constants, signs and reuse are allowed.
* Write $`H_{j,d}`$ for the stated choice. Before receiving any answers a polynomial-time test selects either the $`T_{j-1}`$ budget or the $`S_{j,d}`$ budget. In particular this specifies **two whole modes**. It grants no batch of $`j-1`$ long questions together with an extra short one.

Each class is closed under polynomial-time many-one preimages, complement and choosing between a fixed finite number of its computations by a polynomial-time test. For preimages use $`p(\mathrm{poly}(n))=O(p(n))`$ and combine different NP sets by tagging if necessary. For the hybrid, evaluate all needed mode tests before making a query. In particular

```math
 T_{j-1}\ \subseteq\ H_{j,d}\ \subseteq\ T_j,\qquad
 S_{j,d}\ \subseteq\ H_{j,d},\qquad H_{1,d}=S_{1,d}.
```

For one question the decoder can select either sign of the answer or either constant. A restriction to positive many-one acceptance of that question would discard this choice.

## A complete input with exact length

For constant $k$, run the postprocessor on all $`2^k`$ answer strings to obtain a table of $`2^k`$ bits. Dummy no questions fill unused slots. For the short mode discard gates outside each output cone, absorb signs and renumber the input bits that occur there. A connected cone of $`s'`$ binary gates uses at most $`s'+1`$ distinct input bits, by counting at most $`2s'`$ wires against at least the number of vertices minus one. A direct output uses at most one. An unused large witness address space therefore incurs no additional existential bits. Renaming preserves repeated uses of the same bit. Different question records have independent witnesses.

Choose $s$ at least the largest gate count. Pad each record to $s$ gates and $`s+1`$ input bits, ignoring unused sites. Allow two extra constants. Encode input and gate counts in unary with terminators, each gate by four table bits and two earlier wire indices, then the output index. With zero-based indices each has width $`u_s=\lceil\log_2(2s+3)\rceil`$. Prefix the $k$ records by $`1^s0`$ and the decoder table. The exact length and its padded version are

```math
\begin{aligned}
 L_k(s)&=s+1+2^k+k\bigl(2s+3+s(4+2u_s)+u_s\bigr),\\[0pt]
 P_{k,d}(s)&=L_k(s)+2^{\lceil s^{1/d}\rceil}.
\end{aligned}
```

Let $`U_k`$ decide the unpadded table on the $k$ correct satisfiability bits. Let $`V_{k,d}`$ require exactly the extra zero suffix above and give the same answer. Reject malformed inputs in both. Integer roots, total length, acyclicity in the printed order, and padding all admit deterministic polynomial checks. Only the bit length of the target suffix length need be computed to reject a too-short input.

**Completeness by polynomial many-one maps.** $`U_k`$ is complete for $`T_k`$. Polynomial-time compilation of any fixed NP verifier with its instance fixed has polynomial cost here. $`V_{k,d}`$ is complete for $`S_{k,d}`$. Indeed, a valid padded input of length $n$ has $`s\le p(n)^d`$. Conversely, given $`s\le C p(n)^d`$, one has $`\lceil s^{1/d}\rceil\le\lceil C^{1/d}\rceil p(n)`$, so the full padding can be printed in polynomial time. Different constants in the gate budget affect the degree of that polynomial. A tag followed by either $`U_{j-1}`$ or $`V_{j,d}`$ is complete for $`H_{j,d}`$.

With $`k\ge1`$ the short record length here is $`O(p^d\log(p+1))`$ **bits**. Conversely this bit bound in this same indexed format forces $`s=O(p^d)`$ since every gate uses indices of width at least $`\log_2(s+2)`$. The same equivalence holds for an indexed unsaturated single circuit with its actual inputs and gates declared in unary, after allowing the forward direction to prune and renumber. A bound of $`O(p^d)`$ **bits** in this format permits only $`O(p^d/\log(p+1))`$ gates. Very long raw wire names do have to be read on input. After the input is fixed they need not be retained as the names of existential variables.

## When the higher level is reached

```math
\boxed{H_{j,d}=T_j\quad\Longleftrightarrow\quad T_{j-1}=T_j.}
\qquad (1)
```

Only the forward implication needs proof. Take a hybrid computation for the one total language $`U_j`$. At length $n$ inspect its initial mode. If it chooses the long mode, issue its single batch of at most $`j-1`$ questions and use its decoder. In the short mode **issue no questions**. Pack its entire short batch with its answer table as a fresh **unpadded** instance of $`U_j`$. It has the same decision and length $`O_j(p(n)^d\log(p(n)+1))`$, below $`n/2`$ for all sufficiently large $n$. Repeat on this single smaller input. Fix answers for the finitely many lengths below the cutoff. Correctness follows by equality of the decisions at each replacement. This generates at most one actual parallel batch along the whole computation. There is no tree of hypothesized oracle answers to maintain. The preprocessing time is polynomial even using the coarse bound of $`n+1`$ visits with the original polynomial clock at each visit. Completeness of $`U_j`$ now gives $`T_j\subseteq T_{j-1}`$.

The proof works whenever the whole short branch and decoder can be packed back into the complete language with strictly fewer bits above a fixed cutoff. A single small witness for a verifier that still needs the whole original input does not supply this operation.

## When the lower level suffices

```math
\boxed{H_{j,d}=T_{j-1}\quad\Longleftrightarrow\quad V_{j,d}\in T_{j-1}.}
\qquad (2)
```

This follows by completeness and polynomial-time selection. Equivalently, on $`U_j`$ at gate parameter $s$, a uniform computation with at most $`j-1`$ parallel NP questions must fit a clock $`2^{O((s+1)^{1/d})}`$, including every bit it writes and all decoding. To see necessity, append the exact suffix and apply the polynomial bound in the padded length. For sufficiency validate the padding, run the shorter-input computation, and use $`s^{1/d}\le\log_2 P_{j,d}(s)`$. The polynomial factor in $`L_j(s)`$ is absorbed in the exponential clock. Malformed strings can be rejected first in polynomial time in their actual length. The remaining questions in this criterion may use the **entire** longer clock for their lengths.

At $`j=1`$, (2) is the corresponding deterministic time criterion for Circuit SAT measured by gates after renumbering, while (1) reduces to the condition $`\mathrm P=\mathrm{NP}`$. These are different requirements. No time lower bound or algorithm achieving the stated clock is inferred. At $`j\ge2`$ the hybrid already contains NP because the long mode has at least one question.

## Mind changes, Boolean operations and short descriptions

[Beigel's 1991 comparison](https://cis.temple.edu/~beigel/papers/queries-SAT-tcs.html) equates the decision power of $r$ adaptive and $`2^r-1`$ nonadaptive ordinary NP questions. For the part used here see [Beigel and Chang, author version of 21 June 2000, printed pp. 6–7 just before Lemma 12](https://cis.temple.edu/~beigel/papers/bc-cqueries-journal.pdf#page=7). The example is for one oracle. Lemma 12 itself addresses two levels. The following size accounting is needed in the short setting.

For a decision table $f$ on $k$ hypothetical yes bits, let $A$ be the true yes set. For each $`i=1,\ldots,k`$, consider strict chains from the empty set of length $i$ changing $f$ at every step. Retain their final sets $B$. Ask whether some such $B$ is contained in $A$. This is a monotone DNF over yes answers with at most $`2^k`$ terms of size at most $k$. All tables and terms can be computed before any answer. These tests are nested by taking shorter prefixes. A longest successful chain ends with decision $`f(A)`$ since otherwise $A$ could be appended. Thus the answer is $`f(\varnothing)`$ XOR the parity of the new answers.

For a single new question use a disjoint block of witness variables for each old predicate and use its output everywhere that index occurs in the DNF. Monotonicity proves exactness. A satisfying assignment can set only true bits, and witnesses for all true bits can coexist. With each old predicate of size at most $s$ this costs at most $`ks+k2^k`$ binary gates for each new test and $`k(s+1)`$ witness bits, allowing constants. For fixed $k$ the printed wires still use $`O_k((s+1)\log(s+2))`$ bits. Directly applying a nonmonotone table to guessed output bits would permit concealing a true answer. This is why a polynomial-time decoder, a monotone existence test and a single SAT question are distinct here.

The same fixed-count adaptive comparison holds **with the gate budget**. Unroll a depth-$r$ decision tree into at most $`2^r-1`$ parallel questions, using a clock and size cap on every history. Conversely the nested tests allow binary search on the number of successful tests among $`2^r-1`$ positions with $r$ adaptive calls. These are translations of languages. They need not reproduce the original answer vector.

For $`j\ge2`$, closure of $`H_{j,d}`$ under any one of binary union, intersection or XOR is equivalent to (1)'s right side. Indeed the class contains NP and is complement closed. Union or intersection then suffices for all fixed Boolean formulas. XOR suffices by the mind-change representation with the initial polynomial-time bit. Either way one obtains $`T_j`$. Conversely if the two ordinary levels coincide, appending a single NP question to a $`T_{j-1}`$ computation and taking XOR stays in $`T_{j-1}`$. Induct on the fixed number of terms in the mind-change representation to cover every constant parallel level. This gives all the stated closures. At $`j=1`$ the analogous closure test is $`S_{1,d}=S_{2,d}`$, by the same argument appending short questions. One cannot use automatic availability of unrestricted NP in that direction.

## Advice and polynomial lists

With polynomial advice per **original length**, shared by all inputs of that length, (1) and (2) remain true with advice throughout. Store all the advice strings for smaller input lengths needed in (1), indexed by length. Their total is polynomial. For a many-one preimage store strings up to the polynomial output bound. In (2) a computation at parameter $s$ can use the advice for the exact padded length, of size $`2^{O((s+1)^{1/d})}`$. The converse uses the strings for all $`s\le p(n)^d`$. A different constant answer supplied separately for each input would trivialize the problem. A polynomial-time choice of small circuits with input bits fixed is a uniform reduction. It is not itself advice.

[Buss and Hay, author copy, Theorems 7 and 9](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/ttreducecs/paper.pdf#page=8) concern **polynomially many** unrestricted parallel questions and their relation to logarithmically many adaptive calls or a fixed number of parallel rounds. A polynomial list of short questions lies in that ordinary parallel class. Their simulation does not maintain the present gate bound. The decision table on that many answers can be exponentially long. Even the direct conjunction of $m$ independently supplied output bits needs $`m-1`$ gates by connectivity. The usual census test can also require a polynomial list of witnesses. These are failures of specific translations. They prove no noninclusion. For comparison, a polynomial list of short questions with any polynomial decoder lies in P for all languages in that model exactly if $`S_{1,d}=\mathrm P`$, by applying the one-question padded decision to each listed record.

## What a short witness buys

[Cai and Chen's guess-and-check model](https://doi.org/10.1137/S0097539793258295), in the notation of [Wang and Zhao, v1, Definition 1.1](https://arxiv.org/pdf/1912.03841v1#page=2), gives $`\beta_d=\mathrm{GC}(O(\log^d n),\mathrm P)`$. The positive one-question predicate here lies in $`\beta_d`$. This follows from the cone bound and the polynomial construction on the original input. Thus $`S_{k,d}`$ is contained in polynomial time with $k$ parallel $`\beta_d`$ questions. One can use the padded positive circuit language with a fixed accepting decoder as the oracle. A general $`\beta_d`$ verifier can still take polynomially many gates with its instance hardwired. The guess bound does not bound that size. For example on $`m=O(p(n)^d)`$ witness bits a direct table on $m$ inputs can have $`2^m`$ rows. Even a table on only $`\lfloor\log_2 n\rfloor`$ witness bits supplied by the input has polynomial length and can specify more different truth functions than the $`2^{O(p(n)^d\log(p(n)+1))}`$ small circuits. This is about preserving the **predicate**. It is no separation for the existential bit.

An arbitrary fixed NP oracle on $`O(p(n)^d)`$-bit questions may have a verifier with a larger polynomial exponent in the question length. Compiling it gives an inclusion in $`S_{k,d'}`$ for some fixed $`d'`$ depending on the verifier. Conversely the indexed questions of $`S_{k,d}`$ fit $`O(p(n)^{d+1})`$ bits. Thus the unions over fixed exponents coincide at fixed $k$. This gives no equality at a specified exponent. At a logarithmic **bit** cap all possible query answers fit polynomial advice by a table over the strings. At a logarithmic **gate** cap the cone has only logarithmically many bits and all assignments form a polynomial list even uniformly.

## Verification boundaries

[Routing.lean](Routing.lean) verifies single-batch descent with a length decrease, preserved decisions, a terminal interpretation and a per-visit cap. It takes the machine-to-package translation as a premise. Its axiom report contains only `propext` and `Quot.sound`. [pack.py](pack.py) checks 2,660 explicit serializations, 500 root budgets and all 2,122 table and answer pairs up to three bits. There is no SAT evaluation. The class translations and the asymptotics are hand arguments. Use Lean 4.19.0 from the pinned checkout.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions
python3 -B -Werror "$d/pack.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Routing.lean")
```
