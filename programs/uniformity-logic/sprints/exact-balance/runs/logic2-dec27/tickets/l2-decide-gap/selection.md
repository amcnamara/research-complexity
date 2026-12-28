# Separate procedures suffice for the eventual promise test

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [One deadline, pinned statement](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#statements) · candidate for independent review

**Finding.** Under one common exponential bound, allowing a separate procedure for each description leaves the eventual promise test unchanged. A bounded computation can identify a working procedure in the limit. It need never recognize that it has finished learning.

## Quantifiers

Use the [actual CLOCK tables](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Count a binary word of length $r$ once when some legal path from the supplied word accepts at any time from zero through the final joint transition, inclusive. Put

```math
 N(r)=2^{\lceil\log_2(r+1)\rceil},\qquad H(r)=16N(r),\qquad
 p_e(r)=\frac{\#\{\text{accepted words by }H(r)\}}{2^r}.
```

For valid $e$ let $`Y_e`$ consist of the lengths with $`p_e(r)\ge 2/3`$, $`Z_e`$ those with $`p_e(r)\le 1/3`$, and $`D_e=Y_e\cup Z_e`$. The required bits are respectively one and zero. Either bit is legal off $`D_e`$. All procedures below are deterministic. Charge input access, preparation, training, simulation and output. There is no advice, graph, training stream or promised convergence rate.

| Statement | Machines and costs | Lengths requiring correctness |
|---|---|---|
| $U$ | One procedure on $`(1^r,e)`$ in time $`2^{O(r+1)}`$ with a common constant | For each fixed valid $e$, all sufficiently large $`r\in D_e`$ |
| $S$ | One common positive integer $C$. For each fixed valid $e$, some unary machine and some finite $`C_e`$ with time $`C_e2^{C(r+1)}`$ | Every $`r\in D_e`$ |
| $T$ | As in $S$, restricted to tables with $`\mathbb N\setminus D_e`$ finite | Every $`r\in D_e`$ for these tables |

Require a bit and the time bound on every input. In the separate versions one could clock a machine and return a default bit on timeout if the bound were given only on promised lengths. Constants can increase by an absolute simulation factor. The restriction in $T$ is on the **source fractions**. A total bit procedure may already answer arbitrarily in the middle under $S$.

## The two directions

**Theorem.** $`U\iff S`$, hence both imply $T$. Also $T$ is equivalent to the restriction of $U$ to the tables in $T$. The latter uniform procedure need never decide if a table belongs to that class.

From $U$ fix $e$ in a unary program, and correct the finitely many earlier promised answers using a finite prefix in its code. There is a choice of that prefix for each $e$ whether or not its endpoint is computable from $e$. Scanning this finite part, preparing the input and running the uniform machine permit a common exponent and a varying prefactor. This is one fixed program per table, with no length-dependent advice.

For the converse choose **one integer** $C$ witnessing $S$. This is an existence implication. No procedure for finding $C$ is asserted. List all pairs of deterministic unary programs and positive integer coefficients $b$ in length-lexicographic binary code order, with the coefficient in unary. Use a fixed encoding with the number of tapes explicitly bounded by the code size. Include ill-formed strings as constant-zero programs. Candidate $i$, numbered from zero, runs its program at argument $n$ for at most

```math
 b_i\,2^{C(n+1)}
```

steps and uses zero on timeout or a bad output. A genuine answer on the last permitted step counts. Rounding a prefactor up supplies a code for each separate machine. There is at least one candidate correct on **all** promised inputs of the fixed $e$. No list of the successful candidates is given.

For each $e$, define a fixed deterministic process listing indices refuted by some finite pair $`(i,n)`$. Visit pairs in increasing sum. A refutation requires $`n\in D_e`$ and a wrong candidate bit at $n$. The test is decidable since the population and transition bound are finite, and the candidate is clocked. Comparison with the two rational thresholds is exact. Cost here may depend arbitrarily on the pair and table. This use of decidability requires no bound on when a refutation will finish. In particular a middle length can never refute a candidate.

On a fresh input proceed as follows.

1. Read $`1^r`$ and its separator. Scan at most $`r+1`$ description positions, returning zero if $`|e|\gt r`$. Validate a fitting table and return zero on invalid syntax.
2. Restart the process on $e$ for **only** $`r+1`$ of its own steps. Record only completed refutations. Among $`0,\ldots,r`$ choose the least index still unrefuted. If none remains return zero.
3. Return the chosen candidate's clocked bit on $`1^r`$.

Let $j$ be the least correct index for this $e$. It is never refuted. Each of the finitely many smaller indices has a wrong answer on a particular promised input, and its refutation completes at a finite stage. Eventually $r$ covers the description, $j$ and all these stages. The same $j$ wins from then on, even if infinitely many later candidates behave badly. This also covers finite or empty promises. [Selection.lean](Selection.lean) proves this stabilization for any sound and eventually exhaustive record of refutations. Early errors of the uniform procedure are unrestricted. If separate programs are only eventually correct, first correct each finite prefix as above. A single early promised error could otherwise eliminate such a program permanently.

**Cost.** A fixed machine can simulate the bounded training computation, count its steps and decode the completed outputs in polynomial time in $`r+1`$. No step invoking an unbounded truth test is free. Indexing the first $`r+1`$ codes and choosing among them costs polynomial time. Each selected code and its coefficient have size or value at most $`O(r+1)`$ by the encoding. A universal simulation of $t$ steps uses time polynomial in $`r+t+1`$ with one absolute degree. For example, store explicit tape segments of length at most $`r+t+1`$ for each tape, with marked heads and symbols encoded by the declared code. A scan of all segments and the program suffices with a polynomial number of comparisons per step. The binary clock also fits, including initialization. Here $`t\le O(r+1)2^{C(r+1)}`$, so the procedure fits $`2^{O(r+1)}`$ independently of $e$. Enlarging $C$ by an absolute factor is allowed. An exponent selected separately for each table would give no such estimate.

Only the existence of a correct index for the table at hand entered the proof. Thus the same construction works under $T$ on its restricted class. On an unrestricted table it can still return a bit but there may be no correct index at the chosen bound.

## Prior comparison

The [previous core argument](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/core.md#the-finite-test) already charges a bounded prefix of a refutation enumeration for sound partial procedures on a fixed graph spectrum. Here an arbitrary table supplies a decidable pair of disjoint length sets, every candidate has a clock and a bit, and a least successful candidate suffices. The key hypothesis is a **common** exponent, even though the coefficients and the stabilization times can depend on the table.

[Gold, 1967, Section 7, Theorem 7.1 and proof, pp. 458–459](https://home.uni-leipzig.de/gkobele/courses/2023.WS/Colloq/files/Gold67.pdf#page=12) gives the earlier-candidate elimination argument for identification by enumeration. In this application many candidates can remain consistent forever because their bits outside the promise need not agree. Only indices preceding the first acceptable one need disappear. The observations are computed within the time account. [Goldreich, 2010, caveat and Section 2, pp. i and 5](https://www.wisdom.weizmann.ac.il/~/oded/PDF/bpp1.pdf#page=6) explicitly treats the complexity classes in that work as classes of promise problems. In particular a requirement on disjoint yes and no sets permits behavior elsewhere. Substituting a hypothesis about sources with an eventual gap changes which pairs are covered. No randomized complexity class identity is assumed here.
