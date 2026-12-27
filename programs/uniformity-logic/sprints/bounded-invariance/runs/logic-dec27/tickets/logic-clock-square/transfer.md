# Exact and inclusive inspection at squared logarithmic distance

CLOCK · comparison for [the exact schedule](square.md) · candidate

**Decision.** Accept the exact-length transfer of SYNTH for one fixed machine **on the eligible spectrum**. Reject a direct transfer from unrestricted acceptance times to this cap. The guarded suffix remains sufficient in its original checked-root setting. It cannot replace either the prefix payment or the time digits of the square-log schedule. The decisive example is the 63-step right-moving run in [the adverse cases](square.md#adverse-cases-and-replay). The comparison leaves the affirmative answer unchanged. The fixed-description transfer below applies to simultaneous exponential time and quadratic space.

## Three inspection conventions

Let $`h(m)=\lceil\log_2(m+2)\rceil`$. Use the machines, positions and legal halts of [the forward proof](square.md). Keep the [hour-one report](../../reports/2026-12-27-064540-hour-01.md) conventions.

| Family | Which sizes count? |
|---|---|
| $`H_2`$ | An accepting time $t$ with at most $`c h(t)^2`$ cells visited on each tape by that run |
| $`W_2`$, including the unit case $`U_2`$ | An accepted word length $m$ with a successful run of peak distance at most $`c h(m)^2`$ on that word |
| Unit promise | An accepted word length of a supplied automaton whose every run stays within $`h(m)^2`$ on every input of length $m$ for all $m$ |

A description in the first two rows includes its positive multiplier where applicable. For each row, **inclusive** asks if some counted size is at most the unary bound. **Exact** asks if the bound itself counts. Require one algorithm polynomial per fixed description on its domain. No recognition of the promise or computable exponent is assumed.

A promised inclusive procedure alone suffices to decide inclusive $`H_2`$ by one query through $`G(n)`$. The compiler always produces a promised description, so it also reduces to checked $`U_2`$ and $`W_2`$. More strongly, it maps the **entire set** of qualifying times onto the raw accepted lengths. Thus an exact procedure gives an exact procedure. This is a different assertion from inferring exact answers from inclusive answers. Sizes $`\{1\}`$ and $`\{1,2\}`$ give identical inclusive replies.

The [hour-one argument](../../reports/2026-12-27-064540-hour-01.md) needs only a loose horizon and global soundness for the checked problems. It can repair a positive answer by finding the least eligible witness, a finite cost for a fixed description whenever used. This is the reasoning of [Chen and Flum, Proposition 6, pp. 8–9](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=8). It does not imply that the translated query itself has the right answer. Here both directions below have exact images, so preserve both inclusive polarities without that correction.

## Why the two earlier shortcuts stop

**Suffix.** [SYNTH, guarded cutoff](../logic-synth/cutoff.md), `69d3d02bf619baa3edf6d16fbd88c5539470ea12`, starts from the launch prefix with $`b(2t+2)`$ gap and adds an $`8b`$ guard. It then allows an arbitrary suffix, relying on the actual length check. Under its stated prefix conditions and root cap the minimum legal length calibrates inclusive inspection. A successful prefix can also be extended to later lengths. The [original review](../logic-check-heads/review.md) at `891693dccf1ae0b6718f33834b45dce0b98a9944` confirms the old square-root claim with $c=10b$ and successful peak $`2b(t+1)`$. It excludes the present promise and schedule.

At the new cap a length $m$ polynomially bounded in $t$ permits only $`O(\log^2(t+2))`$ distance. Even the pre-guard linear gap is too large for arbitrarily late times. A truncated word ending at the old prefix already breaks the promise on such histories. Take a machine with unrestricted stays and legal stops to realize them. This is the linear-gap premise of [the earlier criterion](../logic-clock/caps.md). Shrinking the rows alone would still leave suffix collisions, and sizing them by a padded horizon would still admit the wrong source space. The protected schedule pays for each growth, fixes width by the final source count, and rejects any suffix.

**Exact time.** [SYNTH, exact queries](../logic-synth/queries.md) at `909740c40a771055f8dc08c8f2bb6867b0074314` invokes [Chen, Müller and Yokoyama, section 3.2, equation (2)](https://arxiv.org/pdf/2211.06121v1#page=10). Their exact-time coding supplies no per-tape square-log guarantee. The counted SYNTH revision `d91c3f54d1cefa8b5bd9fd57161531cd0f215f97` uses $N$ unary marks at time $`2N+3+(N+2)^d`$. Even the timer alone violates the required space eventually for every fixed multiplier. More generally, adding one tape moving right each tick preserves all unrestricted accepting times while destroying eligibility at all sufficiently large times. A smaller timer repairs only the timer cost. The recognition procedure itself must fit too.

## Exact return from checked lengths

Here is a clock for the needed simultaneous bounds. It applies also to the one-machine question below. Compare the overflow sweep in [PROOF, exact synchronization](../logic-proof-space/windows.md#exact-synchronization-with-a-unary-query) at `c4c2679cc99ca67bdfe79bdb3ba84d33a0e1bb28`. That construction obtains strictness from a variable-duration prefix of increments. We guess the bits directly and use a second countdown.

Let a fixed nondeterministic procedure on binary $`N=m+1`$ have a known time bound $`K(m+2)^a`$ and use at most $`K h(m)^2`$ cells per tape, including its input and the origin. Take $`K,a\ge1`$ integral, covering setup. Write $`j=h(m)`$. Choose $`d=a+\lceil\log_2(K+1)\rceil`$. Then $`2^{dj}\gt K(m+2)^a`$. A blank-input machine can have accepting times **exactly**

```math
\{T_d(m):\text{the procedure accepts }m+1\},\qquad
T_d(m)=2j+3+(2j+2)(2^{dj}+m+1).
```

1. On two tapes simultaneously write a left marker at zero and move right. Guess the same $j$ bits on both, low bit first, one per rightward move. Allow the end choice only just after a one. Tag the first digit. Write a right marker and move left, move left over all digits, then spend one stationary transition at the left marker. This uses $`2j+3`$ steps. A branch writing forever never accepts. Every positive numeral has exactly its own digit count.
2. On the timer tape each digit cell has a separate initially zero field of $d$ bits. Starting at the left marker, move right, add one to the fields in radix $`2^d`$ over all $j$ cells even if carry clears early, move left at the right marker and return across all $j$ digits. The first-digit tag identifies the final leftward transition. Each sweep costs $`2j+2`$ steps. First overflow occurs at sweep $`2^{dj}`$ and completes the return as usual.
3. In parallel run one procedure transition per timer transition of this first stage, on its own tapes with the other copy of the numeral. Store any acceptance and idle on halt. The strict majorant leaves time to latch the result. On the timer tape run the same sweeps on the original binary field, subtracting one each time. A flag for any nonzero result bit detects the last subtraction. On the final leftward transition of sweep $N$ of this second stage, accept exactly with the stored bit. There is no earlier accepting state. All parallel controls are fixed finite products.

The map is strictly increasing even within a common bit length. It is polynomial per description since $`2^j\le2(m+1)`$. Its unary output is computable within that cost. Each timer tape visits $`j+2\le3j^2`$ cells. With $`c=\max(K,3)`$ every accepting computation is eligible since $`T_d(m)\ge m`$. This uses an effective bound for the particular procedure being timed, independent of any unknown inspector runtime.

For $`W_2`$ take the procedure to simulate its fixed automaton on a guessed word of length $m$. Retain the closed interval between the **named** heads as in [SYNTAX](../logic-syntax/windows.md), `d82e3f1942a550a52b7d4d6df2f439d3c0711b50`. Keep the actual positions, use the prescribed markers, retain every overlap and guess each newly exposed internal bit once. Both interval endpoints are nondecreasing, so a discarded position can never be seen again. Unvisited bits have arbitrary completions. Check the distance at every configuration, including the accepting one. Stop after the finite configuration bound $`|Q|(m+2)^2`$ transitions for state set $Q$. A repeated configuration on the reconstructed word cannot lead to a later first acceptance.

Binary counters for positions, steps and cap computation reuse $`O_A(j)`$ cells for a fixed description including the multiplier. The interval takes at most $`c h(m)^2+1`$ symbols. Shift or copy on prefixes at the origin, charging all visits. This gives effective constants as required. For instance, bounded scans and schoolbook integer operations cost a fixed polynomial in the stored prefix length per simulated step. Bounding the prefix by a description-dependent multiple of $`(m+2)^2`$ and multiplying by the configuration bound yields a computable majorant. Include binary input processing in it. The resulting blank machine and its new multiplier depend just on the checked description. Thus its eligible times are precisely the image under $`T_d`$ of that description's checked spectrum.

A unit checked procedure works on the promise by restriction. A promise procedure works on arbitrary checked descriptions by the return followed by $G$, always querying a promised automaton. These translations make the three rows equivalent for **inclusive inspection**, and separately for **exact inspection**. They do not assume a procedure in either row. A promise with a supplied arbitrary multiplier works the same way.

## One fixed description for the restricted transfer

Define $`\mathcal C`$ on binary inputs of length $n$ by a **single** nondeterministic multitape machine per language with both bounds on every branch,

```math
\text{time }2^{O(n+1)},\qquad
\text{space }O((n+1)^2).
```

There exists a single promised automaton $`A_*`$ with the following equivalences. The input bound for the first two columns is unary. A uniform procedure has one algorithm polynomial per fixed description. For recognition, measure the shortest accepting computation on positive instances and require no false acceptance.

| Property at $`A_*`$ | Equivalent uniform property for the three families above | Equivalent inclusion |
|---|---|---|
| Polynomial-time deterministic exact inspection | Deterministic exact inspection | $`\mathcal C\subseteq\mathrm E`$ |
| Nondeterministic polynomial recognition of exact absence | Recognition of exact absence | $`\mathrm{co}\mathcal C\subseteq\mathrm{NE}`$ |

**Fixed lower test.** Use the universal language with inputs encoding $`(P,x,1^s)`$ that asks whether $P$ accepts $x$ within $`2^s`$ steps while staying in the first $`s^2`$ tape cells. Take $`s\ge1`$, unary lengths and delimiters before each of the two raw bit fields, and reject malformed codes. Restrict $P$ to one one-sided read/write tape over a common fixed finite alphabet, initially holding $x$ followed by blanks. Reject if the input exceeds the space allowance. This restriction matters when $P$ varies. A separate $`s^2`$ allowance for each of an unbounded number of simulated tapes need not fit in quadratic space.

The universal simulator can keep the $`s^2`$ cells, a head position, a state identifier, the description and a binary step count. Table scans and even full tape scans per transition cost a polynomial in input size. The simulator belongs to $`\mathcal C`$. Every language in $`\mathcal C`$ reduces to it with linear output length. For a fixed source, interleave its fixed number of tracks and head flags, including a copy of any input tape, in constant-size codes over the shared alphabet. A bounded number of sweeps per step suffices to collect the read tuple, choose one instruction and apply it on all tracks. This costs linear space in the used prefix and at most a polynomial factor in $`n+1`$ in time. Initial recoding by shifts has the same space and polynomial time. Choose $`s=k(n+1)`$ for a sufficiently large source constant $k$.

Fix this universal procedure once. On input numeral $N$ remove the leading one from its usual binary representation to obtain the universal input $y$. The empty string corresponds to $N=1$. Recovering the bit order from the tape and simulating cost at most a fixed polynomial in $`m+2`$ and a fixed multiple of $`h(m)^2`$ visited cells per tape, since $`m=N-1`$ and $`h(m)=|y|+1`$. Apply the binary timer and then [the square schedule](square.md) once. For the resulting fixed $`A_*`$,

```math
y\text{ passes the universal test}
\quad\Longleftrightarrow\quad
A_*\text{ accepts some word of length }G(T_d(N-1)).
```

Writing that many unary symbols costs $`2^{O(|y|+1)}`$. Thus a polynomial decision algorithm on this slice puts every language in $`\mathcal C`$ in $`\mathrm E`$. A shortest-run guarantee on the complement gives $`\mathrm{co}\mathcal C\subseteq\mathrm{NE}`$ by selecting a polynomial timeout for that one description. The constant need not be learned uniformly.

**Uniform converse.** With an explicit automaton table and **binary** $`m+1`$, joint exact unit checked inspection is itself in $`\mathcal C`$. Apply the interval simulation above. For total input size $r$, the interval has length at most $`r^2+1`$, table lookup costs polynomial time in $r$, and the configuration bound is $`2^{O(r+1)}`$. Unit distance matters here. A multiplier supplied in binary need not be small. Either inclusion in the table supplies the respective uniform algorithm on converting back to unary. Use the two exact maps to handle arbitrary fixed multipliers and the machine version. Restriction yields the promised case, which includes $`A_*`$.

The SYNTH finite-query argument therefore gives a precise restricted implication. A deterministic reduction from exact inspection on $`A_*`$ to truthful inclusive queries on only finitely many descriptions, with polynomial work including query writing, would imply $`\mathcal C\subseteq\mathrm E`$. Hardwire each least counted size or the empty case and answer the queries by comparison. For a promise target require legal queries. Conversely that inclusion supplies the decision procedure without queries. This does not prove $`\mathrm E=\mathrm{NE}`$. The missing unrestricted step is a suitable simulation of the universal unrestricted language at the same simultaneous bounds, or a different reduction. No separation or equivalence with unrestricted bounded halting follows here.

## Scope and attribution

The [binary timer replay](sweeps.py) ran with `python3 -B sweeps.py`. It counted 3,393,430 transitions over 860 branches with early, terminal, absent and late signals. A further 1,280 endpoint comparisons including repeats checked dyadic boundaries. The procedure's output was a supplied signal in this test. The simulations and class implications are hand arguments. In the [Lean check](Schedule.lean), `alignment` and `growth_prefix` additionally verify the two head positions for completed growth and the cap for every bit prefix of those moves. They assume the previous timer phases and starting alignment. Connecting the stream checks to that schedule remains a hand invariant.

The [Dawar–Kopczyński paper, p. 5](https://lmcs.episciences.org/4050/pdf#page=5) explicitly considers simultaneous nondeterministic time and space on binary representations in spectrum problems. [Durand et al., Theorem 5.5 and Corollary 5.6](https://webusers.imj-prg.fr/~arnaud.durand/papers/DJMMbsl11.pdf#page=25) describe the classical unrestricted first-order spectrum and complement comparison. [Ibarra and Tran, section 7](https://doi.org/10.1016/j.tcs.2012.04.006) treat finite synchronization bounds. [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5) give the adjacent history method. These are antecedents for the representation, resource and simulation questions. The specific comparison to audit is the exact eligible spectrum with an all-input, unit, length-dependent cap and the fixed-description consequences above.

The published project index, academic title and citation searches and public text searches used multihead synchronization and distance, tally languages, simultaneous time and space, and spectra. The local index includes S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 with metadata through 25 December and July 2026 Crossref–arXiv links. Several reference lists were empty. Priority and independent verification remain open.
