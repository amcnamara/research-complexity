# Can many projected replies recover the seed?

**Iteration test.** For a different adverse prefix, even polynomially many calls at different projections fail to recover a K3 seed near the logarithmic negation limit. There is **no bound on how many data bits can change between calls**. Each data coordinate has bounded dependence on raw seed bits after fixing a small set of earlier answers or gates. The decoder may request new addresses adaptively. This is a bound for eliminating a prefix simultaneously. The [two-step result](residual.md) instead treats arbitrary positive queries with bounded changes and a sharp block count.

## A lower bound with extra gates

Use a seed of the original K3 length $n$, on $m$ coordinates, with even approximation width $`u=\Theta(c)`$ from [the pinning lemma](seed.md). We may keep all the permitted pins of that lemma. Let $`b\ge1`$ be an integer, possibly depending on $n$. Define

```math
H_0=1,\qquad H_b=\prod_{r=1}^{b}(1+r2^{r+4}),
\qquad L=\left\lfloor\frac{u}{32H_b}\right\rfloor .
\qquad (7)
```

Assume $`L/\log n\to\infty`$. This includes fixed $b$. Consider a positive DAG with the usual binary AND and OR and the following extra operation at unit cost.

* It reads the free seed bits $x$ and at most $`\lfloor L/4\rfloor`$ earlier bits $z$. It must be increasing in all its inputs on the full cube.
* For each fixed $z$, the answer is an increasing Boolean function of at most $n$ data coordinates. Each data coordinate is an increasing function of at most $b$ bits of $x$. These functions can differ across coordinates, calls and settings of $z$. Supports may repeat or overlap without limit.
* For each such setting there is an integer $a$ and width $`0\le d\le L`$ such that the answer is zero at data weights below $a$ and one above $`a+d`$. Inside this interval the increasing function is arbitrary. Constants are allowed.

**Claim.** Even allowing these gates, computing the seed on its face requires more than $`2^{L/4}`$ gates for large $n$. For fixed $b$ this is $`2^{\Omega(c)}`$ where $`c=\Theta(\log n\sqrt{\log\log n})`$. It suffices to require acceptance on the sparse positives and rejection on the dense negatives from [the seed argument](seed.md#applying-the-separator). The bound permits nonuniform gates and unrestricted depth and sharing.

## Why this answers the combination test

Take $q$ NOT inputs to be the successive bits of

```math
R(X)=\left\lfloor\frac{|X|}{d+1}\right\rfloor,\qquad
d=\lfloor n/2^q\rfloor .
\qquad (8)
```

The integer fits in $q$ bits. The [threshold tree](residual.md#longer-prefixes) on the original $n$ bits realizes this prefix for $`2^q`$ polynomial in $n$. Wrap any legal continuation for the fixed K3 output $F$ by the reverse majority sweep. If $z$ is the integer written on the proposed NOT outputs, the reply is

```math
[2R(X)+F(X)\ge 2(2^q-1-z)+1].
\qquad (9)
```

At the true address the answer is $`F(X)`$. Otherwise the first disagreement gives the comparison. This holds with arbitrary later negations since their answer matters only on the legal proposal. For fixed $z$ the only undecided weights span at most $d$. The reply is increasing jointly in $`X,z`$. Even cuts are just weight thresholds.

Consequently the claim applies to a positive decoder making polynomially many calls to (9), with arbitrary positive wiring for the address and with each data map a projection by constants and positive wires. Each call may have its own projection chosen after seeing the entire implementation. It even applies to $b$-variable positive substitutions and $`O(\log n)`$ arbitrary positive control bits per call, including the address, provided the resulting operation is increasing in the controls. Giving all cuts at once costs only polynomially many such calls. No assumption of independence across projections is needed.

For every fixed $C$, this excludes recovery of the seed by that method throughout

```math
\log n-\log\log n-C\le q\le \lceil\log(n+1)\rceil .
```

Indeed $`d=O(\log n)`$ there. For fixed $b$ the proof works whenever $`d=o(c)`$ as well. Recovery of an entire hard child, or any face with an active seed meeting the pin budgets, would yield the same contradiction by making that seed pivotal and pinning all other inputs. Positive local dependence cannot increase on such restriction. The statement concerns the Hamming rank (8). It does not assert cheap cuts for this rank, nor does it exclude using unrestricted circuits to choose the query data.

The allowable dependence grows a little. For any fixed $`0\lt\epsilon\lt1`$ take positive $`b\le(1-\epsilon)\sqrt{\log_2\log_2\log_2 n}`$. Then $`\log_2 H_b=b(b+1)/2+O(b\log(b+1))`$, so $`H_b=o(\sqrt{\log\log n})`$ and (7) still gives $`L/\log n\to\infty`$.

## Consequence for a redesigned circuit on full K3

Keep the same operation with raw bits now taken from the entire $n$-bit K3 input. Allow up to $j$ ordinary NOT gates anywhere, including at inputs. **Every exact K3 circuit in this larger basis still needs more than $`2^{L/4}`$ total gates.** At fixed $b$ this retains the seed exponent at the opening budget, even with polynomially many unit-cost clipped operations. In particular a decoder of Hamming-rank replies as above on the whole input can have up to $j$ explicit NOTs of its own. The width allowance in (7) applies to each reply and the cap on earlier bits applies separately at every call.

To see this, keep the $`2^j`$ bottom seeds. Pin all other seeds and the root graph high, and ignored bits low. This leaves $`2^j m`$ free bits and the OR of those seeds. Apply the disjoint OR argument of [Cruz, TR26-361, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2). Here is the closure check for the extra gates. A restriction of raw inputs preserves every local support bound and requires no new earlier inputs. Each operation is monotone jointly with all its earlier bits, so the input $`g(X,Y)`$ to the first remaining NOT is increasing. Split the copies into equal halves with answers $`f(X),f(Y)`$.

* If $`g(X,0)=1`$ on some $X$ with $`f(X)=0`$, fix that $X$ and leave $Y$ free. Monotonicity fixes the NOT everywhere and preserves the OR of the second half.
* Otherwise $`g(X,0)\le f(X)`$. Fix $`Y=0`$ and replace every use of the NOT output by one. OR the resulting answer with $`g(X,0)`$. The call is legal when this last bit is zero. When it is one the required answer is one. The new OR replaces one deleted NOT, so total gate count does not increase.

Repeat until no NOTs remain, then pin surplus copies low. A circuit no larger than the original computes the seed with the permitted positive operations, contradicting the claim at small size. This argument allows arbitrary sharing and redesign **in the specified larger basis**. The integer budget stays the same while the permitted operations expand. In particular it does not charge an ordinary NOT for an increasing oracle reply.

## One operation at a fixed control setting

Use the two input laws in [the seed proof](seed.md). Under the sparse law draw $Y$ conditional on avoiding the pinned zeros, and under the dense law draw $N$ uniformly. Ignore all pinned input coordinates when feeding the DAG. Both laws are fixed before the substitutions below. No subsequent step conditions on a gate's value.

We replace the operation by an ordinary positive circuit $P$ on raw inputs. On the sparse law it should dominate the operation, and on the dense law it should be dominated by it. For remaining dependence $r$ and integer error parameter $`T\ge L`$, keep $`H_r T\le H_b L`$. We construct a replacement with failure probability at most $`e^{-T}`$ on each side. The case $`r=0`$ is constant.

Take a maximal disjoint collection of nonempty supports of the coordinate functions. Ignore constants. Put $`M=2^{r+4}T`$.

**Many disjoint supports.** If the collection has at least $M$ members, select exactly $M$. Write $J$ for the number of their outputs that are one. Write $V$ for the number of ones on **all remaining coordinates**, including repetitions and constants. Use

```math
P=[V+T\ge a].
```

On sparse inputs with $`J\le T`$, a true answer requires $`V+J\ge a`$ and hence $`P=1`$. On dense inputs with $`J\ge8T`$, if $`P=1`$ then $`V+J\ge a+7T\gt a+d`$, forcing a true answer.

Each selected nonconstant function needs at least one of its support bits set to give a one. For $T$ selected functions that are one these bits must all be distinct. Since $`T\le u/32`$, the conditional inclusion bound (3) of [the seed proof](seed.md#avoiding-the-fixed-zeros) gives, writing $Z$ for the pinned zeros,

```math
\Pr[J\ge T\mid E]\ \le\space
(1+o(1))\binom{M}{T} r^T
\left(\frac{k}{m-|Z|}\right)^T
\ \le\ (1+o(1))\left(\frac{e 2^{r+4}r k}{m-|Z|}\right)^T
\ \le\ e^{-T}.
```

Here $E$ is the avoidance event. The parenthesis tends to zero uniformly since $`2^{b+4}b\le H_b\le u`$ and $`uk/m=O(1/\log m)`$. On the dense law the selected outputs are independent and each is one with probability at least $`2^{-r}`$ by its all-ones setting. Thus $`\mathbb E J\ge16T`$ and the multiplicative Chernoff bound gives $`\Pr[J\lt8T]\le e^{-2T}`$. These probability bounds require no estimates for $V$. Charge a positive truth table of size $`O((b+1)2^b)`$ per remaining coordinate and $`O(n^2)`$ gates for the threshold.

**Few disjoint supports.** Otherwise the union $W$ of the chosen supports has size at most $`r M`$ and meets every nonconstant support. For each assignment $y$ of $W$, restrict those raw inputs. Every coordinate now depends on at most $`r-1`$ raw bits. Use the recursive replacement $`P_y`$ with $`T'=T+r M`$, so $`H_{r-1} T'=H_r T`$. On the full cube return

```math
\bigvee_{y\in\{0,1\}^{W}}
\left(\left(\bigwedge_{j\in W:\ y_j=1} x_j\right)\land P_y(x)\right).
\qquad (10)
```

On sparse inputs take the actual assignment. On dense inputs each eligible summand corresponds to an assignment below the actual one, so monotonicity of the original operation bounds the summand by the true answer. Use a union bound over **all** settings on each law. The probability of failure is at most $`2^{|W|}e^{-T'}\le e^{-T}`$. Restricted functions ignore the pinned variables of $W$ and are still evaluated on the original two laws. A claim that the laws stay spread after conditioning on intermediate answers would be unnecessary and generally unjustified.

Along a path the sum of the cover sizes is at most $`H_bL-L`$, by telescoping the increases of $T$. Equivalently the number of leaves from $`(r,T)`$ is at most $`2^{H_rT-T}`$, by induction on the two cases. There are at most $`b+1`$ levels. The total ordinary positive size per fixed setting is at most $`2^{H_bL}n^{O(1)}`$, including (10).

## Composing the replacements

Expand the earlier bits $z$ by exactly the rule (10), without requiring complements of earlier replies. Substitute the replacements throughout the DAG, retaining one output for each original gate. With at most $`2^{L/4}`$ gates this needs at most

```math
2^{L/2+H_bL} n^{O(1)}\le 2^{u/4}
```

ordinary positive gates eventually, by (7) and $`\log n=o(u)`$. On each law the union of failure events over every gate and every setting of its earlier bits has probability at most $`2^{L/2}e^{-L}=o(1)`$. Outside those events, on the sparse law each original bit is at most its replacement by induction. The term indexed by the true earlier bits remains enabled. On the dense law the replacement bits are at most the originals, so every enabled term has an index below the true earlier bits and contributes at most the original answer. This is why the controls must be increasing even on settings that the original computation never visits.

The resulting positive circuit accepts with probability $`1-o(1)`$ under the sparse law and rejects with probability $`1-o(1)`$ under the dense law. The [last step of the seed proof](seed.md#applying-the-separator) ruled this out at the displayed size, even for those probabilistic guarantees. This proves the claim.

## What changes relative to earlier tests

[One projected cut](https://github.com/amcnamara/research-complexity/blob/23e4d67b648fc05d7930a0f725c8522d9c15f678/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/copies.md) already fails for the intact seed at width $`o(m)`$ by the two-weight comparison. The present proof sacrifices width to handle combinations, earlier replies and many overlapping local functions. The [joint replacement argument](https://github.com/amcnamara/research-complexity/blob/c38d91549e678574373b0ba6d9a93d47dd9224eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/prefix.md) requires recovering complemented signals. Here the decoder owes only the seed answer. [Fathi v1, equation (50), Theorems 90 and 104](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=82) treats matching with monotone score calls, trading the number of calls against size with different preprocessing. His weight inequalities imply narrow intervals for individual cuts. The new argument uses the Harnik–Raz laws and limits dependence at the query coordinates.

The width and the objective matter. A single extra operation with $m$ raw wires and width $m$ may simply be $h$. If the earlier-bit cap is dropped, supplying all $m$ raw bits as controls also permits $h$ even at width zero by choosing a constant for each setting. Dropping the local bound on the coordinate functions would allow one data coordinate to compute $h$ outright. At the other extreme a weight threshold of the raw input can be obtained from one even comparison by shifting with fixed ones when the required boundary fits. Such a control has a cheap ordinary monotone circuit. No hardness follows from the address count alone.

[Lean](Clip.lean) checks the two deterministic inequalities for a large disjoint collection, both interpolation directions, adaptive propagation and the budget identity. The packing, probability, gate count and K3 applications are hand proofs.
