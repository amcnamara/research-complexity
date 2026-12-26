# A gain from comparing several fresh groups

Use the binary circuit conventions of [the adaptive result](../sim-limit-adaptive/result.md) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. Let $`N=\binom V2`$ be the input count of native HALF-CLIQUE (HC) at order $V$ and $f$ its output. Let $W$ be input weight. Assume ordinary polynomial size eventually. This gives one positive circuit for each single weight $j$ at a common polynomial degree. Compute both polarities of the ordinary gates by De Morgan duality, with the complement of position $e$ on that layer given by the test for at least $j$ ones outside $e$. Clip the resulting circuit to zero below $j$ and one above it with positive weight tests. Its output is

```math
A_j(x)=[W\gt j]\lor([W=j]\land f(x)). \qquad (1)
```

For $`j=-1,N+1`$ use constants one and zero respectively. The equality in (1) is semantic. The circuit uses the OR of $`[W\ge j+1]`$ with the AND of $`[W\ge j]`$ and the layer circuit.

**Claim.** With $`q=\lfloor\log_2 N\rfloor`$ NOTs, depth-two frozen guards and polynomial worst-case size, there is an input-independent finite law with signed advantage $`2\Pr(y(x)=f(x))-1`$ at least

```math
\Omega\left(\frac{(\log N)^{3/2}}N\right) \qquad (2)
```

on **every** word. The positive continuation on each transcript needs only one of (1). All lengths here are the original lengths.

## Find a useful density interval

Put $`k=q`$, $`a=\lfloor\log_2(k+1)\rfloor`$, $`K=2^a-1`$, $`r=q-a`$. Both $K$ and $r$ are of order $k$. Use the [nested family and prefix selector](../sim-limit-adaptive/depth.md#one-ordered-family-in-a-single-draw) with the following explicit choices. For a slot sample an input position uniformly with replacement and an independent uniform integer $u$ in $`[1,2(K+1)]`$. At index $j$ in $`[1,K]`$ use one up to $`u=K+1-j`$, the sampled bit through $`u=2(K+1)-j`$ and zero thereafter. A test $`G_j`$ is an OR of $`2^k`$ ANDs of $k$ such slots. Slots are independent, with the same slots across all $j$ of one family, so the tests decrease in $j$. For each **fixed word** the probability of $`G_j`$ is

```math
s_j(W)=1-(1-z_j^k)^{2^k},\qquad
z_j=\tfrac12(1+W/N-j/(K+1)).
```

Use $`s_0=1`$ and $`s_{K+1}=0`$. Let $T$ count true tests. Its mass at $t$ is $`s_t(W)-s_{t+1}(W)`$. Recover $T$ by $a$ NOTs as in equation (17) of the cited construction. To spell out the implementation, after $i$ bits representing $b$, their complements represent $`P-b`$ where $`P=2^i-1`$. Use the positive test

```math
\bigvee_{v=0}^P\big([P-b\ge P-v]\land G_{(2v+1)2^{a-i-1}}\big).
```

The least qualifying $v$ is $b$ and nesting gives exactly the next binary comparison. This holds at every frozen prefix. Each NOT supplies the bit complement and its input is the positive answer wire.

For the analysis choose a grid point $`j/(K+1)`$ closest to $`W/N`$ with $`1\le j\le K`$. Its distance is at most $`1/(K+1)`$. For this $j$, its predecessor when positive, all adjacent valid weights, and the intervals between them, $`z=1/2+O(1/k)`$. Hence $`2^k z^k=\Theta(1)`$. The probability is bounded away from zero and one, and its derivative with respect to $z$ is $`2^k k z^{k-1}(1-z^k)^{2^k-1}=\Theta(k)`$. Thus

```math
\Pr(T=j-1)=\Omega(1),\qquad
s_j(w+1)-s_j(w)=\Theta(k/N) \qquad (3)
```

for $`w=W-1,W`$ when the step exists. For the first bound integrate across the spacing $`1/(2(K+1))`$ or use $`1-s_1`$ when $`j=1`$. This gives a constant probability of using a useful group even near an endpoint.

## Compare at the selected index

Condition on $`T=t`$ and use $`j=\min(t+1,K)`$. For each of the remaining $r$ NOTs draw a **fresh independent family** and query its test at $j$. Using the complementary bits of $T$ the positive guard is the OR over $`v=0,\ldots,K`$ of $`[K-t\ge K-v]`$ AND the fresh test at $`\min(v+1,K)`$. Every frozen guard equals a depth-two positive test, including at unreachable prefixes. Write $X$ for the number of new yes answers. On this fixed word conditional on $t$ its law is $`\mathrm{Bin}(r,s_j(W))`$. This conditioning does not enter the fresh samples.

Independently choose $r$ uniform quantiles and prepare for each possible $j$ a table of marks. A mark is the first weight where $`s_j`$ is at least its quantile, or $`N+1`$ if none. The number $`Y_j(w)`$ of marks at most $w$ is binomial with parameters $`r,s_j(w)`$. Quantiles may be uniform positive multiples of the reciprocal of a common denominator for the finitely many rational probabilities. All choices precede the input. Quantiles may be shared between different tables since only one table is used.

Compare $`Y_j(W)`$ with $X$, accepting a strict win and choosing whether to accept ties by an independent fair coin. Conditional on $t$ the competing counts are independent and identically distributed, hence acceptance is exactly $`1/2`$. For fixed $X$ and mode this is the weight cut $`[W\ge L]`$ for the mark of rank $X$ in inclusive mode or $`X+1`$ in strict mode, adjoining sentinel ranks zero and $`r+1`$ at zero and $`N+1`$. By a second fair coin output $`A_{L-1}`$ or $`A_L`$. For a yes word the first choice can only gain, exactly when $`L=W+1`$. For a no word the second can only gain, exactly when $`L=W`$. Consequently

```math
2\Pr(y=f\mid T=t,x)-1=
\begin{cases}
\Pr(L=W+1\mid T=t,x),&f=1,\\[0pt]
\Pr(L=W\mid T=t,x),&f=0.
\end{cases} \qquad (4)
```

Both formulas use the real count at $W$. The first probability is the increase of the comparative mean when the **synthetic** weight moves from $W$ to $`W+1`$. The second uses $`W-1`$ to $W$. At $`W=N`$ for a yes label or $`W=0`$ for a no label the sentinel probability in (4) is $`1/2`$ by balance. Every bucket contributes a nonnegative gain, so no loss is hidden in an incorrect density choice.

## Exact price of ties and coincident switches

At the useful bucket take $`\delta`$ to be the synthetic probability increment from (3) on the side required by (4), and $`s=s_j(W)`$. When the synthetic sum goes from $b$ to $`b+1`$ the mean comparator increases by $`1/2`$ if $`X=b`$ or $`X=b+1`$, and otherwise by zero.

Fix a slot $i$. Its synthetic change occurs with probability $`\delta`$, independently of the other slots. At weight $W$ the two sums excluding $i$ have the same law $`\mathrm{Bin}(r-1,s)`$ independently of each other. Their equality has probability $`C=\sum_b p_b^2`$ with $`p_b`$ the binomial masses. With probability at least $`3/4`$ a sum lies within $`\sqrt r`$ of its mean by the variance bound $`r/4`$. There are at most $`3\sqrt r`$ integers there. Cauchy–Schwarz gives $`C\ge1/(6\sqrt r)`$.

Exclude any additional synthetic change, at cost at most $`(r-1)\delta`$ in the other slots. This subtraction requires no independence between their collision and their changes. When the retained event occurs the real count equals $b$ or $`b+1`$ in either direction. The events for distinct $i$ are disjoint. Thus (4) is at least

```math
\frac{r\delta}{2}\left(C-(r-1)\delta\right)=\Omega(\sqrt r\,k/N). \qquad (5)
```

Indeed $`r^{3/2}\delta=o(1)`$. For a check in the other direction, change the synthetic slots one at a time, summing the comparator increments. Each step contributes at most $`\delta\max_b\Pr(X=b)`$ by independence of the real count. On the useful interval the maximum binomial atom is $`O(1/\sqrt r)`$ by Stirling at the mode. Thus the local order in (5) is sharp. Multiplying by the constant probability in (3) proves (2).

**Costs.** Each of $`r+1`$ families uses $`O(K k 2^k)`$ binary gates, even duplicating the subformulas at each index. Positive weighted comparisons on prefix complements cost polynomially many gates by duplicating wires into counting tables with total weight at most $K$. Select $`T=t`$ by its bits and their complements, and $`X=b`$ by testing at least $b$ fresh answers and at least $`r-b`$ fresh complements. Each draw then needs at most $`(K+1)(r+1)`$ positive branches, each with one weight-layer answer and a constant number of combining gates beyond the selectors. Weight counts need $`O(N^2)`$ gates and even separate omitted-position tables cost $`O(N^3)`$. Every actual NOT is charged, and all coin decisions and rank tables are external constants.

**Wider input premise.** If a common positive answer is available on every band of $D$ weights, replace (1) by the clipped answer on $`[L-D,L-1]`$ or $`[L,L+D-1]`$, intersected with the allowed weights. For $D$ at most any fixed power of $`\log N`$ the same proof replaces $`\delta`$ by $`\Theta(Dk/N)`$, keeps the collision bound and gives signed advantage $`\Omega(D(\log N)^{3/2}/N)`$. On the central promise no interval in the probability version of (4) reaches a sentinel. Extreme weights are unnecessary for this extension.

## Checks

[Compare.lean](Compare.lean) verifies fair ties, the one-step increment, the two sides, the finite collision inequality and the cost of excluding a second change. The five axiom reports use at most propext, Classical.choice and Quot.sound, with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero and warnings as errors. [groups.py](groups.py) uses exact integer and rational checks for 43,680 mode outcomes, 84 two-sided collision estimates and 66 conditional gains after an actual small density search. Its final decimal is a display of an exact minimum. The asymptotics, independent sampling model, circuit construction and general probability arguments are hand proofs.
