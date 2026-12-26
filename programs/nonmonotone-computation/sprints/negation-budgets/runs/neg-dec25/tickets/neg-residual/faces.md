# How many independent edges can survive a frozen NOT?

**Decision on extraction.** In a proof required to work for every small first signal, two panels of $b$ edge bits cannot share even one bit and still guarantee a full $b$-bit residual by fixing that signal. This holds even if the proof may redesign the panel after seeing the gate. More generally, the exact worst-case number of free coordinates when freezing a prefix of $q$ NOTs is $`\lfloor N/2^q\rfloor`$. That counts coordinates alone. Requiring the output to survive can strictly reduce the guarantee.

Use one total deterministic Boolean output, binary AND and OR, paid unary NOTs including at inputs, free wires and constants, unrestricted depth and fan-out. $N$ counts distinct input positions including any controls. A face $`[x,y]`$ fixes equal coordinates to their common values and leaves the others independent. Its dimension is $`|y|-|x|`$ for Hamming weight $`|\cdot|`$. Freezing a NOT means its input is constant on the entire face, so one constant replaces its output at every consumer. A prefix is taken in a topological ordering. No restriction on subsequent dependence is imposed.

## Two panels

Let $`N=2b-r`$ with $r$ input bits in both panels. The signal

```math
g(x)=[|x|\ge\lfloor N/2\rfloor+1]
```

costs at most $`N(N+1)`$ binary gates by the usual prefix threshold table. At each prefix compute threshold $j$ by OR of the preceding threshold $j$ and the new bit AND the preceding threshold $`j-1`$. A constant-zero face has at most $`\lfloor N/2\rfloor`$ free positions. A constant-one face has at least $`\lfloor N/2\rfloor+1`$ fixed ones. Both branches therefore leave at most $`b-\lceil r/2\rceil`$ free positions. Even a substitution by constants and repeated positive wires must spend at least one changing position per essential variable. The same bound holds when the substituted variables are chosen after seeing $g$.

For example, take the OR of two side-$`m`$ bipartite perfect matching decisions, each on $`b=m^2`$ inputs. Share a proper $t$-by-$`t`$ corner, $`1\le t\lt m`$. Setting all private edges of either panel to zero leaves the other function exactly, because a row of the disabled panel is empty. Every surviving edge is essential by toggling it in a permutation containing it. But $g$ above varies on both installations. Even an alternative installation of a full smaller square by positive wires needs side at most

```math
\left\lfloor\sqrt{m^2-\lceil t^2/2\rceil}\right\rfloor .
```

With two panels sharing just the left shore and using disjoint right shores we have $r=0$. This saves vertices and leaves $`2m^2`$ independent edges. The target here is an OR of separate decisions. In a single graph one must exclude mixed witnesses. For example, give one panel the diagonal of a three-by-three square and position $`(1,2)`$, and the other the remaining positions. Enabling only $`(1,2),(3,3)`$ in the first and $`(2,1)`$ in the second makes the union perfect and neither panel perfect.

## The output constraint is a middle-interval problem

Let $T$ be nonconstant monotone, $`1\le b\le N`$. Say a monotone signal **blocks** dimension $b$ if every face of dimension at least $b$ on which it is constant has constant target. A signal blocks exactly when

```math
\begin{aligned}
T(y)=1,\ |y|\ge b &\ \Longrightarrow\ g(y)=1,\\[0pt]
T(x)=0,\ |x|\le N-b &\ \Longrightarrow\ g(x)=0 .
\end{aligned}
```

Indeed the faces $`[0,y]`$ and $`[x,1]`$ force these values, since $`T(0)=0`$ and $`T(1)=1`$. Conversely the endpoints of any nonconstant face of dimension at least $b$ satisfy the two conditions. Monotonicity makes the endpoint test exact. In particular an unrestricted adversary can always take $g=T$. A positive argument for a monotone target needs a size cap or further information about the circuit.

For $`2b\le N`$, let $M$ be minimum monotone size for agreement with $T$ on weights $`[b,N-b]`$. The minimum blocking size lies between $M$ and $`M+N(N+1)+2`$. Necessity follows on the common interval. Given a simulator $H$, take

```math
g=[|x|\ge b]\ \land\ \big([|x|>N-b]\lor H(x)\big).
```

For $`2b>N`$ the interval is empty and the median alone suffices. Thus even at $N=2b$ the full nonconstant residual can fail for a polynomial signal when $T$ has polynomial ordinary circuits. On that one layer compute each missing literal by checking for $b$ ones among the other positions, and propagate both polarities through the ordinary circuit. For $`N=2b+O(1)`$ the same qualitative conclusion follows from [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), with exponent depending on the fixed excess. This prices the obstruction. It need not fit every specified smaller gate cap. Failure to block proves only nonconstancy, which alone gives no hardness guarantee.

For a specified collection of desirable residual faces, the exact replacement test is monotone separation of all their upper endpoints (one) from all their lower endpoints (zero). A separator precludes extraction on every listed face. Without one in the given budget every allowed signal is fixed on at least one such face. The same endpoint argument applies if the collection is defined by a monotone size threshold on the restricted target.

## Several gates, including adaptive choices of faces

Write $`K=2^q`$ and $`d=\lfloor N/K\rfloor`$. For every prefix of at most $q$ NOTs, some face of dimension at least $d$ freezes it. Along a maximal chain the bits **entering** the NOTs are lexicographically nondecreasing. At the first difference, all earlier NOTs agree, so the deciding signal is monotone after those outputs are fixed. Some consecutive run has at least $`\lceil(N+1)/K\rceil=d+1`$ chain points. All points between its endpoints have the same transcript by the same comparison.

For the reverse bound use the transcript code

```math
c(x)=\left\lfloor\frac{|x|}{d+1}\right\rfloor\lt K .
```

Bisect the code range, using one NOT per depth. At each node the upper-child test is a weight threshold. OR together each node's test AND its active flag to obtain the next signal. Send this bit and its shared negation to all nodes, ANDing with parent flags to form child flags. Starting with flag one gives by induction exactly the binary expansion of $c$ at the NOT inputs. If $q$ exceeds $`\lceil\log_2(N+1)\rceil`$, use just that many gates for singleton layers. The weight table and all flags together cost $`O(N^2)`$ total gates. Identical transcripts imply a weight difference at most $d$. The bound is sharp for faces without an output requirement.

Even a sequence of adaptively chosen positive substitutions that freezes every original NOT has final image between the images of the all-zero and all-one inputs. These have the same code, hence at most $d$ original positions can change. If positive preprocessing uses arbitrary monotone circuits of total size $P$, the restricted monotone target has monotone size at most

```math
P+(d+1)2^d
```

by taking a monotone DNF on those original positions and composing. In particular, to force a superpolynomial residual against **every** polynomial prefix by this method with polynomial preprocessing requires $`d/\log N\to\infty`$ (for an eventual superpolynomial bound). Thus $`q\le\log_2 N-\log_2\log_2 N-\omega(1)`$. The bit cost $`N\ge 2^q b`$ for a guaranteed $b$-variable positive projection holds without a preassigned tree of disjoint panels.

**Scope.** This is a barrier to universal freezing arguments. It does not supply a small completion of the adversarial prefix computing a prescribed hard target, or exclude proofs exploiting constraints on such completions. It does not cover dropping semantically unused gates, correcting an unfrozen signal, promises omitting endpoints, or nonmonotone recoding. It needs no selected-host hypothesis.

## Comparison and formal coverage

* [Fathi, 23 December 2026, Lemmas 7–8 and Theorem 9, pp. 8–11](https://zenodo.org/records/25582128) orders transcripts and charges disjoint endpoint-preserving ballots at a common monotone cut budget. The majority of three reads of $`x\land(\neg y\lor z)`$ is just one such ballot. The first-signal examples above quantify over redesigned faces, independently of ballot ranks.
* [Thompson, 13 December 2026, Proposition 3, section 3](https://zenodo.org/records/25165298) prices disjoint instances even with shared vertices. The dimension calculation gives the DNF limitation for overlapping panels under the different hypothesis of universal transcript freezing. It does not give his additional clique-specific count. His Lemma 5 reproduces Cruz's OR reduction, which in one branch can correct a signal without freezing it.
* [Nunley, v0.1.0, 19 December 2026, section 14, p. 24](https://hexagonmath.org/pdf/2612.04373v1#page=24) already charges overlapping adaptive tests by expected weight increments under distributional hypotheses. Here one explicit deterministic prefix bounds the dimension of **every** frozen face, with no sample or test-price assumption.
* Compare [the earlier matching restriction](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/branches/first-inversion-restrictions-preserve-the-matching-deficiency.md) in family 040. That proof pays in side length and uses a size bound on the first signal. [Central intervals](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/2026-12-25-circuits/central-bands.md) use the same threshold padding technique for a different direction of simulation.

[Lean](Frozen.lean) checks the abstract endpoint equivalence, necessity and clipped sufficiency for the band, and the code range and weight difference arithmetic. From `lean/` run `"$HOME/.elan/bin/lean" -t0 -DwarningAsError=true ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/Frozen.lean`. Lean 4.19.0 reports `propext` and `Quot.sound`, also `Classical.choice` for `necessary`. Translation to faces, circuit realizations, complexity and applications are hand arguments. External sources are preprints or working papers. Priority and independent review remain open.
