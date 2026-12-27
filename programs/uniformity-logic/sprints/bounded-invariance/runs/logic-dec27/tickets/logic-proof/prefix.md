# Counting from zero changes the time guarantee

**Companion to [the interval test](intervals.md).** Use the same mistake allowance $`e(m)=1+\lfloor\sqrt m\rfloor`$. Impose it only on the intervals starting at zero. Keep the old speed requirement on approvals. This yields an exact characterization with a larger **allowed** translation time. Whether this changes existence is open.

## Statement and conventions

Write

```math
 a_s=2^{2^s}-2,\qquad
 H(i)=\min\{s\ge0:i\le a_s\},\qquad
 Y(i)=\left\lceil\sqrt{H(i)+1}\right\rceil,\qquad
 T_c(i)=(i+2)^{2^{cY(i)}}.
```

Use positive integer constants $c$. A time bound of this form on proofs of length $i$ is quasipolynomial, since $`2^{O(\sqrt{\log\log(i+2)})}`$ is eventually at most $`\log_2(i+2)`$. The displayed $`T_c`$ grows faster than every polynomial. We supply no lower bound on the necessary time.

Use the [same compiler and semantics](proof.md#statement), in particular the polynomial growth condition on the prefix capacity. The following statements are equivalent.

1. A partial deterministic approval procedure satisfies the polynomial-time coverage rule [equation (1)](proof.md#statement) on global good descriptions. For all descriptions $d$ and all $m$, at most $e(m)$ distinct false approvals ever occur at indices $`j\le a_m`$. Equivalently we retain just $`W_m(0)`$ from (4).
2. There is one exact deterministic inspector for $`I_d(i)`$, running within $`T_c(i)`$ for some $c$ per fixed description.
3. There is one **polynomial-time** proof system $P$ for TAUT such that for every competing polynomial-time proof system, some translator preserving its exact output on every proof runs within $`T_c(i)`$ for some $c$ per competitor. The input length to the translator is $i$.

These equivalences survive additionally requiring the test in 1 to make only finitely many false approvals per description, with no supplied total bound.

## Why the cumulative budget gives statement 2

For query $i$ try levels $m$ in increasing order. At level $m$ count approvals in $`W_m(i)`$ by time $`C=(i+2)^{2^m}`$, using a separate simulation for each index. Compare that count to $`e(H(i)+m)`$. Indeed

```math
 C\le (a_{H(i)}+2)^{2^m}=a_{H(i)+m}+2.
```

More approvals than this allowance certify $`I_d(i)`$, since a failure at $i$ would make every one false. Race this procedure, step for step, with the first-failure enumeration as before. On a bad description the enumeration takes a fixed finite time, plus the cost of comparing its result to $i$.

For a good description absorb the polynomial in (1) into $`p_d(u+1)+3\le(u+2)^{2^D}`$ for some integer $D\ge1$. Put $`H=H(i)`$, $`Y=Y(i)`$ and choose

```math
 N=(D+3)Y,\qquad m=DN.
```

By the [distinct approvals argument](intervals.md#recovering-a-trustworthy-approval) this level includes at least $N$ timely approvals. Since $`Y\ge1`$,

```math
 H+m\lt (1+D(D+3))Y^2
 \lt (D+2)^2Y^2
 \le (N-1)^2.
```

Thus $`e(H+m)\lt N`$. The run finishes by this level without being given $D$. Computing $H$ and the allowance uses only integer bit lengths, comparisons and square roots. The level search, including all unary queries, uses time polynomial in $`C=T_{D(D+3)}(i)`$ for each fixed good description. A larger constant in $`T_c`$ absorbs polynomial overhead.

## Why statement 2 restores polynomial coverage

One cannot directly spend $`T_c(j)`$ on each approval at $j$. Instead use many sparse sets of indices and share the cumulative error allowance between them. No constant from the inspector is needed to specify the test.

Only indices $`j=a_s`$ for $s\ge1$ are eligible. Require the [logarithmic truncation](proof.md#finitely-many-mistakes-without-a-computable-allowance) to approve first. This optional condition proves finiteness of all false approvals on a bad description. For each positive $k$ put

```math
 D_k=4^k,\qquad b_k(s)=\left\lfloor\frac{\sqrt s}{2^k}\right\rfloor.
```

At level $s$ consider each $k$ for which $`D_k\mid s`$. Only finitely many qualify since $s$ is positive. Run the exact inspector at the earlier unary index $`a_r`$, where

```math
 r=s-D_k b_k(s).
```

Allow $j+2$ simulated steps for each such call. Approve at $j$ if any of these calls returns true within its cap. For each eligible $k$, $`1\le b_k(s)`$ and $`D_k b_k(s)\le2^k\sqrt s\le s`$, so $`0\le r\lt s`$. The values use integer arithmetic, for example $`b_k(s)=\lfloor\sqrt{\lfloor s/4^k\rfloor}\rfloor`$. At most $`\log_4 s`$ simulations are needed. Recognizing $a_s$ from $j$, forming the shorter unary queries and all capped calls take polynomial time in $j+1$ per description.

**False approvals.** Fix a stream $k$ and a prefix through $`a_M`$. If this stream made a false approval, take its last such level $`s\le M`$ in the prefix. Its check at $`a_r`$ succeeded, so none of its false approvals can occur through that earlier index. The only possible false levels in the stream are multiples of $`D_k`$ in $`(r,s]`$. There are exactly $`b_k(s)\le b_k(M)`$ of them. Even charging a repeated index to every contributing stream the total is bounded by

```math
 \sum_{k\ge1} b_k(M)\le \sum_{k\ge1}\frac{\sqrt M}{2^k}=\sqrt M.
```

The excluded endpoint matters since the last successful earlier check proves safety there.

**Timely approvals.** For a good description with inspector bound $`T_c`$, choose $k$ large enough that $`2^{k-1}\ge2c`$. At every positive multiple $s$ of $`D_k`$, rounding down loses at most a factor two because $`\sqrt s/2^k\ge1`$. Thus

```math
 s-r\ge2^{k-1}\sqrt s
 \ge c\left\lceil\sqrt{r+1}\right\rceil.
```

Here $`r+1\le s`$. As $`H(a_r)=r`$, the inspector finishes within

```math
 T_c(a_r)=2^{2^{r+c\lceil\sqrt{r+1}\rceil}}\le a_s+2.
```

Every such level approves. Consecutive eligible lengths in this one stream are related by raising the shifted length to the fixed power $`2^{D_k}`$, including the jump from level zero to the first positive multiple. Hence the next approval exists within polynomial length and time per description. This proves (1) without supplying the test with $c$ or $k$.

## Proof translation

The scale absorbs a polynomial change in the input and a polynomial cost in the output. For a nonnegative polynomial size bound $p$, take an integer $b$ with $`p(i)+2\le (i+2)^{2^b}`$ for all $i$, rounding to integer sizes. Then $`H(p(i))\le H(i)+b`$ and $`Y(p(i))\le Y(i)+\lceil\sqrt b\rceil`$. Substitution in $`T_c(p(i))`$ increases the constant in the exponent. Raising the result to a fixed power and adding a constant can likewise be absorbed since $`Y(i)\ge1`$.

Consequently the [measured replay](proof.md#a-single-system-using-measured-time) gives 3 from 2. The unary path bound computed from each original proof length is polynomial for that producer. The adjusted time appears in the **length of the translation**. The target still runs in a fixed polynomial in its own input length, including the supplied unary time.

For 3 to 2, use the [reflection competitor and program enumeration](proof.md#conversely-where-the-polynomial-time-translator-is-needed). At a good description the translator now pays $`T_c(i+1)`$ on the framed unary input. The search costs a polynomial in this time and a fixed program index. At a bad description race it against the independent first-failure enumeration. The same absorption gives statement 2. This time comparison does not follow from proof length alone.

Thus the identical allowance $`1+\lfloor\sqrt m\rfloor`$ gives the ordinary p-optimality question when imposed on **every** shifted interval, and the stated time-scale question when imposed only on prefixes. Proving a strict separation would require more than this comparison.

## Scope and replay

As a simple check on the quantifier over starting points, take a bad description that already fails by $`a_9`$. Three false approvals at $`a_9,a_9+1,a_9+2`$ and no others respect every prefix allowance. They all lie in $`W_1(a_9)`$, exceeding its allowance of two. This is a local counterexample to replacing the counting premise. It gives no uniform existence theorem.

The calculation extends the [interval argument and its literature comparison](intervals.md#endpoint-checks-reuse-and-scope). I have no independent review or novelty clearance for the cumulative characterization. The [finite controls](windows.py), run with `python3 -B windows.py`, tested all 512 first bad levels through level 512, charging streams separately. They saw 1,260 cases of simultaneous false approvals, checked 170 spacing calculations and 32,832 forward growth estimates. They work on the integer level indices. No enormous unary inputs were constructed. The Lean interval bounds support the counting step. The scale conversion and combination of the different schedules here are hand proofs.

For review, try to invalidate the count by placing the first failure immediately after a previously approved index and letting one stream have a much longer verification delay than the others. Each stream must use its **own last false approval within the prefix** and a completed earlier inspection. Replacing a timeout by approval would lose that implication. The unresolved comparison is whether a further structural constraint can reduce the prefix time bound to polynomial time. No such conversion is assumed.
