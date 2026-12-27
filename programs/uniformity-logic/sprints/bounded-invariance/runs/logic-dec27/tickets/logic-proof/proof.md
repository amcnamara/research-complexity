# How many mistaken approvals can a proof translator tolerate?

**PROOF · candidate equivalence for the [proof obligation](../../../../../../OBLIGATIONS.md).** A partial test of path invariance suffices. It may make some false approvals and may skip many bounds. Its only speed requirement is on descriptions for which the compiled producer is exactly one fixed proof system. Two conditions matter. The allowed number of false approvals must have a computable bound, and the timely approvals on good descriptions must cover all scales up to polynomial growth. Removing the first condition makes the premise achievable unconditionally. This does not separate complexity classes.

## Statement

Use the [fixed baseline and sparse changes](sparse.md). Fix a function computable in polynomial time at unary lengths, $`0\le b(\ell)\le\ell-1`$ with $`B(L)=\max_{1\le\ell\le L} b(\ell)\ge cL^\delta`$ eventually for some positive $`c,\delta`$. Each description $d$ is one clocked transducer, whether sound or unsound, onto or otherwise. At bound $i$ let $`I_d(i)`$ denote invariance of the compiled evaluator $`E_d`$ on paths through $2i$ vertices. Include $`I_d(0)`$ as vacuously true. Equivalently $`H_d`$ agrees with $G$ on all strings of length at most $i$. All bounds supplied to a test are unary.

The following existence statements are equivalent.

1. TAUT has a p-optimal Cook–Reckhow proof system. This means a single polynomial-time surjection $P$ onto TAUT such that for each other polynomial-time surjection $D$ onto TAUT there is a polynomial-time translator $T$ with $`P(T(x))=D(x)`$ for every binary proof $x$.
2. One deterministic algorithm decides $`I_d(i)`$ on every pair, in polynomial time in $i+1$ for each fixed $d$.
3. There are a partial deterministic algorithm $A$ on these pairs and a total computable function $`h(d)\in\mathbb N`$ satisfying both conditions below.

**False approvals.** For each $d$, at most $h(d)$ distinct indices $j$ with $`\neg I_d(j)`$ ever receive an approval. Other outcomes, including divergence, are silent. The bound concerns the entire infinite sequence. Replaying an approval does not change the number of distinct indices.

**Timely approvals.** For every $d$ with $`H_d=G`$, require some polynomial $`p_d`$ such that for every $`i\ge0`$, there are $j,r$ with

```math
 i\le j\le r\le p_d(i+1)
 \quad\text{and}\quad A(d,1^j)\text{ approves within }r\text{ steps}.
 \qquad (1)
```

Neither witnesses to (1) nor clocks for the polynomials have to be supplied. The restriction to copies of $G$ is about the **compiled** producer. A sound original $d$ can generate very different tautologies and need not be complete. An algorithm expressly promised only good inputs could approve everything. Here false approvals on bad inputs remain constrained.

For $`b(\ell)=\lfloor(\ell-1)^{1/k}\rfloor`$ with fixed integer $`k\ge1`$, invariance at exactly $2i$ vertices also works for positive $i$. The largest proof length that fits is nondecreasing, so disagreement persists at every larger even size. Arbitrary spiky budgets require the prefix version in this argument.

## A partial test gives a total one

Statement 2 gives 3 with zero errors. To recover 2 from 3, at stage $r$ of the query for $i$ do the following.

- Run a fixed enumeration of disagreements for $d$ for $r$ steps, starting from scratch. Enumerate word lengths in increasing order and finish each finite test before moving on. If this finds the first bad length $t$, answer whether $i\lt t$.
- Otherwise simulate the approval procedure for $r$ steps at each $`i\le j\le r`$. If **more** than $h(d)$ distinct indices approve, return true. If neither rule fires, go to the next stage.

Every positive decision of the second rule includes at least one genuinely invariant larger or equal bound. This suffices by downward closure. The first rule is exact even when $i$ precedes the first failure.

If a disagreement exists, the first rule has a finite stopping stage dependent only on $d$. For a good description, start with $`r_0=i`$. Given $`r_s`$, use (1) at $`r_s+1`$ to get a new approval beyond all earlier indices, by some $`r_{s+1}\le p_d(r_s+2)`$. A previously halted computation still counts at the later cap. After $`h(d)+1`$ repetitions the rule must fire. For a fixed description this is a fixed number of polynomial compositions. One can majorize $`p_d`$ by a polynomial with nonnegative coefficients. The algorithm just tries stages in order.

Computing $h(d)$ is a one-time cost per query, constant at fixed $d$. A stage runs at most $r+1$ approval simulations and one enumeration, each capped at $r$ steps. Writing the unary inputs, comparing indices, counting and simulating are polynomial in $`1+|d|+i+r`$ and the bit length of the allowance. The sum through the first successful stage is therefore polynomial in $i+1$ per description. No branch of the algorithm needs to recognize globally good descriptions.

## A single system using measured time

Assume 2. On $(d,x)$ let one fixed computation $F$ form the first $i$ with $`b(i)\ge K_d(|x|)`$, where $`K_d(n)=n+1+q_d(n)`$ includes the assignment budget. It runs the inspector at $i$. On approval it runs the same clocked $d$ on $x$ and returns the output. Otherwise it returns $\tau$, the fixed fallback tautology. Invalid descriptions and failed simulations give $\tau$.

Every approval covers $x$ and every shorter proof, because the capacity at $i$ suffices. An overshoot can suppress harmless original outputs on an unsound description. No overshoot can suppress an output of a sound description. By the growth hypothesis the scan is polynomial per $d$, and the same holds for the inspector and the simulated transducer. The time of $F$ includes all these costs, including preparation and writing the output.

Define $U$ on a uniquely framed triple $`(d,x,1^s)`$ by running **the entire fixed machine** $F(d,x)$ for $s$ of its own steps. Return the completed result if it halts by then. Otherwise discard partial output and return $\tau$. Malformed triples also return $\tau$. For example, prefix each of the first two fields by its unary length and a zero, followed by its bits, and check that the rest consists entirely of ones. No unbounded computation on a submitted description occurs outside the cap. This gives one polynomial clock in the total input length for $U$ and soundness on every string.

For a fixed competitor $d$ run $F(d,x)$ to completion while counting its actual machine steps $`s_d(x)`$. Print

```math
 T_d(x)=(d,x,1^{s_d(x)}),\qquad
 |T_d(x)|=2|d|+2|x|+2+s_d(x).
 \qquad (2)
```

A simulation with a step counter has polynomial overhead in the measured run and input. Counting is done by the translator outside the measured machine. There is no recursive timing requirement. For every sound $d$ the equality $`U(T_d(x))=d(x)`$ holds on **every** proof. Substituting a clocked implementation of $G$ proves surjectivity. This proves 1. The padded target simulates the original competitor. Copying proofs between the identical sound functions $`H_d`$ and $G$ would achieve only that narrower task.

## Conversely, where the polynomial-time translator is needed

Assume 1 and fix $P$. We give 3 with zero false approvals. This direction does not need the lower bound on $B$.

Form a propositional formula $`R_{d,i}`$ which is tautological precisely when $`I_d(i)`$ holds. A disagreement certificate is a length $`1\le\ell\le i`$ and a word of that length on which $`H_d`$ returns $\bot$. Use a bounded length field and an $i$-bit field, ignoring bits beyond the chosen length. Ill-formed certificates reject. There is one polynomial verification clock in $`|d|+i+1`$ by clipped powering and capped simulation in [the packing proof](sparse.md). This joint bound avoids treating an unpadded enumeration of arbitrary polynomial clocks as a single polynomial-time computation.

For clarity, unroll that verification for the prescribed number of steps with stationary halting configurations. Use one variable per Boolean gate, with the certificate as free input. Use an implication whose antecedent conjoins the gate equations and whose consequent negates the acceptance bit. A consistent assignment exists uniquely at each choice of input bits by gate order. Thus any false instance of the implication gives an actual disagreement, and every disagreement gives a false instance. Using local variables avoids formula expansion of shared gates. The construction time and the binary formula length, including gate indices, are polynomial in $`|d|+i+1`$.

For each fixed good $d$ there is a competitor that returns $`R_{d,i}`$ on $`1\,1^i`$ and returns $G(x)$ on $0x$. Use $\tau$ elsewhere. It is onto and sound because this $d$ is good. No recognition of goodness is required to construct a description. On a bad $d$ this competitor need not be sound, and we never invoke p-optimality on it.

Use one uniform approval procedure. At stage $s=1,2,\ldots$ simulate each of the first $s$ binary program codes in length-lexicographic order on $`1\,1^i`$ for $s$ steps. For every completed result $y$, check the **string equality** $`P(y)=R_{d,i}`$. Approve only on equality. Soundness of $P$ prevents false approvals, regardless of what programs were tried. At a fixed good $d$ one program computes a p-translation of the competitor just defined. Its index is constant, and its time is polynomial in $i+1$. The first stage covering both costs therefore suffices. Through that stage there are polynomially many trials, each with polynomial cost including simulation, checking $P$ and comparing the output. This gives (1) with $j=i$ after increasing the polynomial to pay for the search. Existence of short proofs in $P$ alone would supply no such program. The [mass comparison](mass.md) gives the separate length obstruction for one specified pair of complete systems.

This closes the equivalence. With [Chen and Flum, Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) and the [program's two-query conversion](../../../../../../STATE.md), it also recovers the bounded order inspector for the indicated least fixed-point logic. The reduction by itself supplies neither a successful general inspector nor an impossibility theorem.

## Two adversarial tests

### Finitely many mistakes without a computable allowance

Take the uniform procedure that approves at $i$ if there is no disagreement through word length $`\lfloor\log_2(i+1)\rfloor`$. This truncated inspection tests fewer than $2(i+1)$ nonempty binary words, each in polynomial time. It approves at **every** bound on good descriptions. If the first bad word length is $t$, its falsely approved indices are exactly

```math
 t\le i\le 2^t-2,\qquad \text{count}=2^t-1-t.
```

Thus merely allowing some finite number of mistakes per description gives an unconditional construction. At arbitrarily large first failures $t$, even querying every index from $t$ up to a fixed polynomial in $t$ can give only approvals. This test is unsafe as a direct gate.

There is no computable upper allowance for this procedure on all descriptions. Given a machine $M$, produce a sufficiently clocked transducer returning $\bot$ exactly when $M$ halts within $`|x|`$ steps on blank input, returning $\tau$ otherwise. The simulation bound is explicit. If the halting time is $u$, its first erroneous proof length is $u$. The first bad word exists by growth of $B$, and $`t\ge1+K_d(u)\ge u+3`$ because $`b(t)\le t-1`$. Thus the count above is at least $u$. Computing a valid allowance and running $M$ that long would decide blank-input halting. This argument separates the **guarantees on tests**. It does not prove that no other test has a computable allowance.

### A translator family with no computable exponent bound

Use a decidable family of tagged descriptions $`d_M`$ of the same baseline $G$, with an unused copy of the code of $M$ and a supplied sufficient clock. Even with one fixed target, the following translations expose the problem. Let a target $V$ read a framed pair $`(x,1^s)`$ and output $G(x)$, using $\tau$ on malformed pairs. For $`n=|x|`$, simulate $M$ on blank input for $n$ steps. If it halted at $u$, set $`s=(n+2)^{u+1}`$, otherwise set $s=1$. Print the pair. These translations are computed by one procedure and preserve the exact formula. For each fixed $M$ they take polynomial time. Any computable map giving even a valid asymptotic polynomial **degree** for these output lengths would bound $u+1$ whenever $M$ halts. Again this would decide halting.

Accordingly (2) charges actual time and never requests such a degree. The same delay can be inserted into $F$ on these tags before measuring its runtime, without changing its value or its per-description polynomial guarantee. The example concerns a specific family. The target $V$ also admits trivial translations on these copies. It gives no separation between existence of p-optimal and effectively p-optimal systems, whose latter definition requires both code and a bound as in [Chen and Flum, Definition 22](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=10).

## What a larger query can repair

There is an alternative exact formulation using only the preceding **fixed, fallible** logarithmic test. Call its answer $`A_0(d,j)`$. Ask for a single algorithm that prints $`1^{J(d,i)}`$ in polynomial time per $d$, such that

```math
 J(d,i)\ge i,\qquad A_0(d,J(d,i))=\text{approve}\ \Longrightarrow\ I_d(i).
 \qquad (3)
```

This too is equivalent to statements 1–3. Indeed, such an algorithm followed by the logarithmic test gives zero false approvals and always approves on good descriptions. Conversely use the exact inspector first. If $`I_d(i)`$ holds, print $i$ ones. Otherwise enumerate the first bad word length $t$ and print $`\max(i,2^t-1)`$ ones. The logarithmic test then reaches $t$. Only a bad description ever pays for enumeration or inflation, and for that description $t$ is fixed. In particular one can require $`J(d,i)\le i+C_d`$ and even equality with $i$ except at finitely many indices per description.

Three different costs become visible here.

- **Length alone is unconditional.** Without a time limit use finite exhaustive inspection first. The same rule attains the additive bound, but this supplies no polynomial-time translator.
- **Computing the adjustment in time** polynomial per description is precisely the equivalence above. It suffices to return a unary index, with no proof string or falsifying assignment required of this algorithm. The rule from exact inspection is pointwise least. For a bad $d$ it changes precisely the false approvals of the logarithmic test. At each of these indices, any reliable query must reach the first rejection at $`2^t-1`$. The least rule changes only a finite interval, whose size has no computable upper bound in $d$.
- **A computable polynomial bounding the adjusted length at every input is impossible**, even without the time limit. At the first bad length $t$, (3) requires $`J(d,t)\ge 2^t-1`$. Given a proposed computable majorant $`C(d)(i+1)^{k(d)}`$, compute a threshold beyond which $`2^i-1`$ exceeds it forever. For example, search beyond $4k(d)+4$ for the first strict crossing there. The ratio of successive polynomial values for positive $C(d)$ is at most $`\exp(k(d)/(i+1))\lt2`$, while that of $`2^i-1`$ exceeds two. Such a threshold would bound every finite first error and hence the blank-input halting time in the construction above. This rules out a computable constant in the additive bound. The degree alone can still be one.

Thus the additive allowance can depend noncomputably on the description even though the output length eventually equals the input index. Insisting on a computable polynomial for this particular adjustment would destroy the comparison independently of the existence of p-optimal systems.

## Proof and verification scope

[Guard.lean](Guard.lean) formalizes the finite stages, their correctness and their polynomial **stage bound**. The parameters are one downward-closed predicate, timed approvals and an exact first-error stream. For the error allowance, `guarded` counts distinct approvals in $`[i,r]`$ by time $r$. The list containing all erroneous indices occurs only in a proof premise. Approvals persist at larger time caps. `guarded_frequent` proves the composition bound, `exact_with_allowance` combines it with stopping on the first error, and `gate_sound` and `gate_translates` check the fallback and preservation rules. The simple decision procedure above directly checks the filtered answer at $i$. The Lean schedule also permits the same filtered answer at a larger index through $r$, which is safe by downward closure and costs at most an additional polynomial factor.

Run from the repository root with the [pinned toolchain](../../../../../../../../lean/lean-toolchain).

```sh
cd lean
"$HOME/.elan/bin/lean" -j1 ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof/Guard.lean
```

Lean 4.19.0 reports `propext` and `Quot.sound` for `run_correct` and `gate_sound`. The other five printed declarations also use `Classical.choice`. The construction of machines, time per stage, coding, (2), (3), the computability arguments and the converse using $P$ are hand proofs. No inspector or independent review is supplied.

Run `python3 -B guards.py` in this directory. [The finite checks](guards.py) covered 40,824 queries with supplied first errors and 17 with sparse timely approvals. Counting a repeated false approval once prevents the deliberately underbudgeted false accept. The first fourteen test thresholds require 32,647 changes in total, each with the least corrected index calculated in (3). These are small models, separate from the [path and padding controls](adverse.py).

## Comparison and decision

[Chen, Flum and Müller, Bulletin of the EATCS 138 (2022), PDF pp. 5–7](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5) already have a soundness check with unary fuel, the proof-system implication, and the pair-order trick. [Chen and Flum's author text](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf) supplies the numbering used here for Theorems 3 and 7, Proposition 12 and Definition 22. Compare the [2010 proceedings record](https://doi.org/10.1007/978-3-642-14162-1_27) and [2012 journal article](https://doi.org/10.1145/2339123.2339124). Only the link back to the specific full logic uses their published equivalence. The proof above directly relates the restricted test to time translation. The distinction under test is a partial, sometimes wrong check on sparse perturbations of a single complete system, with exact recovery by a clock-free search for enough different approvals. No credit for a new general equivalence or a new qualitative mass separation is intended.

I compared the [program search](../../../../../../../2026-12-27-uniformity-transport.md), shared program records and semantic search for proof translation, bounded soundness and p-optimality, and checked the author texts. The historical search reported stale vectors. S2AG CS dated 10 November 2026 linked two and three citing records respectively for the two DOI entries, but no outgoing references. The arXiv supplement reached 25 December 2026 and Crossref-to-arXiv covered July 2026. External searches on finite errors and effective p-optimality and these partial snapshots leave priority open.

**Decision.** Keep the restricted equivalence as a candidate for independent checking. A useful next test is to bound the number of wrong approvals locally in intervals instead of over an entire description, while keeping the time in (1) and the same soundness requirement for the resulting system. Counting needs a guaranteed interval containing strictly more timely approvals than that local error budget. A mere eventual promise or the binary-to-unit obstruction does not supply this inequality.
