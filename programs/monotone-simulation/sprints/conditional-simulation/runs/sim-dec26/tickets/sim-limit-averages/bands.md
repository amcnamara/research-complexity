# Two averages that preserve exact positive bands

**LIMIT · candidate for [obstruction](../../../../../../OBLIGATIONS.md).** One can take the positive part after averaging over many different isomorphism classes. The two populations in the comparison must withstand an adversarial choice. At a fixed data weight they stay the same across all tested padding weights and all columns of the experiment. The law of circuits stays the same throughout.

## The test

At order $`a`$ write $`\mathrm{HC}_a`$ for the existence of a clique of size $`\lceil a/2\rceil`$ in a labelled graph. Let $`I_m`$ consist of the integers from $`\lceil m/3\rceil`$ to $`\lfloor2m/3\rfloor`$. Use $`V`$ data vertices, $`Q=\binom V2`$ data edges, $`t`$ total vertices, $`N=\binom t2`$ input bits and $`R=(\log_2 N)^{3/2}`$. There are two versions.

* **Direct.** Use $`t=V`$. At data weight $`r\in I_Q`$ the only test weight is $`w=r`$. There are no exterior pins.
* **Padded.** Use $`t=128V`$. At each $`r\in I_Q`$ test every $`w\in I_N`$. Join a clique of size $`c=t/2-\lceil V/2\rceil`$ to the data. There are $`u=t-c-V\ge c`$ remaining independent vertices, each allowed edges only to $`c-1`$ of the joined clique. Include one permanent edge from each clique vertex to a distinct spare. Choose the omitted neighbor of each spare to respect these edges. The fixed and optional edge counts are

```math
B=\binom c2+cV+c,\qquad F=u(c-1)-c.
```

Fill exactly $`j=w-B-r`$ of the optional edges. Every setting preserves the label since a spare cannot enter a threshold clique. The count fits for all pairs at large $`V`$ since $`B+Q\lt N/3`$ and $`B+F\gt 2N/3`$ with linear slack. In the direct case put $`B=F=j=0`$. Denote the number of test weights at each $`r`$ by $`L`$, respectively one and $`|I_N|`$.

Fix one finite input-independent law of single-output DAGs at order $`t`$. Charge binary AND and OR and all unary NOTs including input negations, with wires, fan-out, sharing and constants free. Use at most $`\lfloor\log_2 N\rfloor`$ NOTs per draw. In a fixed topological order per draw the input to each NOT after **any** earlier output prefix is fixed has a positive unbounded-fan-in description of depth at most two. Require polynomial mean size and polynomial mean total description size over all prefixes, including unreachable ones. The positive continuation after freezing all NOT outputs may have arbitrary depth.

Sample the draw, an exterior filling for every possible count $`j`$, and an optional permutation of the $`t`$ vertices, all before the input. For instance take a uniform order of the optional edges, use its prefixes and then permute all vertices uniformly. The filling for $`j`$ is fixed across all pairs with that $`j`$. One may instead use fixed fillings and no exterior permutation. Use independent sampling from the circuit unless the placement is fixed. A further independent uniform permutation of the $`V`$ data vertices is **always** applied before insertion. Take $`\xi`$ to be any finite information from the first experiment, including possibly everything or nothing, excluding this further permutation.

At weight $`r`$ let the rows be vertex orbits of data graphs, separated by label. For orbit $`O`$ let $`P_{r,w,\xi}(O)`$ be the mean output on the padded graph for any representative given $`\xi`$, still averaging the data permutation. This is the uniform average **within** that orbit. Let $`Y_r`$ count labelled yes graphs at data weight $`r`$ and choose integers $`K_r\ge1`$ as below. Define

```math
\begin{aligned}
g_r&=\min_{\mu,\nu}\frac1L\sum_w\mathbb E_\xi
 \left(\mathbb E_{O\sim\mu}P_{r,w,\xi}(O)
          -\mathbb E_{O\sim\nu}P_{r,w,\xi}(O)\right)_+,\\[0pt]
g&=\frac1{|I_Q|}\sum_{r\in I_Q} g_r .
\end{aligned} \qquad (4)
```

Minimize over any two probability distributions on the yes and no orbits at $`r`$, respectively, each atom at most $`1/K_r`$. In particular they cannot depend on $`w`$ or $`\xi`$. By [the finite game (1)](flat.md) at `a013cfdf4e23417c24e6a0e37928b22de515ecbc` there is a common selector $`e(r,w,\xi)\in[0,1]`$ attaining at least $`g_r`$ against **every** such pair in the signed average without the positive part. Alternatively test only uniform sets of $`K_r`$ distinct orbits per class. In that case take the resulting minimum minus $`1/\sqrt{K_r}`$, floored at zero, as the guaranteed $`g_r`$. One may impose the same test on labelled rows, with a fresh uniform relabelling or with no relabelling in that version. When labellings are retained as separate rows, take the row expectation on the actual specified label. Below we state the common bound for the harder orbit count.

The average with $`\xi`$ hidden is a sufficient special case by convexity. For hidden $`\xi`$, first taking worst yes and no rows separately at each weight, then taking the positive parts and averaging, gives a lower bound on (4). In the direct version this includes the [original scattered test](../sim-limit-scattered/transfer.md#quantitative-implication) at `0b4b217f4cb6b024f1494e7db5e4603cc168798b` by taking $`K_r=1`$ with the full distribution test.

## Implication and scale

Choose any fixed $`0\lt \alpha\le1`$, a sufficiently small fixed $`\delta\gt 0`$ and $`b=\lfloor\delta V^\alpha\rfloor`$. There is an absolute constant $`C_0`$ such that it suffices to require

```math
1\le K_r\le Y_r\,2^{-C_0 bV}. \qquad (5)
```

Take $`\delta`$ small enough that these ranges are nonempty. Fix the mean cost bounds. For an integer $`1/\beta`$ depending on the fixed parameters put

```math
s=\lfloor b^\beta/128\rfloor,\qquad v=128s,\qquad n=\binom s2 .
```

There are constants $`C_1,c_1\gt 0`$ such that, at all large lengths, if $`g\ge C_1/b^2`$, then whenever

```math
1\le d\le n+1,\qquad (d-1)R\le c_1 b^2g, \qquad (6)
```

**each** band of $`d`$ consecutive weights on $`\mathrm{HC}_s`$ has one positive circuit of polynomial size in $`n`$, exact on the entire band. One exponent works across widths, starts and lengths. No ordinary-size premise is needed. With $`\alpha=1`$, divergence of $`Ng/R`$ thus suffices for growing exact bands if these laws exist at every sufficiently large tested order. The integer schedule hits every large $`s`$ since $`b`$ and then $`s`$ grow without bound by steps of at most one. This is a structural nonuniform implication.

## The inner random padding

To generate dispersed rows of (4), put a second join inside the $`V`$ data vertices. Join a clique of size $`f=\lceil V/2\rceil-\lceil b/2\rceil`$ to a graph on $`b`$ vertices. Use **all** edges meeting any of the other $`V-f-b`$ vertices as optional. Put

```math
B_1=\binom f2+fb,\quad J=Q-\binom{f+b}2,\quad
k=\lceil V/2\rceil .
```

For a fixed graph of weight $`z`$ on the $`b`$ vertices and any $`r\in I_Q`$, use a uniform subset of $`h'=r-B_1-z`$ optional edges. All these counts are interior, with $`1/16\le h'/J\le 2/3`$ eventually for sufficiently small $`\delta`$. The reference row has weight $`r`$. Call the filling safe if there is no $`k`$-clique meeting an optional vertex even on completing the entire core of size $`f+b`$. On safe fillings the label is exactly $`\mathrm{HC}_b`$ of the fixed graph.

Here are details of the adaptation of [SYNTH's count (7)–(12)](../sim-synth-exceptions/rates.md#uniform-estimates-and-proof) at `e7cc664c152609d341016cf34676791d04f94b6a`. An unwanted clique with $`i`$ outside vertices requires $`i(k-i)+\binom i2\ge i(k-1)/2`$ particular optional edges. Its probability is at most $`(2/3)^{i(k-1)/2}`$ by sampling without replacement. There are at most $`2^V`$ candidates per $`i`$, enough for $`i\ge32`$. For $`1\le i\lt 32`$ the number is at most $`V^i\binom{f+b}{k-i}`$, with $`\binom{f+b}{k-i}`$ choosing only $`b-\lceil b/2\rceil+i`$ omissions. Its binary log is bounded by $`V H_2(2\delta)`$ eventually, where $`H_2`$ is binary entropy. Choose $`\delta`$ small. The unsafe probability is $`2^{-\Omega(V)}`$ uniformly.

Write $`p=r/Q`$ and $`I(p)=\tfrac34 H_2((4p-1)/3)`$. Uniformly in $`r,z`$,

```math
\log_2\binom J{h'}=QI(p)+O(bV),\qquad
\log_2 Y_r=QI(p)+O(V). \qquad (7)
```

Indeed $`J=3Q/4+O(bV)`$ and $`B_1+z=Q/4+O(bV)`$. The entropy derivative is bounded in the indicated interior range, and the log binomial estimate loses at most $`\log_2(J+1)`$. For $`Y_r`$ prescribe a single $`k`$-clique for the lower bound and union over at most $`2^V`$ choices for the upper bound. The two bounds differ by at most $`V`$ bits.

Different subsets give distinct labelled graphs. Each orbit holds at most $`V!`$ of them. Conditional on safety, each orbit therefore has mass at most $`2V!/\binom J{h'}\le1/K_r`$ by (5) and (7), since $`V\log V=o(bV)`$. For labelled rows the same bound holds without the factorial. A mixture of these safe row laws keeps the atom cap. Returning to the unconditioned distribution changes the mean of a bounded $`[0,1]`$ score by at most the unsafe probability. This estimate is paid in the original mean, before the correction. We never condition the physical circuit law on the inner subset being safe.

## One physical experiment, two reference weights

Fix the requested band. Use [the smaller graph placement (11)](../sim-limit-scattered/transfer.md#one-placement-for-the-band) on the $`b`$ vertices, with the first exterior join there replaced by the two joins above. We spell out what is independent of the input.

1. Choose the draw, exterior settings and permutation as in the test. Choose a uniform exterior count $`j\in[0,F]`$ independently. Use the same data permutation as in the test, keeping it independent of $`\xi`$. Independently choose a uniform inner count $`h\in[0,J]`$ and a uniform $`h`$-subset of the inner optional positions.
2. Within the $`b`$ vertices use a forced clique of size $`\lceil b/2\rceil-\lceil v/2\rceil`$ joined to a pool of $`\lfloor b/4\rfloor`$ vertices. Isolate the rest. Denote the new fixed ones by $`B_2`$ and the number of pool positions by $`P=\Theta(b^2)`$. Choose the auxiliary product completion $`X`$ on the pool at independent uniform bias in $`[5/32,7/32]`$ and $`S`$ a uniform independent set of $`v`$ pool vertices. Write $`m=\binom v2`$, $`H=|X_{E(S)}|`$ and $`U=\lceil m/4\rceil`$.
3. Require the [good event](../sim-limit-scattered/transfer.md#two-sets-of-free-edges) $`G`$ that $`H\in[m/8,m/4]`$, each outside pool vertex has at most $`v/3`$ neighbors in $`S`$ and the outside pool has clique number at most $`v/8`$. It fails with probability smaller than any fixed inverse power of $`N`$ since $`v`$ grows as a fixed power. On $`G`$ all replacements preserve the internal HC bit. Use the same constant inner join of the $`s`$ input vertices inside $`S`$ as in (11) there. A graph at index $`i`$ in the requested band gives $`H+U+i`$ ones inside $`S`$. Use a fresh uniform vertex bijection onto $`S`$. All these placements are independent of the two optional counts, their subsets, $`\xi`$ and the draw.
4. Compute from the **auxiliary** completion

```math
C=B_1+B_2+|X|+U,\qquad r=C+h,\qquad w=B+r+j . \qquad (8)
```

Use the draw with probability $`\mathbf1_G e(r,w,\xi)`$, extending the selector by zero off the tested pairs. Otherwise output zero. The probability is computed when fixing circuits, independently of their eventual inputs. The physical counts for an input at index $`i`$ are $`r+i`$ and $`w+i`$.

**Reference comparison.** For any fixed $`X`$, each requested pair $`(r,w)`$ occurs once in (8). The count $`h=r-C`$ and all $`h-i`$ lie in a fixed interior fraction of $`[0,J]`$. This follows by the same margins as in (7) since $`B_2+|X|\le\binom b2`$ and $`U+n=o(Q)`$. Count $`j`$ fits by the outer placement. At fixed $`r`$ the reference experiment uses a uniform inner subset of size $`h-i`$ for input index $`i`$, leaving $`j`$ unchanged. Both reference weights are then exactly $`r,w`$.

For a fixed yes input at index $`i`$ and no input at index $`a`$, reindex the sum over counts by $`r,w`$ **before averaging the completion**. The pair has the same counting mass $`1/((J+1)(F+1))`$ at every completion. Conditional on $`G`$, the distribution of the $`b`$-graph for each input does not depend on $`w`$ or $`\xi`$. At fixed inner data its reference subset count is exactly $`r-B_1-z`$ as in (7). Replace it by a safe subset at that count. Thus for each $`r`$ the two resulting distributions on data orbits have the required labels and atom bounds, and are independent of $`w,\xi`$. The fresh data permutation gives the specified conditional means $`P_{r,w,\xi}`$. By (1) the average selected difference for these two populations at that $`r`$ is at least $`g_r`$. In the labelled version use the actual row laws before any additional data relabelling. Remove the safety conditioning at exponential cost. Averaging (8) gives selected reference difference at least

```math
\frac{|I_Q|L}{(J+1)(F+1)}g-o(1/b^2). \qquad (9)
```

The prefactor is bounded above and below by positive constants in **both** versions. If $`G`$ fails the output is zero. Its loss was included in (9).

**Returning to the physical counts.** At fixed exterior count $`j`$, fixed draw, all permutations, $`X,S`$ and the $`b`$-graph for one input, vary only the inner $`h`$-subset. The mean output $`y(h)`$ under a uniform subset obeys [interior variation (1)](../sim-limit-scattered/variation.md) at `96353e2ec5bafdefe6999d9382f765616d216d72` since $`J=\Theta(N)`$. Here and for the correction truncate combined cost above $`b^A`$ with $`A`$ a sufficiently large fixed integer for loss at most $`b^{-10}`$. This can be done after deriving (9) on the original table, using the original $`\xi`$ and selector on all surviving draws. For each fixed truncated draw the variation bound is uniform in all the pins. Over counts in use,

```math
\sum_h e(r,w,\xi)|y(h)-y(h-i)|\le O(iR).
```

Each step of the telescoping sum uses distinct lower indices as $`h`$ varies. This is [the selected shift (12)](../sim-limit-scattered/transfer.md#shift-only-in-the-comparison). Apply it to both inputs. Averaging $`j`$ and dividing by $`J+1`$ costs $`O((d-1)R/N)`$ in (9). Only the comparison uses two different subset counts. No selector sees the actual inner subset here.

## Correction and simultaneous correctness

Now fix **both physical settings**, the draw and the permutations outside the pool. Correct on the $`m`$ live bits before inserting the input and the independent final bijection onto $`S`$. These are different conditionings from the comparison that led to (9). The selector, without $`\mathbf1_G`$, is a function bounded by one of the pool count $`|X|`$ by (8). It need not be smooth, and it is independent of $`S`$ conditional on this completion and the exterior. This is why both changes of weight used the same inner shift.

Use [the signed correction (13)–(14)](../sim-limit-scattered/transfer.md#signed-correction-on-the-other-pool) at `0b4b217f4cb6b024f1494e7db5e4603cc168798b`, with $`b`$ the order for the raw argument. To check the scale, take

```math
A\text{ with mean cost including padding }\le b^{A-10},\quad
l=4(A+8),\quad \lambda=\frac1{64l(l+2)^2},\quad \beta=\lambda/16 .
```

The NOT cap is $`O_\alpha(\log b)`$, with polynomially many prefixes in $`b`$. The switching tail prefactor $`4^q`$ remains polynomial for $`q=\lfloor\log_2 N\rfloor`$. The restriction estimates at order $`b`$ use pool size $`\Theta(b^2)`$ even when $`b=o(V)`$. Specifically [the raw proof (9)–(11)](../sim-limit-raw/bands.md#compare-to-the-signed-sum) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d` discards the two-position transcript and one-position transcript with multiple output positions, keeps constant-transcript positive continuations and constants, and corrects literals. A fall is replaced by one, a rise by zero with probability $`r_f`$, the normalized guard read probability at the literal's edge $`f`$. The subtracted coefficient $`u_*`$ on that edge is $`-1`$ for a fall and $`r_f`$ for a rise, zero otherwise. With $`y`$ now the actual output on the auxiliary completion,

```math
\mathbb E\left|u_*-\sum_{f\in E(S)}r_f\Delta_f y\right|
 \le m(\eta+J_*)+J_*=o(1/b^2),
```

where $`\eta\le2b^{-6}+O(q^2 b^{2/100+3\beta-21/8})`$ and $`J_*=O((m/P)b^{-\lambda}(\log b)^4)`$. Discards cost at most $`\eta+J_*`$. These bounds precede selection. They use $`4\beta\lt\lambda`$ and hold at every fixed exterior setting since pins preserve the frozen descriptions. In particular no law conditional on the input reaching a particular transcript has been substituted.

Remove $`\mathbf1_G`$ at negligible cost using $`|u_*|\le1`$, apply the estimate just given, then average the sum over $`S`$ with edge inclusion probability $`m/P`$. The [arbitrary multiplier estimate (4)](../sim-limit-scattered/variation.md#moving-the-multiplier-past-a-read) for the stopped tree at pool scale gives

```math
\frac1m|\mathbb E[\mathbf1_G e(r,w,\xi)u_*]|
 \le \frac1P\left|\mathbb E\left[e(r,w,\xi)\sum_f r_f\Delta_f y\right]\right|
           +o(1/b^2)=O(R/b^2).
```

Indeed the demand on the query tree is still $`O(\log b)`$ reads outside a negligible tail, with retention of order $`1/\log b`$. The multiplier is fixed as a function of weight at each exterior setting and draw. The distinguished internal position sees mean $`(H+U+i)/m`$ on the yes graph and $`(H+U+a)/m`$ on the no graph under the fresh bijection. The offset cancels, so (9) yields positive draws with gap at least

```math
c_2 g-O((d-1)R/b^2)-o(1/b^2),\qquad c_2\gt0. \qquad (10)
```

Choose the constants in (6) to leave at least $`1/b^2`$. Fix $`O((n+1)b^4)`$ independent positive draws. Hoeffding and a union bound give one list within $`1/(4b^2)`$ of every mean on the band since there are at most $`2^n`$ words. A single integer count threshold separates the two classes. For one class use a constant. The count table costs quadratic size in the list length, and each retained draw costs at most $`b^A+O(1)`$. All exponents are fixed in advance and $`n=\Theta(b^{2\beta})`$. No factor for the number of orbits, selectors or subsets enters the gate count. The union bound is applied to empirical deviations **after** obtaining the common gap, never to a requirement that one placement be good for all words.

## Verification boundary

[Pads.lean](Pads.lean) checks simultaneous shift and uniqueness of the two counts, the orbit fibre bound for an injection, the cost of removing a conditional tail and summing row gains with column variation costs. The four declarations passed with only propext, Classical.choice and Quot.sound in [the same pinned setup](flat.md#verification). [pads.py](pads.py) checks 502 safe and 984 unsafe fillings in a small example, 4,016 safe data completions, 245,824 endpoint combinations and 4,320 two-count sums. In 785 sums a positive reference comparison became nonpositive before charging variation. The graph argument, estimates, earlier signed correction and full transfer remain hand proofs pending review.
