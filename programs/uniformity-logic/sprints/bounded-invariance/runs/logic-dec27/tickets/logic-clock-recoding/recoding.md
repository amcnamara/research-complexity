# Can the caller hide the space cost of exact recoding?

CLOCK · [clock and endpoint](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Yes in a common charged oracle model. The ordinary implication remains open.** Literal polynomial maps give an equivalence. For arbitrary unary polynomial-time maps, a positive range test at a single universal description restores that equivalence. The effective compiler itself supplies an important part of the index recovery argument.

Use $`\mathcal S`$ for simultaneous nondeterministic time $`2^{O(n+1)}`$ and space $`O((n+1)^2)`$ on binary inputs, on every branch. Write $R$ for the [exact compiler](literal.md#interfaces) in the assignment. For each unrestricted blank machine $M$ it produces one deterministic binary two-head verifier $V$ obeying the gap $`\lceil\log_2(m+2)\rceil^2`$ on all words, and a strictly increasing unary polynomial-time $F$ on every nonnegative time. The entire raw length spectrum must be $`B_V=F(A_M)`$ for the exact accepting times $`A_M`$. No layout or multiplicity condition is imposed.

## What follows for ordinary machines

| Premise | Consequence |
|---|---|
| $`\mathrm{NE}=\mathcal S`$ | One effective compiler with literal polynomial maps, hence $R$. |
| A literal recoding even of the [one universal blank machine](literal.md#one-universal-source-and-one-universal-decider) | $`\mathrm{NE}=\mathcal S`$. |
| $R$ | Every tally language in $`\mathrm{NE}\cap\mathrm{coNE}`$ belongs to $`\mathcal S`$. In particular $`\mathrm E\cap\mathcal S`$ is closed under complement. |
| $R$ and a positive $`\mathcal S`$ test for the full range of one recoding of that universal machine | $`\mathrm{NE}=\mathcal S`$. Conversely this equality supplies such a test for **every** unary polynomial-time map here. |
| $`\mathrm E=\mathrm{NE}`$ | $R$ holds iff $`\mathrm{Tally}(\mathrm E)\subseteq\mathcal S`$. |
| $R$ fails | $`\mathcal S\subsetneq\mathrm{NE}`$. This gives no failure of the inclusive inspector by this argument. |

The [literal proof](literal.md) uses the binary interval simulation, a literal blank timer and the forced polynomial tail of the history verifier. The quantifier on compilation is met by fixing one machine and bounds for a universal exact acceptance language. There is no uniform search for an exponent of an arbitrary simulation.

The [tally proof](tally.md) transmits a prefix of unary answers as two complementary numbers of occupied indices. A clocked program samples its **own** compiled caller with bounded timeouts. Its record exponent eventually stabilizes, isolating the two blocks without a supplied distortion bound. The converse for deterministic predicates maps accepted indices in rank order to equally spaced slots. Only block counts survive at the target. Evaluating the caller can take far more than quadratic space on a binary argument.

The [access proof](access.md) recovers the index of $m$ by counting range points below it. If $R$ holds, exact total counts for any $`\mathrm E`$ predicate through dyadic **binary input lengths** can be certified in the simultaneous bounds. A list of that many distinct positives must be complete. This is why **one-sided** range access suffices. Either a direct graph certificate or a certificate identifying inverse images on accepted outputs alone suffices without the tally argument. Without the effective family hypothesis, lifting every isolated instance from positive range tests is equivalent to complement closure of $`\mathrm E\cap\mathcal S`$. Optional holes at widely spaced lengths witness necessity. A separate example hides any $`\mathrm E`$ bit by moving two values of a binary-easy map by at most one.

## Remaining implication and its limits

For an arbitrary exact compiler we have the following unconditional equivalence.

```math
 \mathrm{NE}=\mathcal S
 \quad\Longleftrightarrow\quad
 R\ \land\ (\mathrm E\subseteq\mathcal S).
```

The first missing step under $R$ is to put the caller information for arbitrary binary indices into the simultaneous bounds. The [first recursive oracle](oracle.md) permits full exact recoding and even $`\mathrm E^O=\mathrm{NE}^O`$, while a language in $`\mathrm E^O`$ escapes $`\mathcal S^O`$. Thus the tally totals just described, which are also available there, cannot by themselves justify the lift in a relativizing proof. The [second recursive oracle](first.md) permits exact deterministic inspection and a compiler preserving every inclusive answer, yet excludes $`R^Z`$. These are separate common access experiments. Both charge query writes and visited cells and extend the verifier with the specified query operation. Neither oracle is part of an ordinary two-head claim.

## Through-bound inspection

Use one deterministic algorithm on pairs with a unary horizon, correct everywhere on its specified domain and polynomial in that horizon per fixed description. Take the following existence assertions.

* $U$ is inspection of unrestricted accepting times through the bound.
* $P$ is inspection of accepted lengths through the bound for the promised verifiers.
* $C$ is inspection of lengths with a successful cap-checked word through the bound for an arbitrary verifier. The unit cap suffices. A fixed positive multiplier in the description works too.

There are always implications $`U\Rightarrow C\Rightarrow P`$. For the first use the [checked interval return](../logic-clock-count/return.md) with the [literal timer](../logic-clock-count/literal.md) on the length predicate. It has no other accepting times. Ask one unrestricted question through the timer value at the unary bound. This only needs the effective polynomial time bound of the simulation. For the second restrict the unit check to promised inputs.

Assume $R$ or even just preservation of [all through-bound answers](first.md) by such an effective compiler. Then $`P\Rightarrow U`$. For each $M$ compile once and ask about $V$ through $`F(n)`$. In the exact case strict increase and the full image give

```math
 \exists t\le n\ (t\in A_M)
 \quad\Longleftrightarrow\quad
 \exists m\le F(n)\ (m\in B_V).
```

No invalid promise input is submitted. Compilation has finite cost depending on $M$ alone. The cost to write $`1^{F(n)}`$ is polynomial in $`n+2`$ for this $M$. The inspector cost is polynomial in $`F(n)+2`$ for the one fixed $V$. The composition is polynomial for $M$ without access to either degree. Complement the answer once for through-bound absence. The guarded suffix of [SYNTH](../logic-synth/cutoff.md) illustrates the inclusive distinction at a different checked cap. Extending the same successful word can produce further lengths. For a fixed source the sets $`\{1\}`$ and $`\{1,2\}`$ already agree on every through-bound bit.

Thus under any such forward transfer, $U$, $C$ and $P$ stand or fall together. For ordinary machines [Chen and Flum, Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) connect $U$ to a p-optimal proof system for tautologies, and [their Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) connects this to [bounded order invariance](../../../../../../STATE.md). Failure of $P$ would already imply failure of $U$ by the unconditional direction and would suffice for $`\mathrm P\ne\mathrm{NP}`$. A successful compiler alone supplies no inspector. Failure of a compiler leaves other transfers possible. The oracle experiments concern machines only.

For **exact** inspection, $R$ would transfer a polynomial promised inspector to unrestricted exact time and imply $`\mathrm E=\mathrm{NE}`$ by the single universal source. The binary preprocessing may use exponential space, which is allowed for that conclusion. Conversely $`\mathrm E=\mathrm{NE}`$ suffices for joint exact inspection by deterministic simulation of the joint binary acceptance language in single exponential time, then unary conversion. With only inclusive queries to a finite list of target descriptions at that one universal source, the [SYNTH threshold argument](../logic-synth/queries.md) still applies. Hardwire each least yes length or emptiness. Any polynomial-time exact reduction of this kind would already imply $`\mathrm E=\mathrm{NE}`$, even with free replies. No such inference follows from a procedure preserving the first hit alone.

## Disposition

Retain the [clock](../../../../../../OBLIGATIONS.md) obligation for ordinary arbitrary callers. The next test is whether one can recover positive **point** information on the universal range from ordinary verifier structure beyond the simultaneous upper bound. Mere aggregate counts and the unary time bound survive the first oracle. A separate review should try to falsify eventual spacing in the self-application and the least-changed-level argument under adaptive queries.

[Sources and search coverage](sources.md) distinguish the earlier published results and the unresolved priority question. [Census checks](access.md#verification-of-the-count-arguments) and [resampling checks](oracle.md#checks-and-limits) give replay instructions. Lean covers the listed finite lemmas. The compiler, class and recursive oracle proofs still require independent review. No ordinary class separation or resolution of the endpoint is claimed.
