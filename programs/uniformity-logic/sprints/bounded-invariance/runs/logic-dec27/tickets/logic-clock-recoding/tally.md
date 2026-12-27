# What an unrestricted unary caller must still preserve

CLOCK · [basic interfaces and notation](literal.md) · candidate

Let $`R_{\mathrm E}`$ ask for an effective recoding of **deterministic clocked predicates**. The input to the compiler is a binary program $P$ and an integer $`c\ge1`$. At index $i$ use acceptance on $`\sigma(i)`$ within $`2^{c L(i)}`$ transitions. The output is a promised two-head verifier and a unary map as in $R$, taking this entire index set onto its raw accepted lengths. Define $`R_{\mathrm{NE}}`$ similarly with nondeterministic $P$. Let $`\mathrm{Tally}(\mathcal D)`$ denote languages of strings of ones in class $`\mathcal D`$, measured in the **unary** length.

```math
 R\ \Longleftrightarrow\ R_{\mathrm{NE}}\quad\Longrightarrow\quad R_{\mathrm E}\ \Longleftrightarrow\ \mathrm{Tally}(\mathrm E)\subseteq\mathcal S .
```

In particular if $`\mathrm E=\mathrm{NE}`$, then $R$ itself is equivalent to this tally inclusion. The same arguments work relative to a common charged oracle when the three clock interfaces are available with charged oracle queries. No degree is supplied by the recoding compiler.

For the first equivalence, turn the clocked test into the literal blank timer on $i$, then compose the returned map with that timer. In reverse, a fixed blank description admits a clocked nondeterministic exact simulation with effective constants. The timeout can include binary conversion and simulation. Under $`\mathrm E=\mathrm{NE}`$ fix a deterministic machine and bounds for the [single universal language](literal.md#one-universal-source-and-one-universal-decider). Specializing its prefix likewise gives the compiler inputs for $`R_{\mathrm E}`$.

## Necessity by two separated counts

Fix a tally language with deterministic time $`2^{a(n+1)}`$ and let $`b_n`$ be its bit at $`1^n`$. For $`k\ge1`$ write $`C_k=\sum_{n=0}^{k-1} b_n2^n`$. We construct one clocked predicate which transmits $`C_k`$ and $`2^k-1-C_k`$ by the **numbers of distinct positive indices** in two separated blocks. Repetitions of accepting paths would be useless.

First suppose its returned map satisfies $`i\le F(i)\lt(i+2)^d`$ with a known $`d\ge1`$. Choose $`Q=2^h\gt3d`$ with $h$ the least positive integer that works. At scales $`q=Q^j`$ for $`j=0,1,\ldots`$, use only indices $`2^q\le i\lt2^{q+1}`$. For even $j$ put $k=q$ and accept the first $`C_k`$ indices in the block. For odd $j$ put $`k=q/Q`$ and accept the first $`2^k-1-C_k`$. Reject everything else. For each block all its images lie in the half-open interval

```math
 [2^q,2^{Qq}),\qquad
 F(i)\lt (2^{q+1}+1)^d\le2^{3dq}\lt2^{Qq}.
```

These intervals are adjacent and disjoint. The counts are exact because the map is injective and there are no extra accepted lengths.

**Obtaining the spacing without a degree bound.** For positive $i$, take $`q=\lfloor\log_2 i\rfloor`$ and handle $`q=0`$ by rejection. At that scale, approximate $d$ by the maximum of 1 and the following samples. For each $`z\le q`$, run the compiler on this very clocked description and its output map on $`1^z`$ for at most $q$ total simulated steps. Ignore incomplete samples. For each completed unary answer use the least positive $e$ with $`F(z)\lt(z+2)^e`$. Use the resulting estimate to compute $Q$, test whether $q$ is a power of $Q$ and apply the block rule with the computed parity. Reject zero. This is one common estimate for the whole block. No compiler, map or degree computation is awaited indefinitely.

Here are the details ensuring the description exists. Use a fixed effective program constructor $`D(p,c)`$ whose binary program on input $x$ runs program $p$ on $`(p,c,x)`$. It can print fixed arguments and enter a fixed universal interpreter. Take $p$ to implement the preceding rule, forming the description $`(D(p,c),c)`$ from its first two arguments when setting up the bounded experiments. Actually use $`(D(p,c),c)`$ as compiler input. This involves copying finite strings. It never requires the compiler to return its own source or to supply a bound on its running time. In particular, even a compiler that examines the clocked predicate gets an ordinary valid description.

For fixed $p,c$, the experiments and arithmetic take polynomial time in $`q+1`$ with constants depending on the description. Use a step interpreter of fixed polynomial overhead in program size and simulated steps, including output. The bit calculations take $`2^{O_a(q+1)}`$ time by running the given tally procedure at most $q$ times, always at arguments below $q$. This exponent can be bounded **independently of $c$**. Constructing and copying $`D(p,c)`$ costs a constant depending on $c$, and the experiments always cut off at $q$ even if the compiler uses $c$ in its own exponent. Since $`L(i)\ge q+1`$, choose a sufficiently large fixed $c$. The outer timeout is harmless for all sufficiently large blocks. It can only change finitely many earlier indices.

The chosen description now has a single total returned program. Its completed sample exponents are bounded integers because of the unary polynomial clock. Their maximum over all $z$ is attained at a finite input. That experiment eventually finishes within $q$, hence the estimate stabilizes at a valid global $d$. After finitely many blocks the rule is exactly the fixed spacing construction. Images of exceptional indices are finite in number and eventually below the intervals used. A learner need never recognize stabilization.

**Reading the bits.** On unary length $n$ use the first even scale $`k=Q^{2r}\ge n+1`$ past a fixed sufficiently large threshold. Take final $Q$ and this threshold as constants of the recognizing machine. Thus $`k=O(n+1)`$. Guess $`0\le C\lt2^k`$. Require at least $C$ distinct accepted lengths in $`[2^k,2^{Qk})`$ and at least $`2^k-1-C`$ in $`[2^{Qk},2^{Q^2k})`$. Guess increasing lists, checking each entry by the [interval simulation](literal.md) and keeping just the last entry and counters. Both lower bounds can hold precisely for $`C=C_k`$. Read bit $n$. All arguments and counters have $`O(n+1)`$ bits. At most $`2^k`$ sequential certifications, each with single exponential time and reusable quadratic space, fit the same two bounds on all branches. Requiring powers of two alone without ensuring separation from the next occupied block would not justify these counts.

The same proof under $R$ handles $`\mathrm{Tally}(\mathrm{NE}\cap\mathrm{coNE})`$. For each of the $k$ bits choose a side and verify it with its clocked nondeterministic test before using the vector. Exactly the true vector has a joint accepting path.

## Sufficiency by routing accepted indices in order

Assume $`\mathrm{Tally}(\mathrm E)\subseteq\mathcal S`$. A useful consequence is that for **any** fixed deterministic single exponential predicate on binary strings one can certify its exact census over all strings of length at most $k$, for $k$ a power of two, in time $`2^{O(k)}`$ and space $`O(k^2)`$. The census has at most $`k+1`$ bits. Encode bit $j$, for $`0\le j\le k`$, at unary length $`2k+j`$. The intervals for distinct powers are disjoint. Enumeration gives a tally predicate in $`\mathrm E`$. Use the hypothesis for both the tally predicate and its unary complement. Each guessed bit can be certified in turn, reusing the work tapes. Reject invalid encodings. Padding a pair of arbitrary comparable integers by their usual pairing function could instead have cost quadratic **input length**.

For an effective compiler obtain all needed block censuses from **one** such tally language. Index the pairs $`(P,c)`$ by positive integers $a$ with $`2^a\ge\max(c,|P|+1)`$, using for instance a leading one and a self-delimiting explicit code as binary digits of $a$. For powers of two $`k\ge1`$ put $`N=2^k`$ and use consecutive blocks

```math
 I_1=[0,2),\qquad I_k=[2^{k/2},2^k)\quad(k\ge2).
```

Let $`b_k`$ be the number of accepted indices in $`I_k`$ under this clocked deterministic program. Encode bit $j$ of $`b_k`$, $`0\le j\le k`$, at unary length $`2^a(2(2k+j)+1)`$. Recover $a$ by removing powers of two and recover $k$ from $`2k+j\in[2k,3k]`$. Reject all malformed codes. Enumeration takes $`2^{O(k+c(k+1)+|P|)}`$ steps using a fixed interpreter with polynomial overhead. This is single exponential in the displayed unary length with an absolute constant. Fix simultaneous deciders and bounds for the tally bits and their unary complements once. For each description, all these unary lengths are at most an effective constant times $`k+1`$.

Within $`I_k`$ let $`r_i`$ count the accepted indices strictly before $i$ in that block. Use the intermediate map

```math
 H(i)=4N^2+2N r_i+
 \begin{cases}
 2N & i\text{ accepted},\\[0pt]
 i+1 & i\text{ rejected}.
 \end{cases}
```

On unary $i$ compute $`r_i`$ and the current bit by enumeration. Since $`N\le(i+2)^2`$, even the full cost with output is polynomial per description. Rejections between consecutive acceptances have strictly increasing offsets in $`[1,N]`$. Each acceptance takes offset $`2N`$ and increments the rank for later indices. All block outputs are in $`[4N^2,6N^2]`$ and the next block starts at or above $`4N^4`$. Thus $H$ is strictly increasing on all indices, including when a block has no acceptances.

The intermediate target consists precisely of

```math
 4N^2+2Ns,\qquad 1\le s\le b_k.
```

It has a simultaneous decider with effective constants. On a binary argument find the only possible block by the disjoint bounds, check the form and certify $`b_k`$ by the fixed pair of tally procedures. Powers with $k$ larger than the argument's bit length cannot fit. This uses no membership information about individual indices. Use items 2 and 3 of the [literal comparison](literal.md) on the intermediate predicate and compose their maps after $H$. This gives exactly the required promised verifier, including empty or finite spectra. The caller has paid for the individual ranks in unrestricted work space.

The necessity proof depends on effectiveness of the compiler. The sufficiency proof needs deterministic access to the individual **source** bits for computing $H$. Applying it to arbitrary nondeterministic predicates without that access would assume an additional collapse.
