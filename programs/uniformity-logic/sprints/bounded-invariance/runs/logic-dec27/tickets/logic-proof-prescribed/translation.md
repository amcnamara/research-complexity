# What transfers to proof systems?

Use $Q$ for the [prescribed-size algorithm](classes.md). The implications here are conditional. In particular the proof of an effective bound below uses the content of $Q$ obtained from one very special sentence. It does not infer running-time bounds for an arbitrary implementation from its being polynomial on each fixed description.

## Inclusive inspection

An inclusive query through $N$ is the disjunction of the exact answers at $`1,\ldots,N`$ for the same sentence, computing the threshold afresh at each size. There is still one graph for the two counts on the successful query. Even writing every unary input costs only $`O((N+1)^2)`$ apart from the fixed description. Conversely an inclusive oracle on a fixed sentence only reveals whether a first success has been reached, possibly never. The answer does not reveal the start of each later block of successes.

By the [two reductions for the logarithmic threshold](../logic-synth-minority/grid.md#from-a-logarithmic-detector-to-full-bounded-inspection) at `f38bdbf0abce50027f38075eff4eb6259878de41`, existence of the inclusive algorithm is equivalent to full bounded order inspection at one polynomial per description. The forward reduction uses a blank machine guessing tables and two orders on those tables and a polynomial time horizon rounded up to an allowed grid. A yes may come from beyond the requested size. A corrective enumeration through the requested bound, stopping at the first disagreement, has cost bounded per description on the branch where it is entered. The fixed-point reverse reduction counts the two truth classes by truncated doubling in a supplied order. The [Chen and Flum comparison](sources.md) identifies this bounded endpoint with p-optimality for TAUT.

There is a precise limitation on using only such inclusive calls. Suppose on the single sentence $`\theta_*`$ in [the reduction](classes.md#one-sentence-suffices) a deterministic polynomial-time procedure, paying for the unary queries, could decide the exact answers using any **finite** set of inclusive descriptions on its actual runs. Hardwire one first-success number or absence flag per such description. Inducting on the transcript shows that substituting comparisons answers every query correctly, even with adaptivity and without knowing any procedure for computing the finite list. The resulting polynomial algorithm already implies $Q$. Under $Q$ no queries are needed. This applies the [finite-description test](../logic-synth/queries.md#which-queries-preserve-the-comparison) at `d91c3f54d1cefa8b5bd9fd57161531cd0f215f97`. A growing list of descriptions lacks this argument and also lacks a common polynomial clock merely from the inclusive guarantee.

## A complete comparison using nondecreasing unary tests

Let $`B(d,1^s)`$ be any fixed joint $`\mathrm{NP}`$ predicate, where $d$ is an arbitrary binary word of length $r$ and $`s\ge1`$. Count **exactly** the data bits of $d$, without a length prefix. A separator and the unary input are charged in the time. Call the predicate nondecreasing when a yes at $s$ persists at every larger limit for this same $d$. A constant below may depend on the joint predicate. It must be common to all $d$ and $s$ for that predicate.

| Tests required to have a deterministic algorithm | Allowed time | Equivalent assertion |
|---|---|---|
| Every nondecreasing test | $`2^{C\,2^r}(s+2)^C`$ | $Q$ |
| Every test | $`2^{C\,2^r}(s+2)^C`$ | $`\mathrm E=\mathrm{NE}`$ |
| Every nondecreasing test | $`2^{C(r+1)}(s+2)^C`$ | $`\mathrm E=\mathrm{NE}`$ |

**First row, sufficiency of $Q$.** For a query with $`k=\lceil\log_2(s+1)\rceil`$, let $z$ be the integer with canonical binary expansion $1d$. Let $P$ be the least power of two at least $`\max(k,2^{r+1})`$ and choose the word length

```math
 m=P+z,\qquad k\le m\lt 2P\le 4(k+2^{r+1}).
```

At arbitrary positive word length $m$ recover $P$ as its largest contained power of two, and subtract to recover $z$. Reject $z=0$, also rejecting length zero. The canonical bits of $z$ after the leading one recover $d$, even with leading zeros in $d$. Read the **entire word** as an integer $S$. Require $`S\ge1`$ and $`B(d,1^S)`$. Regeneration and the joint test take $`2^{O(m)}`$ nondeterministic time. The result is a final interval at each length. By $Q$ and [the characterization](classes.md) it has a fixed deterministic exponential-time decider.

On a query write the $m$-bit expansion of $s$, padding on the **left**. Run the decider. The tested limit is exactly $s$, even when $m$ is much larger than $k$. The predicate is nondecreasing **across** the binary length boundaries, so it is unnecessary to recover $k$ from $m$. The bound on $m$ gives the first row including all conversions. Fix the decider and a valid integer clock constant once. There is no claim of extracting them from an arbitrary implementation of $Q$.

**First row, necessity of $Q$.** Given any $`L\in\mathrm{NE}`$ use $d$ to encode a positive $k$ by making $1d$ the canonical binary expansion of $k$. Require

```math
 s\ge 2^k,\qquad
 \exists y\in L,\quad |y|=k,\qquad 2^k+\mathrm{val}(y)\le s.
```

This is nondecreasing. Compare $k$ against the bit length of $s$ before attempting to allocate $k$ bits. After the guard succeeds the exponential test on $k$ bits costs polynomial time in $s$. Thus this is a joint $`\mathrm{NP}`$ test on all inputs. For a $k$-bit word $x$ query $`s=2^k+\mathrm{val}(x)`$. Now $`2^r\le k`$, so the entire query uses deterministic time $`2^{O(k)}`$ including writing. We have tested the [final interval](classes.md#one-sentence-suffices) of $L$ at length $k$. In particular this gives $Q$ by condition 4 there, handling $k=0$ separately.

**Other rows.** Under $`\mathrm E=\mathrm{NE}`$ give $d$ with a self-delimited length and $s$ in canonical binary. Unary reconstruction and verification use nondeterministic time $`2^{O(r+k)}`$, giving the stronger displayed clock for **all** tests. Conversely in the second row take $d$ empty and encode a word $x$ in the unary length with binary writing $1x$. Every $`\mathrm{NE}`$ test of $x$ fits joint $`\mathrm{NP}`$ after this change. In the last row put $x$ itself in $d$ and require $`s\ge 2^r`$ and $`d\in L`$ for any $`L\in\mathrm{NE}`$. This is nondecreasing and in joint $`\mathrm{NP}`$. Ask at $`s=2^r`$. Both rows thus give $`\mathrm E=\mathrm{NE}`$.

The first row yields fixed-parameter tractability with the indicated dependence for blank-input acceptance through $s$ steps and for the inclusive graph problem itself. In the latter case guess a size through $s$ and use the joint table evaluation. The fixed-point reduction may itself use a polynomial of description-dependent degree in its horizon. No common degree for full order inspection or for prescribed size follows here. Merely knowing some parameter dependence for the nondecreasing tests would not justify the reverse reduction. Even a constant factor on $r$ inside $`2^r`$ can change that accounting.

## A bound that can be computed from the producer

In particular $Q$ implies existence of an **effectively p-optimal** proof system in the sense of [Chen and Flum, Definition 22](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=10). We give the construction to track costs. Use a fixed predicate on binary descriptions $d$ and positive unary limits $s$.

> Some input of length at most $s$ makes the machine $d$ halt within $s$ steps and return either an ill-formed propositional formula or a formula with a falsifying assignment.

Malformed programs can have a fixed harmless interpretation. All program strings use a fixed ordinary universal machine encoding. This test is nondecreasing in $s$ and in joint nondeterministic polynomial time in $`|d|+s+1`$. Guess the input with its length, simulate with the cap, parse the actual output and, if well formed, guess truth values for the distinct variables printed. The bound is on the number of variable occurrences and their written bits, irrespective of the largest variable index. No test for soundness of the whole producer is needed. Apply the first row.

## Translation including the output bits

Use the deterministic test above with the particular predicate on producers. Define a fixed machine $F$ on $(d,x)$ which runs $d$ on $x$, counting the steps $t$ up to completion, and sets $`s=1+|x|+t`$. If the predicate holds, output a fixed tautology. Otherwise output the completed result of $d$. Every completed output of $F$ is a tautology, since any contrary output on $x$ itself would make the predicate true. Nontermination of $d$ is allowed here.

Apply the [measured simulation](../logic-proof/proof.md#a-single-system-using-measured-time) at `a8762de23283556440c06c8e494b37c1d7a7a2e0`. A fixed target $P$ on a framed triple $`(d,x,1^v)`$ simulates **all** of $`F(d,x)`$ for $v$ steps. On timeout or an invalid frame return the fixed tautology. No decoding of a producer with unbounded cost occurs before the cap. A fixed polynomial in the total input length suffices on every string. Given a polynomial-time proof producer $d$ with tautological range, its translator runs $F$ to completion with an external step counter and writes the triple with the exact count $v$. With unary lengths and zero delimiters for the two binary fields, the length is

```math
 2|d|+2|x|+2+v .
```

The output of $P$ is exactly $`d(x)`$ on every such proof. In particular any complete producer, for example one checking a full truth table, witnesses surjectivity. From the code $d$ and a supplied polynomial bound $p$ for it, specialize the translator and output a bound by taking a fixed sufficiently large constant $`C'`$ in

```math
 2^{C'\,2^{|d|}}\big(3+n+p(n)\big)^{C'},\qquad n=|x| .
```

This covers the universal simulation, measuring its steps and printing the full frame. It is a computable polynomial from the supplied data, using a nonnegative-coefficient majorant of $p$ if needed. The exponent on **actual work** before substituting the producer clock is independent of the program. The large multiplicative constant depends on its description. This gives the promised effectiveness. A mere assertion that short target proofs exist would not implement this translation.

These are implications from prescribed size. No reverse implication from polynomial translation, its effective version or length simulation to $Q$ has been established here.
