# Finite soundness at a single path size

**PROOF · bounded invariance · candidate reduction.** Fix an integer $k\ge 1$. For any clocked producer, soundness through proof length $n$ reduces to order invariance at **one path size**. The same answer holds for invariance through that size. All globally sound compiled producers compute the same complete proof system. Every other compiled producer adds just one possible false formula to its range. At every length $\ell\ge1$ their possible changes are confined to an explicit set of at most $`2^{(\ell-1)^{1/k}}`$ strings. The description of the producer, including its clock, remains fixed as $n$ varies.

## Source and costs

Use a deterministic transducer $d$ with positive integer clock parameters $a,h$ and bound $`q_d(j)=a(j+1)^h`$. An output bit costs a step on an initially empty output tape. Use an invalid string on timeout, including any partial output. Accept a halt on the last permitted step. Any polynomial-time producer has a description with such a clock. A supplied smaller clock can also be enforced internally while taking a larger polynomial as the outer bound. Treat an invalid machine description as a fixed producer of invalid strings.

Write $`S_d(n)`$ for the assertion that $d(x)$ is a well-formed propositional tautology for **every** $`|x|\le n`$, including the empty proof. There is no surjectivity premise here. A Cook–Reckhow system must additionally be onto TAUT. Use a fixed binary syntax with polynomial parsing and evaluation and at most one distinct atom per output bit. Read assignments in order of first occurrence of distinct variable names. A huge binary index uses one assignment bit, and repeated names share a bit.

Fix a polynomial-time surjection $G$ onto TAUT. On the branch starting with zero use a framed formula with enough explicit padding for a full truth table. Validate syntax, count distinct atoms, compare the row count with the padding length and evaluate every row only when it fits. Return the formula on success and a fixed tautology $\tau$ on failure. Return $\tau$ also on the empty input and throughout the branch starting with one. This makes every formula in TAUT reachable on the zero branch. Fix a single non-tautology $\bot$, for example a variable conjoined with its negation.

## Which strings can change?

Use any fixed function $`0\le b(\ell)\le \ell-1`$ for $`\ell\ge1`$, computable in polynomial time on unary lengths. The only possible changes to $G$ have the form

```math
 z=1u0^{\ell-1-b(\ell)},\qquad |u|=b(\ell).
```

For $`j\ge0`$ put $`K_d(j)=j+1+q_d(j)`$. If no $j$ fits $`K_d(j)\le b(\ell)`$, leave the branch unchanged. Otherwise let $m$ be the **largest** such $j$. Parse $u$ into $m+1$ bits, then $`q_d(m)`$ bits, then unused bits which must be zero. Apply the following test.

1. Read the first block as $`x10^{m-|x|}`$ by using its **last** one. Reject the all-zero block. Every $`|x|\le m`$ has exactly one encoding.
2. Run the same clocked $d$ at $`|x|`$, including on shorter proofs. For an invalid output require an all-zero second block. For a valid output with $r$ distinct variables, require its first $r$ assignment bits to falsify the formula and all remaining bits to be zero. A false constant needs zero assignment bits. The space suffices since $`r\le q_d(|x|)\le q_d(m)`$.
3. Change the answer to $\bot$ exactly on successful tests. Elsewhere keep $G$. Call the resulting producer $`H_d`$. At each length the decoder checks the entire prescribed zero tail. A change in length triggers a new capacity calculation.

This is one uniform construction. Even a *common* polynomial clock in $`|d|+\ell`$ suffices for the test, for fixed $b$. Try $j$ only through $\ell$ and evaluate powers by binary powering with multiplication clipped at $\ell+1$. A failing clock comparison needs no larger value. The actual simulated clock on an eligible proof is at most $\ell$, so universal simulation has polynomial cost. The expansion of a large clock occurs when forming a unary query from $n$, where polynomial dependence is required per fixed $d$.

## Moving the test to the path

At $2\ell$ vertices recover the vertex names in directed path order. Reject unless the arcs are exactly one directed path and $\ell\ge1$. Take one comparison per consecutive disjoint pair, with one for increasing names, giving $z$. The bit evaluator $`E_d`$ returns one exactly when $`H_d(z)=\bot`$. Return zero at odd sizes and off paths. The same construction works with an auxiliary order in place of numeric names. All comparisons can be realized independently by orienting the names $`2i-1,2i`$ in pair $i$. In particular, toggling the first comparison by exchanging names 1 and 2 at the first two positions disables any constructed witness.

At a length with a fitting $m$, the following statements are equivalent.

- $`S_d(m)`$ fails.
- $`H_d`$ differs from $G$ somewhere at length $\ell$.
- $`E_d`$ disagrees on two labellings of the same path of size $2\ell$.

Indeed, any change exhibits an invalid output or a falsification, and every offending proof fits, with an all-zero or a suitably completed assignment block. One true path labelling gives a change, and the flag supplies a false labelling. No test can trigger if no $m$ fits. Consequently the compiled producer always covers TAUT and is sound precisely when it is **identical as a function** to $G$. Translating between these sound copies by identity is trivial. Certifying their behaviour from their codes is the separate question.

For $`b(\ell)=\lfloor(\ell-1)^{1/k}\rfloor`$ use

```math
 L_d(n)=1+K_d(n)^k,\qquad V_d(n)=2L_d(n).
```

At $`L_d(n)`$ the largest fitting index is exactly $n$. No smaller length fits more. Thus $`S_d(n)`$ is equivalent to path invariance at $`V_d(n)`$, to path invariance through $`V_d(n)`$, and to soundness of $`H_d`$ through $`L_d(n)`$. This includes $n=0$. A producer with a unique error on $`0^t`$ first differs at $`L_d(t)`$ and differs at every larger length, even if it resumes giving only tautologies on longer original proofs. The path size and its unary construction cost are polynomial in $n+1$ for each fixed $d,k$.

## What the padding buys

Among words of length $\ell$ the possible fraction changed is at most $`2^{b(\ell)-\ell}`$. The same bound holds among uniform path labellings by the free action swapping the positions in each pair. For fixed $`k\ge2`$ this fraction is exponentially small. No frequency lower bound is needed.

For irregular $b$, write $`B(L)=\max_{1\le\ell\le L}b(\ell)`$. The through-size test uses the largest $m$ fitting $B(L)$, or is vacuously invariant if none fits. In particular, for a globally bad $d$ with first error length $t$ there is disagreement through $2L$ exactly when

```math
 B(L)\ge K_d(t).
```

This prefix maximum matters. An isolated large value at a power of two followed by zeros keeps the earlier witness in the bounded test. An exact-size test can miss it.

If $`B(L)\ge cL^\delta`$ eventually for some $`c,\delta\gt0`$, find the first $L$ with $`b(L)\ge K_d(n)`$ by scanning upward. Its unary cost is polynomial per fixed description without knowing the constants. A positive invariance answer suffices for $`S_d(n)`$. A negative answer might refer to a longer proof. In that case enumerate errors in increasing proof length, including all assignments, until the first, and compare its length to $n$. This search runs only on a bad producer and costs a finite constant for that **fixed** producer. Hence the conversion preserves polynomial time per description even with jumps. For a test needing only safe approvals, skip this correction and withhold approval on a negative answer.

If $`B(L)=O(\log(L+2))`$, simply enumerate the permitted words at each length. Their number is at most $`L2^{B(L)}`$. This also works for arbitrary clocked changes inside those prescribed positions. It would not follow merely from a numerical bound on the number of unknown changes.

There is an exact limitation to **lossless packing** here. If every $t$-bit payload must be recoverable from one eligible word of length at most $`P(t)`$ for some polynomial $P$, then
$`2^t\le P(t)2^{B(P(t))}`$. Enlarge the bound to $`P(t)=C(t+1)^s`$ with positive integers $C,s$. Taking $`t=\lfloor(L/C)^{1/s}\rfloor-1`$ for large $L$ gives $`B(L)=\Omega(L^{1/s})`$. Conversely a polynomial lower bound on $B$ suffices by packing a payload, a one and trailing zeros in the first adequate free block. This argument charges **all** payloads. It gives no lower bound on a decision procedure, and leaves intermediate regimes such as $`\log^2 L`$ unresolved.

## Basis and checks

[Chen, Flum and Müller, Bulletin of the EATCS 138 (2022), PDF pp. 5–7](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5) already encode finite soundness via pair orders, making outputs satisfiable with a fresh disjunct. Their structure carries the original proof. Here the order carries the proof too, using the [local path encoding at launch](https://github.com/amcnamara/research-complexity/blob/799d9e9d8cf77f11fb5fb9f94508e085781276d3/programs/uniformity-logic/BASELINE.md). The fixed complete baseline, controlled changes, exact-size padding and prefix-maximum calculation above are hand deductions. Priority and independent review are open.

Run `python3 -B adverse.py` here. For the empty proof and two one-bit proofs, [the controls](adverse.py) exhaust 216 tables with six possible observations per entry, including a malformed string, a late true output and a two-variable formula falsified only at 01. Three choices of $k$ give 46,656 eligible words with 2,160 successful witnesses and swaps. One empty-proof failure triggers 2,520 of 40,320 labellings. An isolated capacity of seven at length eight detects a length-one error even though the empty proof is good. Further tests construct witnesses at and after first errors through length 101. These are finite checks of the coding with mocked outputs and times. The launch `control.py` also passed its 720 labellings, 16 predicates, 10,652 swap pairs and four malformed cases.
