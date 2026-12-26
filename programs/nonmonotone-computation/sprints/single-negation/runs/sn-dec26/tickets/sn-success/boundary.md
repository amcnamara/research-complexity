# When the draws agree on the inputs to their NOT gates

**RANDOM · saving · candidate.** Consider one increasing bit with a polynomial exact source at $`p+1`$ NOTs, as in [the deletion comparison](deletion.md). With $p$ NOTs per draw and two-thirds success at every input, how much agreement between the draws suffices to compute it **exactly with $p$ NOTs**? The following two tail probabilities give a sharp test of what can be concluded from upper bounds on those probabilities alone.

* If their sum at every median is below one third by inverse polynomial slack, there is an exact polynomial-size circuit, starting even with polynomial **mean** size.
* At equality one fixed family permits the specified bounds with small **maximum** size, yet exact computation can cost nearly a square under the sparse matching premise. Unconditionally, a universal polynomial derandomization at equality, even for a fixed positive $p$, would imply polynomial exact deletion at **all** budgets.

The result concerns arbitrary redesign. The family in the second assertion is fixed before the choice of allowable tails. A high tail sum for one supplied law alone gives no lower bound on the answer.

## The statistic and the bound

Use binary AND and OR, unary NOT including on literals, free constants, inputs and wires, unrestricted depth and reuse. Use an input-independent external law. Choose a topological order for each circuit. Let $V$ be the word of **inputs** to its NOTs in that order, padded with trailing zeros up to $p$ and read as an integer with the first bit most significant. Write $`W=2^p`$. The chosen order is part of the witness. Let $`r(x)`$ be the lower median of $V(x)$, the least integer with cumulative mass at least half. Set empty maxima to zero. Define

```math
L_j=\max_{x:r(x)=j}\Pr[V(x)\lt j],\qquad
U_j=\max_{x:r(x)=j}\Pr[V(x)\gt j],\qquad
B=\max_{0\le j\lt W}(L_j+U_j).
\qquad (1)
```

The two maxima for one $j$ may occur on **different inputs**. Always $`L_0=U_{W-1}=0`$. The common word may vary with the input, and no particular draw has to agree with all those words.

**Upper bound.** Suppose $`B\le 1/3-\delta`$ for $`0\lt\delta\le1/3`$ and mean size $s$. For $`m=64(n+1)\lceil1/\delta\rceil^2`$ we have

```math
S_p(f)\le O\big(m(s+1)+(p+1)m^2+W\big).
\qquad (2)
```

For $`p\ge\lceil\log_2(n+1)\rceil`$ use the separate polynomial bound below instead if $W$ is large. The source at $`p+1`$ and monotonicity are unnecessary for (2).

### One list for every word

For a draw with output $Y$ consider the odd comparison

```math
Z_j=[2V+Y\ge2j+1].
```

At $`r(x)=j`$ it can lose a true vote only below $j$, and gain a false one only above $j$. Hence at that median

```math
\begin{aligned}
f(x)=1&\ \Longrightarrow\ \mathbb E Z_j\ge 2/3-L_j,\\[0pt]
f(x)=0&\ \Longrightarrow\ \mathbb E Z_j\le 1/3+U_j.
\end{aligned}
```

These bounds leave a gap at least $`\delta`$. Also $`\Pr[V(x)=r(x)]\ge 1-B`$. Take $m$ independent draws. Require at every word that the empirical fraction equal to its median loses at most $`\delta/4`$, and that the empirical mean of its own odd comparison deviates in the harmful direction by at most $`\delta/4`$. The [bounded sum inequality](https://doi.org/10.1080/01621459.1963.10500830) gives total failure probability at most $`2^{n+1}\exp(-m\delta^2/8)\lt 1/4`$. Markov adds at most a quarter for total gates exceeding $`4m(s+1)`$. Fix one list meeting all requirements. Strictly more than half its entries have the true median word at every input. Neither the probabilities nor the map $`x\mapsto r(x)`$ will be supplied on input.

### Computing that median in the circuit

Advance the $m$ DAGs in parallel. At position $i$ compute their next guard inputs using the **shared** complemented answers from all previous positions. A missing gate presents zero. Take the positive majority of these $m$ guard inputs and complement that **one** bit for use throughout the next stage. Retain both signs. The strict majority of entries having the median transcript stay correct on every guard by induction. Thus these $p$ shared NOTs recover the bits of $`r(x)`$ exactly. Errors in other rows may be arbitrary.

At the end each row has its frozen answer and guard inputs under this common word. Sweep backwards from its answer. At position $i$ take majority of the frozen guard input, the saved complement of median bit $i$, and the current result. At a proposed zero this is OR with the guard, and at a proposed one it is AND. The earliest differing guard still has its actual value and settles the comparison. Earlier equalities transmit it. Thus the resulting bits are the **original** $`Z_{r(x)}`$ of the sampled rows. This is [Fathi's frozen test](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) with a data-dependent comparison word whose two signs have already been paid for.

A positive counting table on the $m$ votes gives all thresholds. For each $j$ test whether the fraction strictly exceeds the midpoint of the two bounds above, which is just a fixed integer count threshold after rounding. Its empirical slack is at least $`\delta/4`$. Select the test at the recovered word by growing binary prefix flags from the saved signs and ORing the selected bits. The flags and selection take $`O(W)`$ gates. The original binary gates are used once per row, the sweeps cost at most $4pm$, and the $`p+1`$ positive threshold tables cost at most $`(p+1)m(m+1)`$. This proves (2).

With the larger NOT allowance specified after (2), first sample a list of $`O(n+1)`$ rows with majority correct everywhere and total cost $`O((n+1)(s+1))`$ as in [the positive case](deletion.md#resources-and-immediate-comparison). It gives an ordinary exact circuit by majority. To supply both signs of the raw inputs, bisect the $`n+1`$ possible weights with one shared NOT per level, using positive weight thresholds and flags. At each selected weight $t$, a missing literal is the threshold of at least $t$ ones on the other positions. Select by the weight flags. Compute both signs of each binary gate by De Morgan duality and swap signs at the old NOTs. This costs $`O((n+1)(s+1)+(n+1)^3)`$ gates with at most $`\lceil\log_2(n+1)\rceil`$ NOTs.

### Concentration on a single transcript

The following are sharp **sufficient thresholds for a hypothesis using only the largest atom at each word**. Below, $`\eta`$ is positive inverse polynomial slack. If every word has some transcript of probability at least

```math
\begin{cases}
2/3+\eta & p=1,\\[0pt]
5/6+\eta & p\ge2,
\end{cases}
```

that transcript is the median. With one NOT only one tail at either median can be nonzero. With more NOTs each of the two tails separately is at most $`1/6-\eta`$. Apply (2). The test (1) can accept less concentrated laws when only one side of a median varies. At $p=0$ the transcript is empty and $B=0$ automatically.

Conversely an exact circuit gives $B=0$ as a point mass. Thus on a **single family**, polynomial exact size at cap $p$ is equivalent to existence of a polynomial mean law meeting (1) with inverse polynomial slack, and likewise to existence with polynomial maximum. The affirmative conclusion from a law uses numerical bounds on its actual behavior, without requiring a supplied circuit for the median. This equivalence does not say that an arbitrary successful law is concentrated.

## One family at the boundary

Fix $`p\ge1`$. Let $h$ be any nonconstant increasing bit on $`m_0`$ inputs with a one-NOT circuit of size $`s_0`$. Define the **same target for all tail allocations**

```math
F(x_1,\ldots,x_W)=\bigvee_{i=1}^{W}h(x_i)
```

on private blocks. There is an exact $`p+1`$ source and, for **any** $`0\le j\lt W`$ and $`a,b\ge0`$ satisfying

```math
a+b=1/3,\qquad j=0\Rightarrow a=0,\qquad j=W-1\Rightarrow b=0,
\qquad (3)
```

there is a law at cap $p$ with $`L_j=a`$, $`U_j=b`$ and all other tails zero, provided the seed guard takes both values. Both the source and every draw cost $`O(W(s_0+1)+W^2)`$. On the other hand

```math
S_p(F)\ge S_0(h).
\qquad (4)
```

If necessary a positive $h$ can use a dummy guard on an actual input, adding one gate to the supplied size. For a nonconstant guard its two values can be set independently on private blocks.

### Positive tests and extraction

Let $`v_i`$ denote guard input $i$ and count the true guards by $`k=\sum_i v_i`$. Use the score $`T=2k+F`$. Each block supplies two positive bits summing to $`v_i+h(x_i)`$. If the answers frozen at NOT output one and zero are $`A_i,B_i`$, take $`v_i\lor A_i`$ and $`v_i\land B_i`$. Compute all thresholds of $k$ and of $`u=k+\sum_i h(x_i)`$ by positive tables. The even cuts of $T$ are thresholds of $k$. The odd cut at $`2t+1`$ is

```math
[k\ge t]\land[u\ge t+1].
```

This uses two copies of each positive part at most and quadratic counting cost. To decode a score $`2v+y`$ on $D$ possible ranks starting at zero from its positive cuts, pad to a power of two with unreachable ranks. At each bisection depth OR the midpoint comparisons ANDed with their active flags and complement once. Propagate both signs to the active children using AND. The inputs to these NOTs in order are **exactly the binary word of $v$**, including leading zeros, since precisely one interval is active. Combine the leaf flags with their odd cuts to read $y$. This takes $`\lceil\log_2 D\rceil`$ NOTs and $`O(D)`$ gates in addition to the cuts. For $T$ use $`D=W+1`$.

For (4) take any exact receiver at cap $p$. Write $r$ for its actual transcript as an integer. It is nondecreasing along comparable inputs, since at the first differing position the preceding complements coincide and the guard is positive in the raw inputs once they are fixed. Every cut of $`2r+F`$ has positive cost at most receiver size by the backward sweep with a **fixed** word. At constant proposed bits each position costs one AND or OR in place of the freed NOT. Use the actual number of NOTs here, with no padding needed.

Start with all blocks zero. Vary each in order, fixing earlier ones to no words and leaving later ones zero. Let $l$ be the rank before varying this block. If no false setting raises it, the odd cut at $`2l+1`$ recovers $h$ on that block, since all true settings have rank at least $l$. Otherwise fix a false setting that raises it. There cannot be $W$ strict increases. This is the OR case of [Fathi, Lemma 7 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9), applied after **all** receiver choices.

### Realizing the tails

The falling pairs in the parity table on positions $`0,\ldots,2W+1`$ are $`(2d-1,2d)`$, $`1\le d\le W`$. Choose **one** pair to omit. Set both of its labels to a fair bit $c$, leaving every other label unchanged. Use probabilities

```math
\Pr[d=j]=a,\qquad \Pr[d=j+1]=2/3,\qquad \Pr[d=j+2]=b .
\qquad (5)
```

Ignore zero weights, so no illegal index is used. An input can err only when its own pair is omitted and the fair bit is wrong. The error probability is at most one third.

For this draw on a position $`T=2k+F`$, use rank and answer

```math
v=k-[k\ge d],\qquad
y=\begin{cases}c & T\in\{2d-1,2d\},\\[0pt] F & \text{otherwise}.\end{cases}
```

The new score $`2v+y`$ is nondecreasing in the old position. At the omitted pair it stays constant. All remaining falls increment $v$, and the transition into or out of the pair cannot introduce a fall. Each needed cut is therefore constant or one old cut. Now $`0\le v\lt W`$. Use the decoder with $D=W$ to realize exactly these transcripts at cost $p$ NOTs per draw.

Below level $j$ every transcript is $k$. Above $`j+1`$ every transcript is $`k-1`$. At level $j$ a fraction $a$ has $`j-1`$ and the rest $j$. At level $`j+1`$ a fraction $b$ has $`j+1`$ and the rest $j$. Both levels have median $j$. This proves (3)–(5), including the two different inputs needed to attain the tails. It also realizes largest-atom minima $2/3$ at $p=1$ and $5/6$ at $`p\ge2`$, using respectively $`j=0`$ or an interior $j$ with $`a=b=1/6`$.

### The exact decision for fixed tail bounds

Suppose that at fixed $p$ a proposed theorem assumes only nonnegative coordinatewise upper bounds on $`L_j,U_j`$ in addition to the model, success and polynomial source and mean bounds. Set the impossible endpoint tails to zero. If the largest permitted sum is below one third, (2) applies. If any permitted sum reaches one third, choose $a,b$ fitting the bounds in (3). A universal polynomial simulation under those bounds would give polynomial positive circuits for **every** polynomial one-NOT source $h$, by (4) and (5). The length multiplier $W$ is constant here. The [last-NOT reduction](deletion.md#consequences-under-full-redesign) then gives polynomial exact deletion for every schedule. The converse uses that deletion theorem on the supplied source. This is an unconditional equivalence. It does not decide either universal assertion.

There is also a version for upper and lower bounds on the **probability of each cut** separately. For each $`1\le i\lt W`$ let $`A_i\subseteq[0,1]`$ be a closed allowed set containing zero and one for $`\Pr[V(x)\lt i]`$ at every input. Put $`A_0=\{0\}, A_W=\{1\}`$. Define

```math
a_i=\max(A_i\cap[0,1/2]),\quad b_i=\min(A_i\cap[1/2,1]),\quad
D_*=\min_{0\le i\lt W}(b_{i+1}-a_i),
```

using only $`a_0`$ at the left endpoint and $`b_W`$ at the right. For a median $j$ the tails are bounded by $`a_j`$ and $`1-b_{j+1}`$. Thus $`D_*\gt2/3`$ suffices for fixed allowed sets at fixed $p$. If $`D_*\le2/3`$ take a minimizing $j$ and use weights $`a_j,b_{j+1}-a_j,1-b_{j+1}`$ in (5) instead. Each is at most two thirds. The only nontrivial possible cut values occur at $i=j$ and $`i=j+1`$, where they are respectively $`a_j`$ and $`b_{j+1}`$. They are allowed, including ties at half. This proves the same universal equivalence for these possibly disconnected sets. This last version does not assume the relaxed weights still realize (3).

One can also phrase this last test as choosing one $`h_i\in A_i`$ for each position from $`h_0=0`$ to $`h_W=1`$, with every forward increment at most two thirds. Dips are allowed. At the first crossing of one half, some $`h_j\le1/2\le h_{j+1}`$, so $`D_*\le h_{j+1}-h_j\le2/3`$. Conversely a minimizing pair meeting this bound gives such a sequence with all earlier entries zero and all later entries one. Thus at the requested success it suffices to test **two adjacent** cut probabilities.

## Quantitative separation on the very same inputs

**Conditional only here.** Use the [reviewed level comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) for a binary split. Its external input is a total increasing family with ordinary polynomial size and exponential monotone size in bit length, obtained there from Cslib Frontier's [selected degree-three matching hosts](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107). This is a source premise here. No randomized lower bound or uniform host generator is assumed. I did not rebuild that external Lean project.

For clarity, splitting the $`2^\ell`$ weights on $`m_0=2^\ell-1`$ inputs into dyadic intervals gives increasing clips by setting the answer low below and high above each interval. Singleton clips are polynomial by substituting weight tests for missing literals on one layer. Take the base-two log of the maximum positive size per level, floored at $`\ell^2`$. The product of adjacent ratios is at least $`\Omega(m_0/\ell^2)`$, so some ratio is at least $`2-o(1)`$. At that step a parent $h$ has $`S_0(h)\ge K^{2-o(1)}`$, with each of its children costing at most $K$ and $`m_0=K^{o(1)}`$. Use the guard for reaching the upper half to select the appropriate child. This is a one-NOT source of size $`O(K)`$ because the weight threshold costs only polynomial in $`m_0`$. The guard is nonconstant.

Fix $`A\gt1`$ and **any** positive integer schedule $`p(N)=o(\log N)`$. For each such seed choose the least $`N\ge K^{1/A}`$ with $`C(WK+W^2)\le N^A`$, where $`W=2^{p(N)}`$ and $C$ is a fixed sufficiently large constant. For every fixed $`\xi\gt0`$ the integer $`\lceil K^{1/A+\xi}\rceil`$ eventually qualifies. Thus $`N=K^{1/A+o(1)}`$ without assuming monotonicity of the schedule. The $`m_0 W=N^{o(1)}`$ raw inputs fit. Pad the private OR by unused inputs. Select strictly increasing lengths and use constants elsewhere.

Along these lengths the **one fixed family** satisfies

```math
S_{p+1}(F)\le N^A,\qquad
R_p^{\rm mean}(F)\le R_p^{\max}(F)\le N^A,\qquad
S_p(F)\ge N^{2A-o(1)}.
\qquad (6)
```

The upper bound works with any allocation (3). In contrast, every successful law with $`B\le1/3-\delta`$, $`1/\delta=N^{o(1)}`$, has **mean** size at least $`N^{2A-o(1)}`$. Fix the padding low while retaining every wire and the original NOT order. This can only decrease (1). Apply (2) to the remaining $`m_0 W`$ inputs, so that $`m,W,p=N^{o(1)}`$. A smaller mean $s$ would give an exact receiver of size at most $`(s+1)N^{o(1)}`$. Now (4) gives the stated price. Using the full padded length in the sampling bound would lose this conclusion.

The two-thirds success condition remains unchanged throughout. Replacing a supplied law by **any** other law is allowed in the lower bound under the stated tail constraint. The exponent obstruction leaves a possible polynomial simulation with a higher degree open. Neither (6) nor the equivalence at equality proves superpolynomial growth.
