# A limit on reversing the implication from time alone

DECIDE · [Ordinary statement and quantifiers](scale.md) · [Field bounds](mass.md) · [Verification and prior work](checks.md)

**Claim for a relativized ordered sequence.** Fix the size polynomial $S$ and $`p=2d`$, $`\rho=1/(2p)`$ of the published CLOCK. There is a single recursive membership oracle $`\mathcal O`$ with both of the following properties.

1. The binary universal language $`U^{\mathcal O}`$, and indeed every language in $`\mathrm{NE}^{\mathcal O}`$, has deterministic time $`2^{O((m+1)\log_2(m+2))}`$ with that oracle on $m$-bit inputs.
2. For $`B^{\mathcal O}(S(j))=U^{\mathcal O}(y)`$ when $j$ has numeral $`1y`$, and zero elsewhere, every deterministic polynomial unary batch procedure with the **same oracle** has
```math
 E_h\ge c_H\, 2^{\rho h}/\sqrt h
```
on infinitely many integer exponents $h$, for some $`c_H\gt0`$ depending on the procedure. The error is averaged over **all** $`0\le N\lt X=2^h`$ as in (1).

Thus at this oracle the time bound (2) holds for every fixed $`0\lt\alpha\lt1`$, while (1) fails for every such $`\alpha`$. Indeed $`m\log(m+2)=o(m^{1/\alpha})`$ and $`2^{h^\alpha}/\sqrt h`$ tends to infinity. The order of the lower bound matches the [short history bound](mass.md#a-polynomial-size-bound-on-all-short-histories) up to a constant. No rate of failure across exponents beyond infinitely often is required.

**Boundary.** This refutes a converse that would hold uniformly in a common oracle for the exact arithmetic image and binary time hypothesis. The ordinary graph compiler is not invoked for oracle machines. This gives no oracle inside a finite graph, no separation for ordinary CLOCK and no disproof of a converse that uses additional unrelativized structure.

## Common access and the padded bits

Keep the literal $`P(e)P(w)1^a`$ framing, numeric table grammar, initial word and inclusive deadline. To specify the modified semantics completely, for tables with at least two tapes and $`q\ge5`$ states reserve state $`q-4`$ for submission. In that state a single forced step replaces ordinary rows. Submit the word on the last tape starting at zero through the first blank, excluding the blank. A nonbinary word receives zero. Clear the tape and reset its head, leave the others unchanged and go to $`q-3`$ or $`q-2`$ on reply zero or one respectively. The accepting halt stays $`q-1`$. Other tables keep their ordinary meaning. A table can reserve the submission state and never visit it. The query tape starts blank and is separate from the external input. Writing a query of length $b$ takes at least $b$ steps.

Use the same charged convention for all procedures, with one bit per answer. On a binary code $y$ of length $m$ the described branch runs for at most $`2^m`$ transitions. This bounds both its number of probes and their lengths, including on every provisional oracle. The [CLOCK simulation and completeness argument](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#uniform-simulation-cost) still has single exponential branch cost. Copying each submitted query and recording the reply takes polynomial time in the simulated time and description length. A fixed oracle machine can be encoded with the reserved states and last tape, and the deadline exponent for an NE language is linear in its original input length plus one.

Raw addresses start in zero. Use the following padded addresses for **all binary codes**, valid or invalid. Put

```math
 b(m)=(m+2)(4+\lceil\log_2(m+2)\rceil),\qquad
 \lambda(m)=2^{b(m)},\qquad
 \sigma(y)=1P(y)0^{\lambda(m)-2m-2}.
```

Require $`\mathcal O(\sigma(y))=U^{\mathcal O}(y)`$ and set all remaining addresses beginning in one, and the empty address, to zero. The positions parse uniquely. This defines the padded bits by increasing length once the raw bits are given, since every probe in a defining computation has length at most $`2^m\lt\lambda(m)`$. Both yes and no branches can refer to earlier replies. The value through any finite length is determined by the raw prefix through that length, using finite bounded computation. The cost of writing the padded address and receiving its bit is polynomial in $`\lambda(m)`$. This proves property 1 for any raw assignment, by linear output completeness. No short query gets a long answer for free.

## A fixed table for testing many words

Fix one valid table $`e_*`$ which, on external word $w$, makes a **single** query

```math
 0P(w)v
```

with arbitrary finite binary $v$ and accepts just on a one reply. Emit the initial zero, scan $w$ once for the unary length, delimit, rewind, copy the bits, and nondeterministically write a suffix before submission. A marked origin on a work tape suffices for the rewind. This uses a fixed number of ordinary tapes and symbols. For every $w,v$ the associated finite branch including the reply and stop takes at most $`C_1(|w|+|v|+1)`$ steps for a fixed integer $`C_1`$. Longer guesses simply meet the outer deadline if still unfinished. There is no acceptance without the positive raw query. Increasing raw bits preserves every acceptance of this table at every deadline. Let $`k=|e_*|`$, fixed throughout.

## One finite stage

Enumerate pairs of deterministic batch programs and positive integer clock exponents $t$, with repetitions so that every pair recurs infinitely often. At the stage for one such pair impose the cap $`T=X^t`$, including all input, output, preprocessing and oracle access. A timeout or malformed output is replaced by a zero table for comparison. The actual execution without any such default is used for a correct procedure whose bound holds on the final oracle at that horizon.

Suppose all raw bits through a previous length are already decided. Fix an integer $`b_1\gt2pt`$ for this pair. For a large positive integer $r$ take

```math
 L=b_1(r+1),\quad a=\lceil\log_2(C_1(r+L+1))\rceil,\quad
 \ell=2k+2r+a+2,\quad h=p\ell+h_0,\quad X=2^h,
```

with $`h_0`$ as in [the paired test](scale.md#accounting-for-the-known-implication). The only raw bits still free through $T$ in this stage are

```math
 \mathcal D=\{0P(w)v:|w|=r,\ |v|=L\}.
```

Choose $r$ so their common length $`2r+2+L`$ exceeds the previous cutoff and is at most $T$. Retain earlier decisions and set every other new raw bit through $T$ to zero. Rows of $`\mathcal D`$ indexed by $w$ are disjoint, each with $`2^L`$ cells. No earlier stage can use the same addresses.

### First fix every accessible padded reply

Let $M$ be the largest $m$ with $`b(m)\le th`$, considering large enough $r$ that such $m$ exist. The budget for fixing raw coordinates is

```math
 F=\sum_{m=0}^M 2^m 2^m\lt 4^{M+1}.
```

For fixed $t$, $`M=o(h)`$ because $`b(m)/(m+1)`$ tends to infinity. Since $`h=2pr+O_t(\log(r+2))`$, we have $`F=2^{o(r)}`$, while $`\log_2 T=2ptr+O_t(\log(r+2))`$. Increase $r$ enough that

```math
 F\le 2^{r-1},\qquad F+T\lt 2^L. \qquad (11)
```

The exact integer tests suffice to choose such $r$. No effective rate for an unspecified limiting function is needed.

Process **all** padded addresses of length at most $T$ by increasing length. Maintain a partial assignment on $`\mathcal D`$ under which all previous replies are constant on **every** completion.

* If no completion gives a positive reply at the next address, it stays zero on every further restriction.
* Otherwise choose any completion giving one, and one accepting path of its described table. Fix every free raw coordinate tested on that path to its answer on that completion, including negative probes. At most $`2^m`$ cells are fixed. Every padded probe on that path is strictly shorter and already constant. Thus the same path works on every remaining completion.

There are $`2^m`$ addresses for codes of length $m$. This gives the bound $F$ even across all codes, all word fields and all deadlines. Finite exhaustive choices are allowed in the construction of the recursive oracle. These are not free steps for any proposed estimator. [Replies.lean](Replies.lean) proves the finite preservation principle under the path certificate hypothesis.

### Then fix the actual direct probes

Set every remaining free cell to zero to obtain the low completion. Run the capped deterministic procedure on $`1^X`$ with these oracle answers. Retain its at most $T$ direct probes of cells of $`\mathcal D`$ at their low values. Make the high completion by setting **all** other still free cells to one. The padded replies are unchanged on both completions. The direct replies on the transcript are unchanged as well. Determinism, step by step, gives a single common output $H$ including any timeout convention. This argument permits arbitrary adaptive use of intermediate results and all forms of sharing.

By (11) each row has a positive cell on the high completion. On the low completion at most $F$ rows have any positive cell in $`\mathcal D`$. For these particular $r$-bit words, other suffix lengths also matter. The next paragraph deals explicitly with that issue.

### Avoiding stray positives and cancellation

Choose $r$ also larger than the previous **length cutoff itself**. This is compatible with every inequality above. Every query $`0P(w)v`$ for an $r$-bit word then exceeds that cutoff, even if $v$ is empty. All nonselected raw cells through $T$ at those lengths are zero. A relevant branch cannot reach beyond $T$. Thus for the designated deadline and words all $`W=2^r`$ indices accept on high, and at most $F$ on low.

Use the two bins and $Q$ pairs of (3) for **this fixed table**. A header contains zeros, so the next description bin fits. No change of another table can affect the difference between paired prefixes. The empty first quarters exclude it on both sides. Every other word and deadline inside the first bin belongs to $`e_*`$, where changes are monotone. Consequently for the true cumulative counts on the two completions,

```math
 [C_+(v_i)-C_+(u_i)]-[C_-(v_i)-C_-(u_i)]\ge W-F\ge W/2
 \quad(0\le i\lt Q).
```

This argument allows even large signed changes from other tables **below both endpoints**. They cancel in the difference. Summing the triangle inequality for the four errors in each pair gives

```math
 \sum_{N\lt X}|C_+(N)-H(N)|+\sum_{N\lt X}|C_-(N)-H(N)|\ge QW/2 .
```

Here [Loss.lean](Loss.lean) checks the injection of the two disjoint intervals into the full sum. Choose the completion with greater error, breaking ties deterministically. Its mean is at least

```math
 \frac{QW}{4X}=2^{-2k-5-h_0}2^r
 =\Omega_t(2^{\rho h}/\sqrt h),
```

since $`r=(\ell-2-a)/2-k`$ and $`2^a=\Theta_t(h)`$. This is where a **linear** hidden suffix with coefficient depending on the clock, instead of a quadratic suffix, preserves the square root factor.

## Persistence and scope

Fix the chosen raw bits through $T$ permanently. Every true count below $X$ is preserved. Indeed $`S(j)\ge j^p`$ implies that its binary test input has length at most $h$, so any branch query has length at most $`2^h\le T`$. The padded replies on those lengths depend only on shorter ones. The capped transcript is also permanent. Stages extend strictly, and choices can be made by length and lexicographic order with finite searches and exact integer comparisons. This defines a recursive oracle. Every valid polynomial procedure has a fixed exponent $t$ covering it eventually. On all sufficiently late stages for this pair the transcript matches its real output without timeout, proving property 2.

The obstruction uses long data with a fixed description and a logarithmic deadline exponent. The ordinary unresolved implication is whether (2) alone suffices for (1) on the original universal language. Any proof reusing only the charged outer order, the certificate property of the binary test and a relativizing binary decision bound would also work here. The counterexample rules out that route.
