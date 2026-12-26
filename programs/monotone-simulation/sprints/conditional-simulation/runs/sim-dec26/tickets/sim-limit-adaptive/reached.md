# Charge changes in the actual sequence of guard answers

**Model.** Native HALF-CLIQUE (HC) on $V$ labelled vertices has $`N=\binom V2`$ inputs and threshold $`\lceil V/2\rceil`$ vertices. Use one output, binary AND and OR, unary NOT (including at inputs), free constants, wires and fan-out and unrestricted depth. Positive means zero NOTs. All size claims are nonuniform.

At every sufficiently large native order suppose a finite input-independent law of mean binary size $`S=V^{O(1)}`$ uses at most $q$ NOTs per draw. Charge every draw's actual gates. The success probability is at least $`(1+\gamma)/2`$ on **each** word of weight between $`N/3`$ and $`2N/3`$. We use $`2^q=V^{O(1)}`$. The size of the advantage is part of the premise.

In topological order let $`g_{i,a}(x)`$ be the input of NOT number $i$ with prior NOT outputs fixed to the complements of the bits in $`a\in\{0,1\}^{i-1}`$. The answer transcript $`\tau(x)`$ records inputs to the NOTs, so its $i$th bit is $`g_{i,\tau_{\lt i}(x)}(x)`$. Pad early terminations with constant tests. Assume a positive unbounded-fan-in description of every frozen test, including those at unreachable prefixes, at a common fixed depth $h$ and polynomial **mean total** description size. These descriptions are for analysis. If used in the draw, charge every fan-in $b$ as $`\max(0,b-1)`$ binary gates and retain the binary cost hypothesis. For a fixed transcript, the supplied circuit with NOT outputs frozen has a positive continuation of at most the original size. No shallow assumption is imposed on that continuation.

## Start with two NOTs

There are three frozen tests, say $a$ and $`b_0,b_1`$. The actual pair is $`(a,b_a)`$. Along an increasing chain $a$ can change once, from zero to one. The second bit is increasing on each of the two resulting pieces. Thus there are at most three changes. On three raw edges of total weight $w$, take

```math
a=[w\ge2],\qquad b_0=[w\ge1],\qquad b_1=[w\ge3].
```

The second test is implemented as $`b_1\lor(\neg a\land b_0)`$ before its own NOT. Every full chain on these three inputs realizes all four pairs in order. In the other direction if both frozen second tests and the first test equal the same literal, only one change is reached. The number of tests evaluated on one word does not count the changes observed over different words.

In general the transcript increases in lexicographic order, since at the first difference the earlier prefix is identical and the frozen test increases. It has at most $`K=2^q-1`$ changes along a chain. Independent adaptive choices can also be studied this way, since the proof only needs monotonicity of each frozen test and positivity of frozen continuations. A lower example must still be realized by actual NOT gates.

## Inputs from the previous restriction

Use the [pool experiment](../sim-limit-shallow/pool.md#embedding) and [quantitative switching estimate](../sim-limit-shallow/switching.md#iteration-and-the-support-bound) at `9a99866c5e800af2857eca8ea9f3e911494447ee`. We state exactly which properties are used.

* For the target order $v$ let $`n=\binom v2`$ and take $`V=v^2`$ or $`V=v^6`$. Fix a pool of $`b=\lfloor V/4\rfloor`$ vertices with $`L=\binom b2`$ edges, join a disjoint clique of size $`\lceil V/2\rceil-\lceil v/2\rceil`$ to all of it and isolate the rest. Every image has a promised middle-third weight. In the pool choose a uniform $v$-set. Leave its internal edges live and fix the others independently high with a single common density $p$ uniform on $`[1/8,1/4]`$. Condition on all exterior pool vertices having at most $`v/3`$ live-set neighbours and no exterior pool clique of size above $`v/8`$. These events have joint probability $`1-o(1)`$ and preserve HC simultaneously on the whole smaller cube by the clique size bound. Only the finite resulting restrictions are retained. Apply an independent uniform vertex bijection to label the live set last. All embedding choices are independent of the circuit draw.
* Before conditioning, one can first thin to $`U=\lfloor bV^{-1/8}\rfloor`$ uniform pool vertices and then take the $v$-set, assigning the newly exposed edges at each stage with the same $p$. At the first stage, a fixed-depth polynomial-size circuit on the pool, even with signed literals, has at most $`V^{1/100}`$ semantically relevant remaining edges except with polynomially small probability. In detail, at most $`V^{A+6}`$ auxiliary gates give failure at most $`V^{-A-26}`$ for fixed $`A\ge1`$. With mean auxiliary size $`\le V^A`$, the larger draws cost at most $`V^{-6}`$ in probability. These estimates hold for each fixed $p$.

For comparison, take the union of the residual supports of all $K$ frozen tests. By [(9)–(11) of the pool calculation](../sim-limit-shallow/pool.md#the-mean-number-of-relevant-edges) its mean size is at most $`512K n/N`$ on the square schedule. Apply the bound separately to each padded frozen position, without any independence among them. The actual transcript depends only on this union. This gives a simple simulation at span $`d-1\le N\gamma/(2048 K)`$ for $`K\ge1`$ and inverse-polynomial $`\gamma`$.

Here are the details even for a large union. For one restricted draw with support union $T$, fix outside inputs to zero in a separate copy of that draw to recover every NOT output from $T$. Induction in circuit order shows that these outputs agree with the actual ones since every frozen test depends only on $T$. Compute both polarities of this copy by De Morgan duality, using complements only on $T$. Feed the recovered NOT outputs to the original positive part on all actual inputs. At weight $j$ on $T$, an input complement is the positive threshold for $j$ ones among the other positions of $T$. This gives a positive answer $`D_j`$ on that slice. For weight $u$ on $T$ and draw output $y$, the cuts

```math
[u+y\ge j+1]=[u\ge j+1]\lor([u\ge j]\land D_j),
\qquad 0\le j\le |T| \qquad (1)
```

realize a positive score of mean $`\Pr(y=1\mid x)+(\mathbb E |T|)|x|/n`$ by the last bijection. The expected cost is $`O(n(S+1)+n^3)`$ using shared positive prefix tables for omitted positions. Range at most $n+1$ permits polynomial simultaneous concentration as below with an extra factor $`(n+1)^2`$ in sample count and the corresponding counting cost.

## Reached transitions only

Now use the actual transcript on the pool after the fixed clique, join and isolate substitutions but **before** the random live-set experiment. For an edge $e$ and an assignment of all other pool bits let $s,t$ be the transcripts with $e$ low and high respectively. Count a change if $`s\ne t`$. Count a **possible drop** if there exists any assignment of the other pool bits with this same ordered pair at $e$ and with final output changing from one to zero. A possible drop requires a change, by positivity for fixed transcript. Existence in this definition is over the larger pool cube and is decided separately for each supplied draw. This is an upper estimate of actual drops, which may be confined to a very rare set.

Expose pool edges by independent uniform arrival times in $[0,1]$, adding them to the empty graph. Let $J$ be the expected number of changes at times in $`[1/8,1/4]`$, and $R$ the corresponding expected number of possible drops. Include the original law in both means. Thus $`0\le R\le J\le K`$. Equivalently, writing $`I_e(p)`$ for the probability of a possible drop at $e$ with other pool bits independent of bias $p$, including the law,

```math
R=\int_{1/8}^{1/4}\sum_e I_e(p)\,dp . \qquad (2)
```

Indeed conditioning the time of $e$ to be $p$ leaves exactly this law of earlier edges. This counts a simultaneous change of several transcript bits only once and ignores every off-path comparison.

**Claim.** At $`\gamma\ge1/N`$, any band of $`1\le d\le n+1`$ consecutive data weights has one polynomial-size positive answer if

```math
R(d-1)\le
\begin{cases}
N\gamma/2^{38} & V=v^2,\\[0pt]
N\gamma/2048 & V=v^6 .
\end{cases} \qquad (3)
```

In particular a zero value of $R$ has no width charge. One can always use $J$ or $K$ instead of $R$. The schedules use the advantage and transition counts at the respective larger lengths.

**Why few positions suffice.** Each bit of the actual transcript has a fixed-depth signed formula over the frozen tests. Take an OR over prior prefixes of the AND of the prescribed earlier answers and the current positive test, using the frozen descriptions along that prefix. Each earlier equality uses either a positive test or its dual on signed literals. The total auxiliary size over $q$ bits is polynomial in mean since $`2^q`$ is polynomial, and the depth is at most $h+2$. These formulas are used for switching only, with no free negations in the simulated circuit.

Apply the preceding switching estimate to all $q$ actual bits with one common first thinning, increasing $A$ to cover the whole auxiliary size. The probability of failure is at most $`2V^{-6}`$ by the mean tail and the individual gate bounds. After success the union of the actual bits' supports has size at most $`P=q V^{1/100}`$. Let $T$ now denote the relevant edge set of the **actual transcript** after the final thinning, and $`X=|T|`$. A further substitution cannot introduce relevance. Eleven distinct edges touch at least six vertices and two distinct edges touch at least three. Thus, before conditioning,

```math
\begin{aligned}
\Pr(X\gt10)&\le 2V^{-6}+P^{11}(v/U)^6=o(1/N) &&(V=v^2),\\[0pt]
\Pr(X\gt1)&\le 2V^{-6}+P^2(v/U)^3=o(1/N) &&(V=v^6).
\end{aligned} \qquad (4)
```

Here $`q=O(\log V)`$, and the exponents of $V$ in the second terms, apart from logarithms, are $`11/100-18/8`$ and $`2/100-17/8`$. Conditioning multiplies the bounds by at most two. Write $k$ for the applicable cutoff, ten or one. Replace discarded draws by zero independently of the data. On the other draws define $B$ to consist of the data positions at which flipping that bit from zero to one can lower $y$ for some fixed setting of the others. Clearly $`B\subseteq T`$. Put $`B=\varnothing`$ on discarded draws.

**Price of a downward coordinate.** Before conditioning, fix a draw and restriction with $`X\le k`$ and $`e\in B`$. Independently finish the remaining data edges with bias $p$. With probability at least $`8^{-(k-1)}`$ the other positions of $T$ match the pattern of a witness to a drop at $e$. This forces the same ordered transcript pair across $e$, whatever happens off $T$. The witness itself certifies a possible drop in the pool. We do not assume that every such completion has an actual output drop.

For each fixed $p$ the completed pool graph before conditioning has product law independent of the live set, and any given pool edge is live with probability $`n/L`$. Sum over $e$, integrate $p$ with density eight, and only then apply the factor of two for conditioning. This proves

```math
M=\mathbb E|B|\le 2\cdot8^k(n/L)R. \qquad (5)
```

Since $`L/N\to1/16`$, use $`M\le2^{36}(n/N)R`$ for $k=10$ and $`M\le512(n/N)R`$ for $k=1$.

**Paying only for those coordinates.** Identify $T$ and $B$ before the final vertex labelling. For every subset $`s\subseteq T`$ fix its indicator on $T$, and freeze the NOT outputs to the resulting constants. This is valid since the transcript depends only on $T$. The positive continuation $`C_s`$ on the other variables is the true answer for that setting. A positive answer on the slice $`u=\sum_{e\in B}x_e=j`$ is

```math
D_j=\bigvee_{s\subseteq T,\,|s\cap B|=j}
\left(C_s(x_{\mathrm{outside}})\land\bigwedge_{e\in s}x_e\right).
```

The true pattern contributes. Every other contributing pattern is contained in it and agrees on $B$ by the equal cardinality. Increasing the remaining positions one at a time cannot lower the output, by the definition of $B$. Use (1) with $B$ for the count. This construction uses at most $`2^k`$ frozen copies plus a constant number of binary gates depending on $k$. The choices of sets and witnesses are nonuniform. On the full residual cube any simulation with complements only at raw positions must include every position of $B$ since the other positions are increasing in such a simulation.

**Exactness.** The score has range at most eleven. Its mean is the original acceptance probability minus a nonnegative loss bounded by the discard mass, plus $`M|x|/n`$. The last term follows from uniform vertex labelling independent of the restricted draw. For any yes and no words of the band, (3)–(5) leave expected separation at least $`\gamma-\gamma/4-o(1/N)\ge\gamma/2`$ eventually. For $`m=\lceil2^{16}(n+1)/\gamma^2\rceil`$ independent score draws, Hoeffding and a union bound give probability at most $`2^{n+1}\exp(-m\gamma^2/(32\cdot121))\lt1/4`$ that any empirical mean errs by more than $`\gamma/8`$. Markov bounds total gate cost by four times its mean with probability at least $`3/4`$. Fix one list for the entire band. An integer separating threshold on its at most $11m$ positive bits costs $`O(m^2)`$ by a prefix table. Use a constant on a one-label band. The size bound is $`O(m(S+1)+m^2)`$ with one degree at either schedule. There are no coin inputs, real weights, or free guard circuits in the final answer.

## A sharp check on counting changes

For $`r=2^q-1`$ raw pool edges of weight $w$, use binary search on $`[0,r]`$. With $i$ prior answers, $`0\le i\lt q`$, the next guard is

```math
\left[w+\sum_{j=1}^i 2^{q-j}(1-\tau_j)\ge 2^q-2^{q-i-1}\right]. \qquad (6)
```

The summands use **earlier NOT outputs** positively. Gate cost is polynomial in $r$ by duplicating wires into a binary counting table. With any frozen prefix (6) is a raw threshold. For $`r=O(\log V)`$ a two-level positive DNF over all subsets suffices at polynomial total description cost. At the reached prefix (6) asks the next binary digit of $w$, since the earlier bits plus the tested half specify the threshold. Thus the full transcript is the binary expansion of $w$. Taking the last NOT as output gives the even-weight bit.

Along the complete random order there are $r$ reached changes and $`(r+1)/2`$ downward steps. In (2), $J=r/8$ and

```math
R=r\int_{1/8}^{1/4}\frac{1+(1-2p)^{r-1}}2\,dp\ge r/16.
```

An edge contributes precisely when the other $r-1$ marked edges have even weight, by the binomial identity. This defeats an $O(q)$ bound even for the reached charge. This control is a circuit example, without a pointwise accuracy claim. It does not preclude changing the scoring scheme or redesigning the law.

## Verification

[Reached.lean](Reached.lean) checks the ordered recursion, necessity of a transcript change at a drop, closure on a slice, equal-weight containment, the score cut and separation. Use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` via `lake env lean --trust=0 -DwarningAsError=true`. All six printed axiom sets lie within propext, Classical.choice and Quot.sound. [reached.py](reached.py) checks 216 two-test trees and 279,936 choices including positive continuations on two inputs, a relaxation allowing independent frozen branches. It tests 1,313,856 cuts, 2,046 binary-weight cases and 28 integrated jump and fall comparisons. The restriction estimates, counting arguments, sampling, and circuit constructions remain hand proofs.
