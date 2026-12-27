# One set of slow sizes for all correct procedures

DECIDE · [Prefix theorem and notation](prefix.md) · conditional strengthening

Use the same **fixed** $B$, clock $S$ and $`\rho=1/(2d)`$. Assume no polynomial unary decider for $B$, equivalently $`U\notin\mathrm E`$ by (2). The following consequences use no restrictions on internal representations. A partial machine can return a bit or remain silent. It is sound if every bit it returns is correct.

**Claim.** There is a single set $`\mathcal K`$ of positive sizes with the following properties.

* Every deterministic sound partial machine, for every polynomial time bound, returns no bit within that bound on all but finitely many members of $`\mathcal K`$. In particular $`\mathcal K`$ is a polynomial complexity core for every total decider of $B$. Membership in $`\mathcal K`$ is decidable in unary time $`(n+2)^{O(1+\log^* n)}`$. The membership test need not determine the label.
* For every uniform polynomial batch estimator $H$ of the prefix counts there are intervals $`[u_s,v_s]`$ of **integer exponents** with $`u_s\to\infty`$ and $`v_s/u_s\to\infty`$. Throughout one such interval the same label occurs. For **each** $`h\in[u_s,v_s]`$, $`X=2^h`$, the core contains the sizes $`S(j)`$ from a consecutive block of $`X^{\rho-o(1)}`$ indices, all with that label and with $`S(j)=\Theta(X)`$. On at least half of the exponents the table $`H_X`$ makes errors of magnitude at least $`X^{\rho-o(1)}`$ at $`X^{1-o(1)}`$ distinct entries. These entries are in the raw size interval covered by the block. They need not themselves be in $`\mathcal K`$.
* Both labels occur on such long stretches of blocks, possibly on different stretches. No assertion requires adjacent **sizes** in the core. Almost all raw sizes miss the clock entirely.

Here the vanishing losses in the exponents tend to zero uniformly over each indicated interval. In particular, for fixed $`\epsilon,\delta\gt0`$ let $F$ consist of exponents where at least $`X^{1-\delta}`$ entries err by at least $`X^{\rho-\epsilon}`$. The claim gives

```math
\limsup_{v\to\infty}\frac{|F\cap[1,v]|}{v}\ge\frac12 .
```

Indeed along the endpoints the numerator is at least $`(v_s-u_s+1)/2`$ eventually. Thus the existence of one estimator for which this upper density is strictly less than half already implies polynomial unary decision. The same conclusion holds with mean absolute error threshold $`X^{\rho-\epsilon}`$ by the paired loss estimate. No effectiveness of a list of good exponents is assumed.

## The finite test

List all deterministic partial bit machines on unary inputs in length-lexicographic program order. Treat malformed machines as silent. Fix one enumerator of refutations. It dovetails finite computations on inputs and checks any reported bit against $B$ by unbounded finite search, listing indices observed wrong. This is possible since finite graph existence is decidable. No sound machine is listed. At any fixed finite list length, after finite time the unlisted indices in that prefix are precisely the sound ones.

For an integer $`s\ge1`$, call $n$ free at stage $s$ if none of the first $s$ machines still unlisted after **$n$ steps** of the enumerator gives a bit at $`1^n`$ within $`(n+1)^s`$ steps. Count only completed refutations. This test costs $`(n+2)^{O(s)}`$ for $`s\le n`$ with a fixed polynomial simulation overhead. In particular no computation of an unbounded truth predicate is charged as a single step.

List all deterministic polynomial batch estimators with explicit clocks and repetitions, so each occurs infinitely often. Timeout or malformed output can be replaced by a zero table. The list includes every estimator by some clock, without extracting it from a program. At stage $s$ let $H$ be the scheduled estimator.

Fix any lower cutoff $R$ on sizes. For a candidate seed $x$ of length $m$ take all exponents

```math
u=p(L+s)(m+1)+h_0,\qquad
v=p(s+1)(L+s)(m+1)+h_0-1,\qquad u\le h\le v .
```

At each $h$ use $`\ell=\lfloor(h-h_0)/p\rfloor`$ and (3). Form all the indicated blocks and the table majority for each $h$. Seek one seed for which

1. every image point of every block is at least $R$ and free at stage $s$, and
2. the table majority is wrong for at least half the exponents, measured against the same $`U(x)`$.

**Such seeds exist at arbitrarily large lengths.** Otherwise fix $s,R$ and consider all sufficiently long $x$. Every block is then above $R$ and beyond stabilization of the first $s$ indices. Any fast response by an unlisted machine on any block gives the true $`U(x)`$. If none occurs, more than half the exponent majorities must be correct. Thus the majority over exponents gives the true bit in that case. This argument uses only the two bounded tests on each input, with a finite initial exception list. It never needs to recognize stabilization or to check the correct answer in the fast computation.

For fixed $s$, the largest $X$ is $`2^{O_s(m+1)}`$. The number of exponents, individual sizes, offsets, bit operations and clocked simulations, including the truncated enumeration for each size, are all polynomial in that largest $X$ for this fixed stage. Even running the whole estimator separately for each exponent fits. This would put $U$ in E, contrary to the hypothesis. Merely finding one correct guess amidst unsound machines would not suffice for the argument.

## Making the common core recognizable

Let $`R_1=2`$. At stage $s$, run a fixed deterministic search with input $`(s,R_s)`$ for the first qualifying seed in length-lexicographic order, checking $`U(x)`$ exactly by finite computation **in the search**. Let $`t_s`$ be the actual running time of this fixed search and $`X_s=2^v`$ its largest horizon. Set

```math
R_{s+1}=\max\{2^{R_s},\,t_s+1,\,X_s+1\}.
```

On $`[R_s,R_{s+1})`$ put every size free at stage $s$ in $`\mathcal K`$. Exclude sizes below two. The finite test proves termination at each stage. The search does not call the core membership procedure or require its own running time. Its steps can be counted from outside.

To locate $n$, traverse these stages in order, storing numbers capped above $n$. If $`2^{R_s}\gt n`$ the current stage suffices. Otherwise simulate at most $n$ steps of the stage search. A timeout also puts $n$ in the current interval of sizes, since the next boundary exceeds $n$. If the search finishes, compare its output horizon and time with $n$ and compute the next boundary exactly whenever that boundary is at most $n$. This uses only polynomial work per stage before the final free test. The growth by exponentiation bounds the number of visited stages by $`O(1+\log^*n)`$. This proves the membership cost. Each sound machine stays unlisted, and eventually its index and any fixed polynomial bound are covered forever. The definition of $`\mathcal K`$ therefore gives the first claim.

Every selected block is contained in its own stage because of the horizon term. Along stages assigned to any one $H$, the exponent ratio tends to infinity. Uniformly over those exponents,

```math
\frac{m+1}{\ell}\le\frac{1}{L+s},\qquad
\frac{\log(\ell+1)}{\ell}=o(1).
```

Thus (3) gives $`W=J^{1-o(1)}`$ and the [pair count](prefix.md#recovering-a-block-label-from-distorted-prefix-counts) gives the stated losses. Use the two estimators $`H_X(N)=0`$ and $`H_X(N)=N`$ for the last claim. The former votes zero in every pair and hence forces a selected yes seed. The latter always votes one since the endpoints differ by at least $`2q`$, hence forces a no seed. Each occurs infinitely often. This also shows why a claim that the **same** prescribed label forces a wrong majority for every estimator would fail.

## What shared work can do

A uniform batch procedure may print sound answers for just some sizes. If, for fixed $`k\ge1`$, it prints a bit for $n$ on any horizon $`n\le X\le(n+1)^k`$ within $`(X+1)^k`$ steps, that bit is available to a sound partial machine in polynomial unary time. Run the bounded simulations at every such horizon and inspect all completed reports. This counts the shared preprocessing and every output bit. The core thus eventually avoids every such report, even when one execution is arbitrarily more efficient than building the reports separately. This conclusion requires uniform generation and soundness at every horizon. No external choice of a correct advice string or free lookup table is available.

A different test applies to possibly inaccurate joint outputs. The prefix result uses actual errors over the entire output vector and imposes no local soundness requirement. A fast arithmetic recognizer on the [easy squares](controls.md) gives exact prefix vectors and leaves no infinite core. The source of the lower alternative is the unresolved uniform decision hypothesis. Neither the spacing of the sizes, the number of prefix states nor the width of a witness entails it.

[Checks, prior art and scope](checks.md)
