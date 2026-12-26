# Signed changes at the positions read by the guards

## Experiment

Let $`N=\binom V2`$ and $`q=\lfloor\log_2 N\rfloor`$. Use a finite input-independent law of binary circuits with at most $q$ NOTs and polynomial mean size. For every earlier NOT prefix the next input to a NOT admits a positive depth-two description with polynomial mean total size over the tree. Use free constants, wires and fan-out, and charge both input negations and binary expansion of gates. A draw has transcript $T$ consisting of the **inputs** of the NOTs in topological order. Use complements to translate back to the NOT outputs, and pad missing tests by constants.

Choose $A$ in [(1)](anchor.md#parameters-and-comparison) large enough that the mean binary cost plus mean total auxiliary description size is at most $`V^{A-10}`$. Replace draws exceeding $`V^A`$ in total by the constant-zero circuit, losing probability at most $`V^{-10}`$. All random objects below use this modified law. Fix every coordinate outside a pool of $`b=\lfloor V/4\rfloor`$ vertices by constants, independently of the draw and of the density. Write $`L=\binom b2`$ and

```math
y(x)=C_{T(x)}(x)
```

for the output on the pool bits. Each $`C_t`$ is positive of size at most $`V^A`$, obtained by freezing the NOT outputs. The continuation may have arbitrary depth.

Sample $p$ uniformly from $`I=[5/32,7/32]`$, then $X$ on the pool with independent bits at bias $p$. All estimates at fixed $p$ below for the query procedure hold on the larger $`I'=[1/8,1/4]`$. Independently choose $S$ a uniform $v$-set in the pool, $`2\le v\le V^\beta`$, with $`\beta`$ from (1). Its $`n=\binom v2`$ internal edges are written $`E(S)`$. They will carry the smaller input later. Here the experiment includes auxiliary independent values in $X$ for those positions too. No use is made of the eventual data word.

## Which positions to charge

Use the [two-stage product restriction](../sim-limit-advantage/bias.md#switching-the-tests) at `28671e5f1665534ec0cc6654c357d9a27845a4c8`. For clarity, this mask is **independent** of the subset $S$. The first stage keeps each bit with probability $`1/4096`$. Otherwise it reveals the corresponding value in $X$. The second stage keeps a fraction $`1/(4096w)`$ independently of the surviving bits' values, with $w$ a sufficiently large fixed multiple of $`\lceil\log_2 V\rceil`$ depending on $A$. The final live mask has retention $`\theta=1/(4096^2 w)`$.

After the first restriction each bottom AND or OR has a decision tree of depth at most $w$ except with probability $`O(N^{-6})`$ for the entire family. Expand these trees so that each frozen test is a width-$w$ DNF or CNF. After the second restriction, evaluate the transcript by the [adaptive canonical trees, (14)](../sim-limit-adaptive/influence.md#switching-along-the-path) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. The tail for depth at least $j$ is at most $`4^q\sum_{i\ge j}32^{-i}`$ conditional on a successful first stage. On failure read all live inputs. These estimates apply on $`I'`$ since each bit value has probability at least $`1/8`$. Repeated reads are elided. Write $Q$ for the set of queried **live** positions. For a suitable constant $C$,

```math
\mathbb E_p |Q|=O(q),\qquad
\Pr_p(|Q|\gt C\log N)=O(N^{-6}). \qquad (3)
```

In particular the algorithm always computes $T$ exactly. It uses only the draw, masks, fixed bits and queries to date. The procedure is for analysis and nonuniform selection of positive circuits.

For fixed draw and $X$ put $`r_e=\Pr(e\in Q\mid X,\text{draw},p)/\theta`$, averaging just the auxiliary mask and any decision-tree choices. Write $`X^{e=i}`$ for setting $e$ to $i$ and $`\Delta_e y=y(X^{e=1})-y(X^{e=0})`$.

* $`0\le r_e\le1`$ since the position must survive to be queried.
* For fixed masks, membership $`e\in Q`$ does not depend on $`X_e`$. When $e$ is fixed, membership is false. When it is live, runs differing at $e$ agree until the first query there or terminate together. The same independence holds for $`r_e`$.
* If $`T(X^{e=1})\ne T(X^{e=0})`$, every mask retaining $e$ must query it, hence $`r_e=1`$.

The signed mean obeys

```math
\left|\mathbb E \sum_{e\in E(S)}r_e\Delta_e y\right|
\le O\left(\frac{n}{L}\frac{\sqrt q}{\theta}\right). \qquad (4)
```

Indeed $S$ is independent with edge inclusion $`n/L`$. On the whole pool, at fixed $p$, the two settings of a read bit give

```math
\theta p(1-p)\,\mathbb E_p\sum_e r_e\Delta_e y
=\mathbb E_p\left[y(X)\sum_{e\in Q}(X_e-p)\right].
```

The centered read sum has second moment $`p(1-p)\mathbb E_p|Q|`$ by successive conditioning, with zero increments after stopping. Apply Cauchy–Schwarz and (3). This use of [the stopped variance identity](../sim-limit-advantage/Bias.lean) includes both signs of output change and does not require the output to be computed by the query tree. Only the transcript is so computed.

## The continuation at a queried edge

For $`e\in E(S)`$ write $`K_e=E(S)\setminus\{e\}`$. Define $`A_e`$ to indicate that for at least one $`i=0,1`$ the frozen continuation $`C_{T(X^{e=i})}`$, with $`e=i`$ and the exterior as in $X$, is nonconstant on the remaining positions $`K_e`$. We will need the small bound

```math
J=\mathbb E \sum_{e\in E(S)} r_e A_e
= O\left(\frac{n}{L}\,\delta(\log N)^4\right),\qquad
\delta=V^{-\lambda}. \qquad (5)
```

This is a joint probability estimate with the adaptive choice of edge and continuation. Using an unconditional bound separately at each of the $L$ possible edges would lose the required scale.

**First, condition on $X$ and the whole query procedure.** The set $S$ stays uniform. Given $`e\in E(S)`$ it is a uniform planted set containing the two endpoints of $e$. For fixed $`X^{e=i}`$ the indicated continuation varies on $`K_e`$ exactly if it changes between the two extreme fillings. Apply [the anchored comparison (2)](anchor.md) at each setting, pinning $e$ and freezing the transcript **before** making the extreme fillings. Let $Z$ be an independent product set of bias $`\delta`$ on the entire pool and put

```math
D_e(x,Z)=C_{T(x)}(x\cup(Z\setminus\{e\}))
          -C_{T(x)}(x\setminus(Z\setminus\{e\})).
```

Thus $`D_e\ge0`$ and

```math
J\le\frac{n}{L\theta}\,\mathbb E\sum_{e\in Q}
\left(4V^{-1/2}+\sum_{i=0}^1 D_e(X^{e=i},Z)\right). \qquad (6)
```

We used $`\mathbb E[r_e A_e]=\mathbb E[[e\in Q] A_e]/\theta`$ with the data subset independently sampled. The same $Z$ can be used for all terms by linearity.

**Return to the actual bit.** Conditional on all bits except $`X_e`$, the masks, draw, $Z$ and $p$, the query indicator is unchanged by either setting of $`X_e`$. Hence the expectation of the sum over $i$ in (6) with that indicator is at most eight times the expectation with just $`D_e(X,Z)`$, since both settings have probability at least $`1/8`$. Positivity gives

```math
D_e(X,Z)\le D(X,Z)
=C_{T(X)}(X^+)-C_{T(X)}(X^-),\qquad
X^+=X\cup Z,\quad X^-=X\setminus Z .
```

The right side no longer refers to $e$. Consequently (3) gives

```math
J\le \frac{n}{L\theta}
\left(O(qV^{-1/2})+O(\log N)\mathbb E D(X,Z)+O(LN^{-6})\right).
```

No independence between $D$ and $Q$ was used.

**Integrate the shifted biases.** Pointwise,

```math
D(X,Z)\le y(X^+)-y(X^-)
 +[T(X^+)\ne T(X)]+[T(X^-)\ne T(X)]. \qquad (7)
```

The first difference is signed. The respective biases are $`p_+=(1-\delta)p+\delta`$ and $`p_-=(1-\delta)p`$. With $`F(p)=\mathbb E_p y(X)`$, the integral of $`F(p_+)-F(p_-)`$ over $I$ is at most $`\delta/(1-\delta)`$ by substitution and cancellation of the common interval, using only $`0\le F\le1`$. The law and pool substitutions do not vary with $p$.

For the indicators, couple each pair by independent uniform arrival times on the edges. This is valid for each pair separately since its joint distribution is a coordinatewise ordered product with the specified marginals. At bias $`u\in I'`$ the sum of the probabilities of a transcript change on toggling each individual edge is at most $`\mathbb E_u\sum_e r_e=O(q/\theta)`$ by (3) and the forced-query property. The expected number of changes between two biases is the integral of this sum between them. Condition on the time of each edge to see the identity. For large $V$ both intervals lie in $`I'`$ and have length at most $`\delta`$. Therefore $`\mathbb E D=O(\delta q/\theta)`$ after averaging $p$ in $I$. Substitution proves (5).

This is why strong correlations between the provisional answer and the frozen path are allowed. We first fix the path for the comparison, use the read property to remove the marked bit, then pay for changing the path in (7) over a very short bias interval.

## Checks

[Read.lean](Read.lean) verifies the signed identity at one position, resampling at both settings, enlargement of the two replacements, the transcript-change charge and the absolute sum bound. Its five printed axiom sets are within propext, Classical.choice and Quot.sound under the [pinned setup](anchor.md#comparison-and-checks). [reads.py](reads.py) checks 1,024 paired query indicators, 6,144 coupled terms and the signed score and stopping variance for five biases with overlapping adaptive tests. The integrated transition count $`7/3`$ is checked by uniform orders and beta integrals. The general probability estimates and parameter accounting are hand proofs.
