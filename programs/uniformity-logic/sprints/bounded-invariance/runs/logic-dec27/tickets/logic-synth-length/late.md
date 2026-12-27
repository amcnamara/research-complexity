# A late first error can force a noncomputable dependence on the description

**Test of both directions.** Fix the [complete branch](https://github.com/amcnamara/research-complexity/blob/79a3d2e5a899923a6b2e4859ec1953f2d94ee06e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof/sparse.md#source-and-costs) with explicit padding for all truth-table rows. There is an effective family of stationary-head producers and **one** polynomial-time target $`V_*`$ that even translates every globally sound member of this family efficiently. Nonetheless for this target there is no computable choice of polynomial bounds for the shortest proofs needed on the finite clean prefixes of the unsound members. The effect can be forced by the **bits of the proofs themselves**.

## A machine with a late eligible stop

Let $e$ code a deterministic blank machine. For noncodes take a machine that never halts. If $e$ halts, write $s$ for its halting time, possibly zero. Build a deterministic blank machine $`M_e`$ which runs $e$ step for step and writes a zero digit on a dedicated tape at each step, moving its head one place right. If $e$ never halts it never accepts.

On halt write one more zero digit and advance, write a delimiter and move left, and return over the remaining $s$ cells to the marked origin. Mark the first digit when writing it, including the case $`s=0`$. The prefix has cost $`2(s+1)`$. Starting at the origin, increment the $`s+1`$ little-endian digits with full sweeps, including a full return and a stationary tick even at overflow. This is [the same counter convention](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/windows.md#exact-synchronization-with-a-unary-query) with one bit per digit. Accept on the final tick. The only accepting time is

```math
v(s)=2(s+1)+(2(s+1)+1)2^{s+1}.
```

No tape visits more than $`s+2`$ cells. Since $`v(s)\ge2^{s+1}`$, $`L(v(s))\ge s+2`$, so the actual-time cap holds even with $`c=1`$. In particular $`s\lt v(s)`$. No computable function of the description can bound all finite first stops in this family. Such a bound would bound $s$ and decide deterministic blank halting.

## A stationary candidate

Define a canonical formula $`T(e,m)`$ as the negation of a conjunction of unit clauses in this order.

1. Put both $`X_0`$ and its negation in separate units.
2. Encode $`1^{|e|}0e1^m`$ by further units on $`X_0`$, with positive sign for one and negative sign for zero.
3. Append positive units on $`X_1,\ldots,X_r`$ in order, where $`r=(m+1)L(m)`$.

Use the pinned binary syntax. First read two units, then signs up to the first nonzero name. This recovers $`e,m`$ uniquely by the self-delimiting header. The formula is a tautology because of the contradictory units. It differs from the fallback $`\tau`$ even at zero and has at least $r$ distinct names.

At custom length $m$, define $`D_e`$ to print the false formula $`\rho=\neg((X_0))`$ if $`M_e`$ accepts **exactly at** $m$ and $`T(e,m)`$ otherwise. On the empty and complete branches use $`\tau`$ and $G$ as usual. To implement the test, simulate $e$ for at most $`L(m)`$ steps including the initial-state test. If no halt is seen, a later halt cannot have $`v(s)=m`$. If one is seen, compute $`v(s)`$ in binary and compare to $m$. The arithmetic, simulation and output counters use $`O_e(L(m))`$ work per tape. All names are increasing or equal and the number of printed bits is $`O_e((m+1)L(m)^2)`$. Choose effective clock and work coefficients also covering the largest subscript and length zero. The input heads remain stationary on every proof.

The only possible bad custom length is $`v(s)`$. Thus $`D_e`$ is globally sound exactly when $e$ never halts. Up to any unary $n$, finite soundness of $`D_e`$ is exactly $`\mathsf{Abs}_2(M_e,1,1^n)`$. At $`v(s)+1`$ the last length alone is good again.

## The target and the lower bound on this procedure

Let $`V_*`$ have the same empty and complete branches. On $1p$ return $p$ if it is exactly $`T(e,m)`$ for its decoded pair and $e$ has **not** halted through $m$ steps. In every other case return $`\tau`$. Parsing, reconstruction and universal bounded simulation are polynomial in the length of $p$ since $m$ is represented in unary in the signs and $e$ occurs literally. There is no truth test on an arbitrary formula in this custom branch.

This is a total polynomial-time TAUT surjection. If $`D_e`$ is sound, $`1T(e,m)`$ always proves its custom output. This is even a polynomial-time map per sound competitor, and the fixed proofs can be copied. Now let $e$ halt at $s$ and take the **true** absence query $`n=s`$. At the exact index $s$ the producer still prints $`T(e,s)`$, but the target refuses its custom proof. Unique decoding blocks any alternative raw tag. Any proof of that exact string must use $G$, and its length is at least

```math
2^{(s+1)L(s)}\ \ge\ (s+2)^{s+1}.
```

Here the lower bound uses the pinned complete branch, which tests adequate row padding even for a syntactically obvious tautology.

Consider the specific uniform recognizer on codes $e$ and unary $n$ which guesses and checks one $`V_*`$ proof of $`D_e(10^t)`$ for each $`0\le t\le n`$, as in [the converse](bounds.md#from-short-proofs-to-absence). It recognizes exactly the stated absence predicate. If $e$ never halts there are short proofs with a fixed polynomial growth rate in $n$ up to description constants. Otherwise surjectivity suffices on the finite prefix. Any accepting branch on $`n=s`$ has to write the proof bits at index $s$. A purported computable envelope $`a_e(n+2)^{h_e}`$ for the shortest accepting time would imply

```math
(s+2)^{s+1}\le a_e(s+2)^{h_e}\quad\Longrightarrow\quad s\le a_e+h_e.
```

Indeed if $`s\gt a_e+h_e`$, the base exceeds $`a_e`$ and the exponent is at least $`h_e+1`$. Simulating $e$ through the computed bound would decide halting. The same argument rules out any computably selected polynomial majorant for the required witness lengths on **just the finite prefixes**, provided the selector is total on descriptions. Any polynomial with computably supplied integer coefficients can be bounded by such a monomial effectively.

One can take a fixed time degree for this particular family, since the literal formula generation and bounded simulation admit a common polynomial overhead in $`|e|+m+2`$ and the remaining positive slices are finite. The coefficients cannot then have a computable majorant. Individual finite constants of course exist. The simulation guarantee for $`V_*`$ concerns only this family.

## The forward guard on the same example

Give the recognizer of finite soundness the displayed family as its input syntax. The deterministic [branch-checking target](bounds.md#a-deterministic-target-checking-a-branch) releases the complete answer only after accepting the guard through the submitted custom length. At $`v(s)`$ the false output has no successful frame, even with arbitrarily much fuel. At $`v(s)+1`$ the through-bound guard still fails, though the output there is a tautology. Equality on this unsound competitor is not required. On each never-halting $e$ short frames exist at every length, with every guessed bit and the whole computation paid for. The proof does not require a bound computed in advance.

**Scope control.** Removing the target's halting test and accepting every correctly formatted raw tag would give short proofs of the tags unconditionally. Also the tested $`M_e`$ is deterministic, so direct bounded simulation answers its absence question efficiently. The absence of a computable clock above is for this proof-guessing implementation and the stated target. It is no lower bound for alternative recognizers.
