# A proof translation formulation of the remaining question

A propositional proof system is a polynomial-time computable surjection from bit strings to tautologies. A translation from $D$ to $Q$ is a deterministic procedure producing a string $v$ from each $u$ with $`Q(v)=D(u)`$. Write $`l=|u|`$. Translation time includes writing all of $v$.

The following existence assertions are equivalent.

1. [The logarithmic degree inspector](clocks.md), equivalently the clock property $S$ there.
2. There is a proof system $Q$ such that for each $D$ there is a translator whose time meets $`2^{O_{D,\varepsilon}((l+1)^\varepsilon)}`$ for every $`\varepsilon\gt0`$.
3. There is such a system allowing translation time $`2^{o(l)}`$ for each $D$.
4. There is such a system with one fixed positive integer $c$ allowing $`2^{O_D((l+1)^c)}`$ for each $D$.

In 2, one translator per competitor meets every indicated bound. In 4 the **same power** applies to every competitor. If it could vary freely with $D$, the ordinary truth-table proof system would always suffice. Output lengths of any given polynomial-time $D$ are polynomial in $l$, hence the truth table of its output and a proof padded to that length can always be written in exponential time with a competitor-dependent power.

The comparisons use deterministic translation as in [Khaniki, Definition 2.3, v2, p. 4](https://arxiv.org/pdf/1904.01362v2#page=4). The uniform translation version of the $`2^{o(l)}`$ scale is discussed [before Theorem 4.2, p. 14](https://arxiv.org/pdf/1904.01362v2#page=14) ([journal](https://doi.org/10.1017/jsl.2021.99)). We specify the input length and quantifiers explicitly. The argument here relates these time scales to the graph test. No bound on translated lengths alone is used as a translator.

## From 1 to 2

Fix the algorithm for $S$. Use a standard truth-table branch to ensure that $Q$ is onto. For example, include a formula and enough padding for exhaustive evaluation, with a fixed tautology on any malformed proof or failed check.

For the simulation branch receive a deterministic program $D$, a word $u$ and two unary budgets $`b,z`$. Run $`D(u)`$ for at most $b$ steps. Require it to halt with a well-formed formula. Build a blank nondeterministic machine $`P_D`$ that guesses a finite input, simulates $D$ to termination on that input and accepts on malformed output or on a guessed assignment falsifying the output. No accepting branch results from a computation that fails to terminate.

Use an effective **fixed** polynomial $p$ such that if this particular $`D(u)`$ completes within $b$ steps with invalid output, $`P_D`$ has an accepting branch by

```math
 t=p(|D|+l+b+1).
```

For example use a fixed interpreter with a hardwired initial string for $D$, unary-delimited guessing, full scans of the transition table and tape contents up to length $`O(|D|+l+b+1)`$ per simulated step, and direct polynomial parsing and evaluation of an output of length at most $b$ under an assignment of at most $b$ bits. Sweeps for one-sided conversion add at most quadratic overhead. The interpreter template, printed description size, exponent and constants are independent of the submitted program.

Run $S$ on the **fixed-for-this-program** description $`P_D`$ through $`1^t`$, for at most $z$ steps. Output $`D(u)`$ only on completed nonacceptance, defaulting to the fixed tautology on every other outcome. Soundness follows from the deadline implication even on malicious or partial programs. All simulation and preparation costs are polynomial in the submitted proof size, since both budgets are unary. This is the padded simulation method of [the proof ticket](../logic-proof/proof.md) at `235c62724940f62a51edc5a2fb3d2424e57edad8`.

Given an actual proof system $D$, the translator runs it to obtain $b$ from its elapsed time. It runs $S$ to completion on the displayed input and records $z$ externally. The answer must be nonacceptance since $D$ is sound. Write the proof with both budgets. Its image is exactly $`D(u)`$. The input length for $S$ is polynomial in $`l+1`$ for fixed $D$. For each desired exponent use the guarantee for a sufficiently small exponent on that polynomial, allowing fixed simulation overhead as well. The translator itself never needs the exponents. This proves 2. Clearly 2 implies 3, which implies 4 with $`c=1`$.

## From 4 to 1

Fix $Q$ as in 4. For $P$ and a positive integer $s$ construct in polynomial time in $`|P|+s`$ a propositional formula $`\alpha(P,s)`$ asserting nonacceptance by $s$. For specificity, negate a propositional encoding of an accepting table of $s$ steps, with accepting loops for padding. One row per time and one column per reachable cell suffice. Require a unique state, head position, tape symbol in each cell and legal instruction choice at each applicable time by explicit finite disjunctions and pairwise exclusions. The chosen instruction tests the state and read symbol, updates its square, copies the others and moves the head within bounds. The initial row is blank and the last state accepts. Thus the negation is a tautology exactly on nonacceptance, including the correct handling of initial acceptance.

On input $`P,1^t`$ interleave two computations.

* Check acceptance directly by increasing depths through $t$. Return the exact answer if the check finishes, stopping early on an accepting branch.
* Run a universal deterministic search for an output consisting of unary $`1^s`$ with $`s\ge t`$ and a proof $v$ such that $`Q(v)=\alpha(P,s)`$. Verify the answer by actual evaluation and string equality. A verified result certifies nonacceptance through $t$.

Both branches are sound. Search by simulating all programs of length at most $j$ on the input for at most $`2^j`$ steps at stage $j$. There are fewer than $`2^{j+1}`$ programs. Total overhead including checking all outputs is polynomial in $`2^j+t+|P|`$. If a fixed program succeeds in time $T$, some stage at most its length plus $`\lceil\log_2(T+1)\rceil+1`$ suffices.

If $P$ ever accepts, then the first branch takes bounded search work for that $P$, plus polynomial input handling. This covers small deadlines that precede acceptance even if larger deadlines cannot have proofs. Suppose instead $P$ never accepts. For **each fixed** integer $`b\ge1`$ there is then an ordinary proof system $`D_{P,b}`$ with a branch sending $`0\,1^j`$ to $`\alpha(P,j^b)`$ for $`j\ge1`$, together with a truth-table branch. This is polynomial time in $j$ at fixed $`P,b`$ and all its outputs are tautologies.

Choose $j$ least with $`j^b\ge t`$. By 4 some program can output the required pair for $`s=j^b`$, by translating that short proof. Its running time is bounded by a polynomial in $`t+1`$ plus

```math
 2^{O_{P,b}((t+1)^{c/b})}.
```

Neither the translator's program nor its clock has to be found effectively from the competitor. Universal search includes it. For every $`\varepsilon\gt0`$ a fixed $b$ with $`c/b\lt\varepsilon`$ gives the desired running time for that **same search**. No choice of $b$ as a function of the deadline, or advice about eventual nonacceptance, is required. This proves $S$.

## Which consequence is new to this comparison?

The full problem uses polynomial translation per competitor by [Chen and Flum](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). The missing step can thus be phrased as upgrading item 3 to existence of a polynomially optimal system. The argument above reaches arbitrarily small fixed positive powers in the exponent. A polynomial guarantee would need a different estimate. In particular, varying $b$ with $t$ changes the competitor, making its translation constant and description length uncontrolled.

A useful independent sufficient hypothesis is $`\mathrm{EXP}=\mathrm{NEXP}`$. Bounded blank acceptance on a binary deadline of input length $N$ including the machine is in nondeterministic time $`2^{O(N)}`$ by direct simulation. Under the hypothesis it has deterministic time $`2^{N^{O(1)}}`$. At fixed $P$ the binary input length is $`O_P(\log(t+2))`$, which gives $S$. Thus failure of logarithmic degree inspection would imply $`\mathrm{EXP}\ne\mathrm{NEXP}`$, and also failure of full inspection. No such failure is proved. This direct calculation is consistent with [Khaniki's quasipolynomial comparison, Theorem 4.2(4)](https://arxiv.org/pdf/1904.01362v2#page=15).
