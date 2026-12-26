# The signed cost of a depth-three transcript

## Model

Put $`N=\binom V2`$, $`\ell=\log_2 N`$ and $`q=\lfloor\ell\rfloor`$. A single finite law independent of the input supplies a circuit with at most $q$ NOTs on each draw. Count unary NOTs including input negations, binary AND and OR, and the binary expansion of larger gates. Wires, fan-out, sharing and constants are free. In topological order record the **inputs** of the NOTs in a transcript $T$, padding short draws by constant tests. At each possible earlier prefix, even an unreachable one, the next test has a positive unbounded-fan-in description of depth at most three with earlier NOT outputs frozen to the complements of the answers. Assume polynomial mean binary cost and polynomial mean total auxiliary description size over the frozen tree. These additional descriptions serve the analysis. Freezing the whole transcript leaves a positive continuation of unrestricted depth.

Take an integer $A$ with the sum of the means at most $`V^{A-10}`$ eventually. Replace draws of total cost above $`V^A`$ by constant zero, losing at most $`V^{-10}`$ in probability. In this note the law is truncated. Pin all but a pool of $`L=\Theta(N)`$ bits by constants independent of the draw and bias. At bias $`p\in[1/8,1/4]`$ sample the pool word $X$ in product measure. Write $`X^{e=i}`$ for setting bit $e$ to $i$.

## Two common simplifications, one adaptive evaluation

Use the [path encoding (14)](../sim-limit-adaptive/influence.md#switching-along-the-path) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. For at most $b$ adaptive tests in DNF or CNF of width $u$, restrict with independent retention $`\eta\le1/2`$ and fix other bits independently at bias $p$. The canonical tree remembers answers across tests. It queries every unset variable of the first possible term of a DNF, using the complementary DNF for a CNF, until each answer is decided. Its maximum live path length $H$ satisfies

```math
\Pr(H\ge j)\le4^b\sum_{i=j}^{j+u-1}(128\eta u)^i
\qquad (j\ge1). \qquad (1)
```

The encoding pays for a single witnessing sequence of answers and its query blocks. The number of terms is unrestricted.

Let $`w=\lceil(A+20)\ell\rceil`$. Use the following three independent masks successively. Reveal values from $X$ for coordinates that first become fixed. Always sample the remaining masks, even after a failure.

1. Retain with probability $`1/4096`$. A bottom AND or OR has width one in its appropriate form. By (1) with $`b=u=1`$ each bottom gate simplifies to a tree of depth at most $w$ except with probability at most $`8\cdot32^{-w}`$.
2. Retain each survivor with probability $`1/(4096w)`$. Express each height-two OR as a DNF by listing the accepting paths of its child trees. For an AND concatenate the CNFs excluding rejecting paths. Literals and shorter inputs fit directly. These are width at most $w$, with the signs used only in the analysis. Conditional on the first stage including all its fixed values, (1) with $`b=1,u=w`$ again costs at most $`8\cdot32^{-w}`$ per gate to achieve decision depth at most $w$.
3. On success the same expansion at the roots makes every frozen test a DNF or CNF of width at most $w$. Retain each remaining bit with probability $`1/(4096w)`$. Evaluate **one** adaptive tree of height at most $q$ in these tests. Conditional on the first two stages, (1) gives $`4^q\sum_{i\ge j}32^{-i}`$ as an upper bound on its raw query depth tail.

The first two stages use a union bound on the original polynomially many gates, so their total failure probability is $`O(N^{-6})`$ uniformly in the truncated draw. On failure take the tree reading every live variable. For the resulting exact tree let $`H_0`$ be its maximum depth. Since $`4^q\le N^2`$, for a fixed sufficiently large $c$,

```math
\theta=\Pr(e\text{ survives})=\frac{1}{4096^3 w^2}
=\Theta(\ell^{-2}),\qquad
\Pr_p(H_0\gt cq)=O(N^{-6}). \qquad (2)
```

The final set of live positions is an independent product mask. The common simplification at the two lower levels gives no knowledge of still-live values. We have not added the worst path lengths at separate prefixes or imposed a favorable path at every frozen root.

## A bound for actual reads

For any exact tree on the remaining live bits, elide repeated reads. Let $J$ be the number actually read and $Z$ the sum of their answers minus $pJ$. Conditional on the masks, revealed assignments and fixed tree, each next fresh answer, when needed, is still a product bit of bias $p$. We use

```math
\mathbb E|Z|\le \tfrac34\mathbb E\sqrt J . \qquad (3)
```

This form keeps the square root **inside** the expectation. It is an elementary instance of the martingale estimates in [Beiglböck and Siorpaes, Theorem 1.1](https://arxiv.org/pdf/1305.6188#page=1). Here is a direct calculation for this setting. At time $j$ put $`r=\sqrt j`$, let $z$ be the centered sum so far, and take potential $`\Phi(r,z)=z^2/r-r/2`$, with $`\Phi(0,0)=0`$. If $`s=\sqrt{j+1}`$, then

```math
\mathbb E[\Phi(s,z+X_e-p)\mid\text{history}]
=\frac{z^2}{s}+\frac{p(1-p)}s-\frac s2
\le\Phi(r,z).
```

Indeed $`z^2/s\le z^2/r`$ with the initial quotient interpreted as zero. Also $`p(1-p)/s\le1/(4s)\le(s-r)/2`$ since $`(s-r)(s+r)=1`$. At termination $`|z|-3r/4\le\Phi(r,z)`$ by squaring $`|z|-r/2`$. Induction on the finite tree proves (3). Conditioning on the actual answer transcript before applying this calculation would be invalid.

## The minimum cost on the restricted function

For the rest of the proof take $p$ uniform on $`I=[5/32,3/16]`$. The fixed-bias statements including (2) hold on the larger interval as well. Given the draw, bias and restriction $`\rho`$, consider every decision tree $B$ computing $T$ exactly on that subcube with fresh live queries only. Let $`J_B`$ be its actual number of queries on $X$. Define

```math
\begin{aligned}
R&=\mathbb E_{\text{draw},p,\rho}\min_B
  \mathbb E_{X\mid\rho,p,\text{draw}}\sqrt{\min\{J_B,q\}},\\[0pt]
F&=\theta^{-1}R\le O(\ell^{5/2}).
\end{aligned}\qquad (4)
```

There are finitely many such trees after removing repeated queries, so a fixed tie rule suffices. The cost for each tree is continuous in the bias on a fixed subcube, making the selection measurable. No choice depends on a still-live bit before that bit is queried. We use this statistic of the restricted transcript only for analysis. The final circuit contains no query oracle.

The optimal tree may have long paths. Run it up through $q$ reads. If still unresolved, start the tree from (2) on the **original** restriction, simulating its own path from its root. If it asks a bit already read, use the saved answer without charging a second read. Its path in isolation on the original word is unchanged. Let $Q$ be the resulting set of distinct reads. On $`H_0\le cq`$ we have pointwise

```math
|Q|\le (1+c)\min\{J_B,q\}.
```

This holds trivially when the first tree finishes early, and on a restart $q$ reads have already taken place. On the exceptional masks use $`|Q|\le L`$. Thus

```math
\mathbb E\sqrt{|Q|}\le \sqrt{1+c}\,R+O(\sqrt L N^{-6}),\qquad
\Pr_p(|Q|\gt(1+c)q)=O(N^{-6}). \qquad (5)
```

In particular $`\mathbb E_p|Q|=O(\ell)`$ uniformly on the larger interval. The first estimate does not require the exceptional event to be independent of the path of $B$.

## Signed and unsigned estimates

Write $`b_e=\Pr(e\in Q\mid X,p,\text{draw})/\theta`$, averaging over the auxiliary masks. Then $`0\le b_e\le1`$. Membership of $e$ is unchanged on switching its own bit with every other bit and the masks fixed. A fixed bit is absent from $Q$. If live, both runs have the same restriction and agree through the decision to read it or stop. The restart also has this property. If $`T(X^{e=1})\ne T(X^{e=0})`$, every retaining mask forces a read, giving $`b_e=1`$.

For a bounded response $`|Y(X)|\le1`$ independent of the masks given the complete input, draw and bias, set $`\Delta_e Y=Y(X^{e=1})-Y(X^{e=0})`$. At fixed bias and draw, pairing the two bit settings gives

```math
\theta p(1-p)\,\mathbb E_p\sum_e b_e\Delta_e Y
=\mathbb E_p\left[Y(X)\sum_{e\in Q}(X_e-p)\right].
```

Applying (3) to the entire restarted tree, then (5), yields

```math
\mathbb E_{p,\text{draw}}\left|
  \mathbb E_{X\mid p,\text{draw}}\sum_e b_e\Delta_e Y
\right|\le O(F)+O(\theta^{-1}\sqrt L N^{-6}).
\qquad (6)
```

The response can use all unread bits and have unbounded depth. Only the transcript is computed by the read tree. In contrast the elementary unsigned estimate at every fixed $p$ is $`\mathbb E_p\sum_e b_e=\mathbb E_p|Q|/\theta=O(\ell^3)`$. In particular this bounds the sum of probabilities of a transcript change under the two settings of each position.

## Checks and scope

[Stopped.lean](Stopped.lean) proves (3) on all finite adaptive Bernoulli query trees by the potential calculation. All four printed axiom sets are within propext, Classical.choice and Quot.sound under Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero with warnings as errors. [stopped.py](stopped.py) checks 4,062 tree and bias combinations with rational lower bounds on square roots. On an overlapping adaptive guard example, 3,072 paths give 982 restarts and 846 saved reads. It checks 7,680 toggles and 4,374 conditional signed identities. The toy restart uses opposite bit orders to test stored answers. The asymptotic switching, measurable selection and conversion from circuits to product trees remain hand arguments.
