# What survives arbitrary rereading?

Keep the [competitors, target and length quantifiers](bounds.md). For a nonempty language $Y$ let $`\mathrm{Opt}(Y)`$ assert that some polynomial-time surjection onto $Y$ supplies polynomially short proofs of the exact outputs of every polynomial-time surjection onto $Y$, with a polynomial per competitor. Here $Y$ may differ from TAUT.

Use exactly the [padded language](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/rereads.md#a-single-padded-language-suffices)

```math
\begin{aligned}
Z=\{1^N0F:\ & N\ge1,\ |F|\le N,\ F\text{ is a tautological negated flat CNF},\\[0pt]
 & j\lt N,\ H\lt j+L(N)^2\text{ at every name}\}.
\end{aligned}
```

Keep the binary syntax and maximum $H$ of [the model](bounds.md). Write $`Z_0`$ for the same shape checks without tautologicity. The language $Z$ is nonempty by padding $`\tau`$. A baseline polynomial-time surjection onto it checks the shape and charges a full truth table with explicit extra padding, returning a fixed member on failure.

**Claim.** For each fixed integer $`d\ge2`$,

```math
\begin{aligned}
S_N(D_d)&\ \Longleftrightarrow\ S_N(R)\ \Longleftrightarrow\ N_\infty,\\[0pt]
O(D_d)&\ \Longleftrightarrow\ O(R)\ \Longleftrightarrow\ \mathrm{Opt}(Z),\\[0pt]
N_\infty&\ \Longrightarrow\ \mathrm{Opt}(Z)\ \Longrightarrow\ N_2 .
\end{aligned}
```

These are statements about **length**. They use the [pinned compiler](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/compiler.md) as an actual polynomial-time proof map, then compose its length bound with an existential one. No computation of a short target proof is assumed.

## Why a fixed power suffices

On the same custom proof a rereader can simulate the two named heads, storing the addresses and fetching the two bits separately. Enforce the original clock, gap including the terminal move, visited space and output tests. A successful simulation can be replayed after validation to print the exact answer. Use an enlarged effective polynomial clock and space coefficient for this implementation. It realizes the filtered function including fallback.

Conversely for an $R$ source $A$, encode the deterministic computation of the **filtered** function $`x\mapsto A(1x)`$. The [verified-row construction](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/compiler.md#an-exact-proof-map-at-every-fixed-power) takes a strictly increasing polynomial clock $`T(m)\ge m+2`$ and a canonical width $`W=b(T(m)+2)`$. Use $`T(m)+1`$ rows with a fixed final output tape, repeating a completed configuration as needed. The whole custom length is $`M(m)=W^d`$. The prefix of length $`P=M(m)-(T(m)+1)W`$ is $`1^m0^{P-m}`$. Since $`P\ge W`$, it identifies $m$ even against proper truncations.

The two-head checker inverts the length map using the binary length track, validates the header and initialization, then compares consecutive rows while the heads remain $W$ bits apart. A row used in both comparisons is the same portion of the proof. Check one joint deterministic move and all unchanged cells. Only after the final comparison and end test may the trailer print the verified output tape. Bad lengths, wrong histories and truncations give $`\tau`$. The initial lead and final drain also have gap at most $W$, and invalid lengths can be rejected with zero gap. Counters and serial scans take polynomial time and logarithmic work per fixed source and $d$. The enlarged clock and name budget cover every old name, since $`M(m)\ge m`$. No new meaning is given to a prefix printed by a failed source.

Thus on the canonical custom history $`J(x)`$ the answer is exactly $`A(1x)`$. Outside these histories only $`\tau`$ is returned. The code length $`M(m)`$ is polynomial per description, including all padding. Copy the fixed branches. This proves equivalence for $O$ by composition and for $`S_N`$ by the one increasing through-bound map $`n\mapsto M(n)`$. In particular an unsound source cannot hide an error or move an earlier one past its mapped cutoff.

## Why finite soundness reaches unrestricted absence

For $R$, a blank error machine with no space test can guess the length and **store** the word, evaluate the bounded producer, and refute a well-formed answer using one bit per distinct variable. The [increasing timer](bounds.md#a-single-error-search) gives an exact through-bound query, hence $`N_\infty\Rightarrow S_N(R)`$.

For the converse the [two-output construction](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/rereads.md#arbitrary-rereads-recover-full-finite-soundness) checks, by arbitrary rereads, a whole accepting history of an unrestricted blank machine. At time $t$ use $`t+1`$ rows, a header and $`t+1`$ cell blocks per row, total $`J_M(t)=b_M(t+1)(t+2)`$ bits. Positions through $t$ suffice. Validate start, legal joint choices, every update, final accept and the length including time zero. A constant number of address counters and blocks suffice, since repeated accesses see exactly the same bits. Time including all shuttles is polynomial in proof length. Print $`\rho=\neg((X_0))`$ just for a genuine history and $`\tau`$ otherwise. Both fit the name rule. Soundness through $`J_M(n)`$ is absence through $n$. The history is **external** to the limited work tapes.

This proves the first equivalence. The branch-checking target from [the small-access proof](bounds.md#a-deterministic-target-checking-a-branch) gives $`S_N(R)\Rightarrow O(R)`$. The reverse argument from false histories alone fails. Every sound member of that two-output family is the very same function, giving an unconditional identity proof map for that family. A short-proof promise on the sound members tells us nothing about a history on which an unsound member prints $`\rho`$.

## Why varying outputs give exactly the padded language

**From $`\mathrm{Opt}(Z)`$.** Fix a length-optimal system $U$ for $Z$. One unrestricted TAUT system keeps the empty and common branches and on $1y$ returns just the formula field of $`U(y)`$. For a fixed sound $R$ competitor $D$, compute $`F=D(1x)`$ in full even when it is the fallback. Take

```math
N=(m+2)^{2k}+q_D(m)+|F|+2,\qquad m=|x|.
```

Then $`L(N)\ge kL(m)`$ since $`L(m)\le2\log_2(m+2)`$. Both the name ceiling and the strict retreat rule of $Z$ hold. Produce $`1^N0F`$ on $1x$ in a proof system for $Z$ with the baseline on a separate branch. Its time includes writing all $N$ ones and is polynomial per $D$. The promised $U$ proof $y$ has polynomial length in $`|1x|+1`$. Thus $1y$ proves the unmodified $F$. Empty and common-branch proofs are copied, even if their outputs have unrestricted syntax.

**From $`O(R)`$.** Let $V$ witness it. Define a single $Z$ system that returns $`z=1^N0F`$ on a framed pair $`(z,y)`$ exactly when $`z\in Z_0`$ and $`V(y)=F`$, returning the fixed $Z$ member on any failure. It is sound and onto. Only syntactic shape and equality are tested.

For any polynomial-time surjection $Q$ onto $Z$, strip the padding of $`Q(p)`$ and call the resulting formula $`f(p)`$. It is a tautology. The names are polynomially bounded in $`|p|+1`$, and the retreat is $`O_Q(L(|p|)^2)`$ since the unary padding itself has polynomial length. The [history method](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/rereads.md#one-compiler-for-arbitrary-polynomial-time-outputs) above applies directly to this deterministic $f$. In particular there is a sound $R$ competitor giving $`f(p)`$ on a canonical proof of length polynomial in $`|p|+1`$. The machine encoded in the history can have polynomial work space. The checking producer needs only address counters. The common target supplies some $y$ of polynomial length with $`V(y)=f(p)`$. Framing **the original** $`Q(p)`$ together with $y$ gives exactly $`Q(p)`$ in the single $Z$ system. This charges $`|Q(p)|`$ as well as $`|y|`$. Neither a unique padding for $F$ nor an algorithm to find $y$ is needed.

Finally $`O(R)\Rightarrow N_2`$ by the same stationary reflection family. Whether $`N_2`$ implies optimality for $Z$, or optimality for $Z$ implies $`N_\infty`$, is left open by these arguments.

## Simultaneous bounds for other languages

Equivalently **every** nonempty language $Y$ whose complement has a nondeterministic verifier using polynomial time and $`O(L(n)^2)`$ work cells per tape on a two-way read-only input of length $n$ has a length-optimal system. Both bounds must hold together. A fixed clock and work cap can be enforced if each member of the complement has a single accepting computation within both bounds and no nonmember is accepted. The constants here describe one language verifier. The short-proof recognizers in [the comparison](bounds.md) have no analogous work restriction.

Indeed $Z$ qualifies. Check its framing, syntax, name and retreat bounds, accepting malformed instances of the complement. On a valid shape, guess a single refutation using the live assignment window. This costs polynomial time and squared-logarithmic work in the **full** length including padding.

Conversely use the [supplied-input tableau](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/rereads.md#from-r-to-all-eligible-languages) for that complement computation on $z$. The clock is fixed by $`|z|`$, so an early accepting stop can be repeated to fill it. Use $`O_Y(L(|z|)^2)`$ slots per row for work data plus $`O(L(|z|))`$ bits for the input address. For each possible address and selected transition forbid wrong reads and prescribe the next address bits under that condition. This may print polynomially many clauses, with no separate variable per input cell. The two-row numbering and polynomial padding above give a polynomial-time reduction $r$ with $`z\in Y`$ exactly when $`r(z)\in Z`$. For fixed $U$ the system on $`(z,y)`$ returning $z$ if $`U(y)=r(z)`$ and a fixed $Y$ member otherwise is sound and onto. Compose $r$ with any proof system for $Y$ and add the complete $Z$ branch. The short $U$ proofs then give short pairs. This is the usual downward closure of length-optimality under polynomial many-one reductions.

**Target location.** If desired, the [pinned target compilation](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/targets.md#filter-a-target-before-compiling-it) still puts a common target for these competitors in any one fixed power class. Given a short $V$ proof for a custom answer, include it with the padding $N$ above, filter the output of $V$ by shape and use the canonical history. Its length is polynomial in the source length for the fixed competitor and power. The argument applies to existence of such proofs. The [pinned cut lower bound](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/outputs.md#consequences-of-the-count) already concerns length, so it still obstructs one small-gap target for the two-sweep example. Neither target restriction is imposed in $`O(K)`$.
