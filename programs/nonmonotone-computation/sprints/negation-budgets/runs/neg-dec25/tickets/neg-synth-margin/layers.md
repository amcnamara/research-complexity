# The width quantifier and the freedom to choose a rank

**For BAND.** One positive logarithmic coefficient suffices in the middle-layer premise. A converse from a free choice of transcript needs more than its cardinality in the argument below. There is an exact reformulation via the weights where low-rank yes inputs can interfere with high-rank no inputs. It already suffices to test padded sources whose input NOT budget is easy to meet.

Use the exact single-output [model and notation](copies.md). Write $M$ for an ambient length divisible by four, and $`D_\alpha(M)=\lfloor\alpha\log_2 M\rfloor`$ for fixed $`\alpha\gt0`$, ignoring small lengths. Let $`P_\alpha(M)`$ be the largest minimum size of a **single** positive circuit agreeing on weights from $M/2$ through $`M/2+D_\alpha(M)-1`$ with a total increasing bit of ordinary size at most $M$. Agreement is simultaneous. The circuit may depend on the whole bit and on the length.

## What would be obstructed?

Let **(M)** say that for **some** $`\alpha\gt0`$ and one exponent $B$, $`P_\alpha(M)\le M^B`$ for every sufficiently large such $M$.

[Fathi v1, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) asks about increasing functions confined to logarithmically many middle layers with polynomial cost in ordinary size and length. The question leaves the logarithmic coefficient implicit. Here confinement means zero below the band and one above. Under these conventions the question is equivalent to (M).

* For the forward direction clip an arbitrary linear-size source to the requested middle layers by AND with the lower weight threshold and OR with the threshold just above the band. This is increasing and adds $`O(M^2)`$ ordinary gates. A polynomial in this new size and $M$ is polynomial in $M$.
* From (M), consider an arbitrary interval starting at weight $l$ on $n$ bits, of at most $`C\log_2 n`$ weights for any fixed $C$. For ordinary size $s$ pad to a multiple of four $`M\ge\max(4n,s,n^{C/\alpha+1})`$ above onset, taking the least such multiple. Ignore the added variables. Restrict exactly $M/2-l$ spare bits high, which is feasible since $`M\ge 4n`$. The common simulator agrees throughout the interval. Two threshold masks give the confined function, at total cost polynomial in $n+s$. The degree may depend on $C$. The same proof gives a single degree for a fixed bounded range of coefficients.

This uses padding **before** paying for the rank, while agreement with a positive circuit is preserved by restriction. A single degree shared by arbitrary unbounded coefficients is a different requirement. The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/7d1c5de9b5cbef2983b5023256794bf3da6ace67/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth/comparison.md#a-smaller-sufficient-test-for-band) describes the corresponding exponential factor in the width. Merely diverging width does not supply a positive logarithmic coefficient.

## Exact conversion at the fixed margin

For any fixed integer $c$, let $`K=2^{p_c(N)}`$. The least block thickness certified by the [reviewed middle-interval transfer](https://github.com/amcnamara/research-complexity/blob/6daf13496888901b8adc74453c460763d0e28755/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check/review.md) to achieve at most $`p_c(N)`$ NOTs is

```math
D_*=\lceil N/K\rceil,\qquad
2^{r_N+c}\le D_*\le 2^{r_N+c+1}.
```

Indeed $`\lceil\log_2\lceil N/D\rceil\rceil\le p_c(N)`$ exactly when $`KD\ge N`$. The formula uses $N$ positive weights. If the target is one at zero it is constant. For the direct $4N$ padding in that transfer the logarithmic coefficient must cover $`D_*`$, which can approach $`2^{c+1}\log_2 N`$ near $`N=2^{2^j+1}-1`$. At $`N=2^{2^{j+1}}`$ the ratio to $`\log_2 N`$ is $`2^c`$ for large $j$. Changing the padded length by a polynomial lets one start from any positive coefficient.

There is an every-length version in the reverse direction for **hardness**. Fix $`A\ge1`$, $c$ and $`\alpha\gt0`$. Choose an integer $`h\gt\max(1,A,2^{c+1}/\alpha)`$. For **each** large multiple of four $M$ take $`N=\lfloor M^{1/h}\rfloor`$. Then $`M\ge4N`$, $`N^A\le M`$ and $`D_*\le D_\alpha(M)`$. For all ordinary sources counted by $`U_{A,c}(N)`$, pad to $M$ as above. The same simulator on the padded target can be wired to each block by changing constants. With $`J=\lceil N/D_*\rceil\le K`$, the selector of the cited review gives

```math
U_{A,c}(N)\ \le\ J P_\alpha(M)+O(N^3),\qquad
\text{NOT count at most }\lceil\log_2 J\rceil\le p_c(N). \qquad (3)
```

Thus a superpolynomial lower bound at **one fixed margin** and one fixed source exponent, even for the prescribed class $V(N)$, would obstruct (M) for every coefficient. If the lower bound beats each fixed power eventually, so does $`P_\alpha(M)`$ at every sufficiently large allowed $M$, because $`M\lt(N+1)^h`$. If the failure is only on a subsequence, use $`M=4\lceil N^h/4\rceil`$ there, whose integer $h$-th root is $N$ eventually. This obstructs an eventual polynomial upper without giving an eventual lower.

The distinction matters for [the supervisor's unbounded-margin result](https://github.com/amcnamara/research-complexity/blob/ab2962fe672f5ee2fd5f305389c277c4a36ca3fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-eventual.md#statement). At a fixed margin,

```math
\frac{2^{p_c(N)}\log_2 N}{N}\ \in\ [2^{-c-1},2^{1-c}].
```

The little-oh hypothesis there fails, and the cap $`\lfloor N/(tL_N)\rfloor`$ on the number of intervals per ballot stays bounded for $`t\ge K`$. If the margin diverges then $`D_*/\log N`$ diverges as well. A claim for each fixed $c$ with a degree depending on $c$ gives no common polynomial at those widths.

## A sufficient and necessary test allowing adaptive ranks

Use [Fathi, Lemma 7 and (6)](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). A rank $`\rho`$ assigns each word an integer in $[0,K-1]$ such that each threshold of $`2\rho+f`$ has a positive circuit of the stated size. The rank is nondecreasing by its even cuts. A $`p_c(N)`$-NOT circuit supplies such a rank at its gate cost. Conversely, polynomial-size cuts give a polynomial receiver by the [bisection argument](copies.md#transfer-at-individual-lengths). The rank need not be explicitly output.

Work on the consecutive weights

```math
I=\{\lceil3N/8\rceil,\ldots,\lfloor5N/8\rfloor\}.
```

At each $`j=1,\ldots,K-1`$ take two extrema among inputs of weights in $I$.

* Let $`a_j`$ be the **largest** weight of a yes input with $`\rho\lt j`$.
* Let $`b_j`$ be the **smallest** weight of a no input with $`\rho\ge j`$.

Ignore a boundary if either set is empty. Whenever $`b_j\le a_j`$, mark all weights in $`[b_j,a_j]`$. Take the union of the marked intervals, counting each weight just once. Call the remaining weights uncovered.

**Test.** Fix any $c$, any $`a\gt1`$ and any admissible $d$, including zero. Suppose there are constants $`\eta\gt0`$ and $B$ such that, at every sufficiently large $N$, each source eligible for $V(N)$ admits a rank as above with each score cut of size at most $`N^B`$ and at least $`\eta\lvert I\rvert`$ uncovered weights. Then (M) holds. Conversely (M) gives the test with every weight uncovered, even on the unrestricted class at each fixed ordinary degree. Thus the extra requirement has precisely the strength needed for this universal equivalence.

**Extract one comparison.** Write $u$ for the number of uncovered weights. Pick $K+1$ of them at indices $`0,e,\ldots,Ke`$ in their sorted list, where $`e=\lfloor(u-1)/K\rfloor`$. Eventually $`e\gt0`$. Name the sampled weights $`v_0,\ldots,v_K`$. Each span from $`v_i`$ through $`v_{i+1}`$ contains at least $`e+1\ge u/K`$ consecutive weights. Interior weights of a span may be marked.

Try score cut $2i+1$ on span $i$, starting with $i=0$. At that step every yes word in $I$ of weight at least $`v_i`$ has rank at least $i$, initially trivial. If the cut fails, a no word of weight at most $`v_{i+1}`$ has rank greater than $i$. Since $`v_{i+1}`$ is uncovered, every yes word at or above it in $I$ must have rank at least $i+1$. Otherwise boundary $i+1$ would mark $`v_{i+1}`$. This proves the next invariant. At $i=K-1$ no such high-rank no word exists. One of the tested cuts therefore handles an entire span, of length $`\Omega_{\eta,c}(\log N)`$. This uses the idea of separating answers in rank order from [Fathi, Lemma 8](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9). It needs no algorithm for locating the cut.

**Why this test suffices even on already cheap sources.** Take an arbitrary increasing $m$-bit source of ordinary size at most $m$, nonconstant, and set $`N=m^h`$ with fixed integer $`h\ge2`$ large enough for the following charge. Compile at most $F(m)$ NOTs and $`O(m^3)`$ gates by the single-weight construction in [the copy transfer](copies.md#consequences-and-the-order-of-the-quantifiers). Now use the [essential-input guard](https://github.com/amcnamara/research-complexity/blob/5da21bb09ab0ea735d3a211359f6f3da68001f0e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/inputs.md) on all $N$ bits, at $N$ additional gates. Choose $`ha\gt3`$. Since $`F(m)\le p_c(N)`$ eventually, this source already fits the *target* budget. It is eligible even with zero deletion.

Choose the run from the test. Set the guard low and tie enough of the $N-m-1$ fresh bits high to send the weight $m/2$ to the first weight of the run, taking $m$ divisible by four. Every possible start in $I$ permits this for large $m$. The one positive cut agrees on $`\Omega(\log m)`$ consecutive middle weights and has size at most $`m^{hB}`$. This proves (M). It only needed the special padded class just described.

**Converse.** Under (M), partition $[1,N]$ into consecutive blocks of thickness $`D_*`$ and a possibly shorter last block. Assign each word the index of its block, starting at zero, assigning zero weight to the first block too. For $f(0)=0$ the score's even cuts are weight thresholds and the odd cuts are precisely the clipped answers on the blocks. The padding argument for (3) gives polynomial positive cost for all cuts. Constant targets are immediate. This rank depends only on the weight, so $`a_j\lt b_j`$ whenever both exist. In particular, even allowing the weight partition to be chosen after seeing the function is equivalent to (M) if it has at most $K$ rank values and polynomial-size cuts.

**What the free-rank question leaves out.** The rank supplied by an arbitrary redesign can change within every weight in $I$. A bound on its range alone gives no count of uncovered weights for that rank. [The example below](#a-minimum-rank-can-reverse-every-middle-layer-at-its-cut-budget) forces such changes even at minimum width for a given cut cost. Ruling out the test at all polynomial costs or proving a general conversion from unrestricted low-rank designs remains open.

## A minimum rank can reverse every middle layer at its cut budget

For $`t\ge2`$ take core bits $x,u$, two lists $A,B$ of $t$ bits each and $t-1$ fresh bits $Y$. All $N=3t+1$ bits are essential. Set

```math
P=u\land\bigwedge A,\qquad Q=u\lor\bigvee B,\qquad Z=\bigwedge Y,\qquad
f=Z\lor P\lor(x\land Q).
```

Since $`P\le Q`$, at $x=0$ the answer is $`Z\lor P`$ and at $x=1$ it is $`Z\lor Q`$. Setting the core to zero witnesses essentiality on $Y$. With $Z=0$ each core bit is essential by the swaps below.

At positive **per-cut** gate cap $s=2t$ the rank $`\rho=x`$ works. Its nonconstant cuts in order are

```math
x\lor Z\lor P,\qquad x,\qquad x\land(Z\lor Q).
```

Each outer cut uses $t+(t-2)+2=2t$ binary gates. Fix $Y$ to any weight $`j=0,\ldots,t-2`$, so $Z=0$. On the single core layer of weight $t+1$ every positive separator depends on all $2t+2$ core bits. For each bit there is a yes set containing it that becomes a no set on replacing it by another bit.

| Bit removed | Initial ones | Replacement |
|---|---|---|
| $u$ or any member of $A$ | $u$ and all of $A$ | Any member of $B$ |
| $x$ | $x$ and all of $B$ | Any member of $A$ |
| A specified member of $B$ | $x$, that member and all but one member of $A$ | The omitted member of $A$ |

If a positive separator ignored the removed coordinate, the yes word with that bit deleted would still be accepted. It lies below the required no word. This contradicts monotonicity. A binary single-output DAG depending on $v$ variables needs at least $v-1$ gates, by counting edges in the connected ancestor graph. Restriction never increases size. Therefore each of the **full** layers $`t+1,\ldots,2t-1`$ needs at least $2t+1$ gates for a positive separator.

It follows that width zero is impossible at this cap and the displayed rank has minimum width one. At *any* width, a rank meeting the cap must have a yes word ranked strictly below a no word on each of these layers, or a single odd cut would separate that layer. Thus every such rank marks every weight in $I$ when $`t\ge13`$. A rank constant on each weight cannot work at this cap. The four-bit version with $t=1$ and $Z=0$ already separates cap two from three on weight two. In the order $x,u,A,B$, a reversed pair is $0110$ versus $1010$.

This example concerns a fixed positive cut charge. The displayed positive formula for $f$ has linear size. Spending that much on a single cut makes the rank zero and removes every mark. Thus the example refutes counting arguments that preserve the cut budget exactly. It leaves open a polynomial increase in cost, the resource allowed for arbitrary redesign.

## Why copying the confined bit alone does not prove the converse

For an increasing bit already confined to $`D=O(\log m)`$ layers at length $m$, with polynomial ordinary size, use a rank that lists the $D$ active weights separately and puts the tails in the first and last rank. Even cuts are weight tests. Each odd cut uses at most one active weight, handled by the two-sign construction in [the copy argument](copies.md#consequences-and-the-order-of-the-quantifiers), with threshold masks outside it. This gives polynomial cut size and width at most $D-1$, whether or not the whole band has a small positive circuit.

Take any $`T\le m^h`$ private copies, for fixed $h$, and a polynomial-size positive outer rule. [Fathi, Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) gives polynomial-cost width at most $T(D-1)$ at length $N=Tm$ (constant rules are immediate). For every fixed $c$,

```math
\frac{TD}{2^{p_c(N)}} = O_{c,h}\left(\frac{(\log m)^2}{m}\right) \longrightarrow 0 .
```

Consequently even a hypothetical hard confined bit in this construction already gives a polynomial receiver comfortably within the free-rank budget. [The exact copy transfer](copies.md) can move a lower bound at the margin. It cannot generate one from a claim of positive hardness on a logarithmic interval by this private-copy argument alone.
