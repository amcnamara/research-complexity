# Scalar ranks under adaptive probes

[The repeated increases](rise.md) and [the adaptive restriction bound](restriction.md) combine. Even after a small constant fraction of adaptively chosen coordinates, the remaining rank range must typically be large. This gives a stronger width bound for ranks that admit short ways of changing one endpoint on a face. It allows an uncontrolled remainder and arbitrary redesign of the comparison circuits.

Use the [fixed seed and bias interval](restriction.md#statement). Fix $`A\gt0`$ and put

```math
L=\log_2 n,\qquad d=\max(4,\lceil AL\rceil),\quad
\tau=k/m,\qquad M=\left\lfloor\frac{1}{2^{23}d\tau}\right\rfloor .
```

Here $`2d\le c`$ eventually and $`M=\Theta_A((\log_2 L)^{3/2})`$. Let $r$ be any integer rank with every positive comparison of $`2r+h`$ of size at most $`n^A`$. Even comparisons imply monotonicity of $r$. Write $`v(F)`$ for the span of $r$ on a face $F$, its value at the top minus its value at the bottom. The full span is $u$ after normalization.

## Residual span at a stopping time

**Claim.** For some fixed $`\delta\gt0`$ and all sufficiently large lengths, any probe tree as in [the restriction proof](restriction.md#statement) of depth at most $`\lfloor\delta m\rfloor`$ ends with probability at least $`3/4`$ on a face where

```math
C_+(h_\rho)\gt 2^{\xi c},\qquad v(F_\rho)\gt M. \qquad (1)
```

There is one good event for **every** eligible rank on that leaf. The tree itself can be designed from any of them. Each choice of tree gets the probability guarantee under its own law.

For the first inequality use (R). For the second, take the same surviving positive measure $`\mu`$ of total mass at least $`1/2`$ and retain the fair acceptance bound $`\Pr_N[h_\rho(N)=1]\le2^{-\eta k/2}`$, with $`\eta`$ from that proof. Use [the moment estimate (M)](restriction.md#bound-on-moments-at-any-stop) twice. Except with additional probability $`o(1)`$ we have simultaneously

```math
\begin{aligned}
\mu\{Z:T\subseteq Z\}&\le(8\tau)^j
&& (d\le j=|T|\le 2d),\\[0pt]
\mu\{Z:T\subseteq Z\}&\le(\sqrt\tau)^j
&& (1\le j=|T|\le d).
\end{aligned}
```

For the first bound take moment order $`\lceil\log_2 m\rceil`$ as before, using $`2d\le\lfloor c/2\rfloor`$ eventually and $`d\gg\log m`$ with ratio tending to infinity. For the second take order eight. The union bound costs at most $`\exp(O(1))\sum_{j=1}^d(m\tau^4)^j=o(1)`$. Containment mass in $`\mu`$ is at most the corresponding $`W_T`$ in both cases. Choose $`\delta`$ small enough for all required events together.

On this leaf pin the probed values, keep the ambient $m$ positions with the circuit ignoring pinned slots and subtract the bottom rank. For any residual background $X$ the odd test at its current rank on $`X\cup Z`$ is a positive circuit of size at most $`2^d`$ accepting every $Z$ in the support of $`\mu`$. The index before subtracting the bottom rank gives the original address. Repeat [the estimate for two masks](rise.md#a-one-sided-estimate-at-small-density) with

```math
R=\lfloor1/(64\tau)\rfloor,\qquad
p=2^{18}d\tau,\qquad \epsilon=2^{-6d}.
```

We still have $`pR\ge2^{11}d`$ eventually. In the local loss proof use the **mass** of the missed event under $`\mu`$. If it is at least $`8^{-d}`$, the maximizing core cannot have size greater than $d$ by the first containment bound and $`8\tau R\le1/8`$. The conditional residual law is spread by maximality as before. Thus loss is below $`8^{-d}`$ per gate. The gain proof on the union of the product masks is unchanged.

The output approximator hits mass at least $`1/2-2^d8^{-d}\ge1/4`$. Condition on this hit and select a matched term as before. Here we only need a **constant** final hitting probability. By the second containment bound the selected term has spread parameter $`1/(4\sqrt\tau)`$. The [weighted hitting theorem](https://arxiv.org/pdf/2608.07611v2#page=11) gives miss probability at most $`1/8`$ at density $p$, since

```math
\frac{p}{4\sqrt{\tau}}=2^{16}d\sqrt{\tau}
\ \ge\ 256\log_2(16d)
```

eventually, using $`d=\Theta_A(L)`$ and $`k=\Theta(L(\log L)^{3/2})`$. The original circuit therefore misses with probability at most $`1/8+2^{-4d}`$.

Run the same $`\lfloor1/(4p)\rfloor`$ rounds as in [the iteration](rise.md#iteration-on-the-original-coordinates). Their cumulative product density is at most $`1/2`$, so by monotonicity the fair leaf bound controls the probability of a true seed at each round. Each expected increase is at least $`1/2`$, giving span at least $`\lfloor1/(4p)\rfloor/2\gt M`$ eventually. This is a deterministic inference from the leaf tests and applies to all eligible ranks at once.

## Width from the cost of changing the range

A **batch** on a face is any decision tree there, querying at least one fresh coordinate on each path, with the allowed conditional biases. The tree's description and internal decisions cost nothing. Its cost is the number of coordinates it probes. If its resulting subface is $`F'`$, write $`\Delta=v(F)-v(F')\ge0`$.

Suppose that whenever fewer than $`\lfloor\delta m\rfloor`$ coordinates have been fixed and $`v(F)\gt M`$, there exists a batch with

```math
\mathbb E[\mathrm{cost}\mid F]\le D\,\mathbb E[\Delta\mid F]. \qquad (2)
```

The policy, its polarity and even the reason for progress may differ on every face. We may limit the hypothesis further to faces with $`C_+(h_\rho)\gt 2^{\xi c}`$. There is no requirement to implement a batch by a circuit.

**Then $`u=\Omega(m/D)`$.** Repeatedly perform such batches while the hypothesis applies. Each consumes at least one bit, so there are at most $m$ of them. Stop between batches if a premise fails or the probe budget has been reached. Sum (2) by conditional expectation, padding stopped paths by zero. The span losses telescope and the total expected cost is at most $Du$. For a lower bound, truncate the full process precisely at $`\lfloor\delta m\rfloor`$ probes, even in mid-batch. By (1) it stops earlier with probability at most $`1/4`$, since early stops fail a premise of (1). The **full** expected cost is at least $`3\lfloor\delta m\rfloor/4`$. This proves the bound, allowing a last batch of any size.

Thus $`D=O(L)`$ proves [HOST's (3)](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#what-would-decide-the-unrestricted-comparison) for this class, with a uniform constant in the cost bound when minimizing over designs. The stronger $`D=o(L)`$ precludes width $`O(m/L)`$ there. Without any hypothesis on the rank, (1) already forces $`\Omega(m)`$ expected probes for every allowed tree that determines its exact value. One can stop even when the remaining span is at most $M$. These are bounds for restrictions under the specified laws. They impose no query model on a candidate circuit.

## Classes meeting the bound

**Short changes from either end.** Suppose each relevant face has some set of at most $e$ free positions whose all-one assignment raises the bottom rank or whose all-zero assignment lowers the top rank. Probe those positions favoring the desired bit at probability $b$, stopping on the first miss. A success drops the span by at least one and has probability at least $`b^e`$. The expected number of probes is at most $`1/(1-b)`$. Thus (2) holds with $`D=b^{-e}/(1-b)`$ and

```math
u=\Omega(m b^e).
```

This is linear for fixed $e$. Even $`e\le\log_2 L+O(1)`$ gives $`u=\Omega(m/L^\alpha)`$ with $`\alpha=\log_2(1/b)\lt1`$. One still obtains order at least $`m/L`$ at $`e\le\log_{1/b}L+O(1)`$.

A source of such ranks is **supermodular width** in [Chen, Teng and Zhang, Definitions 2 and 4](https://arxiv.org/pdf/1805.04436#page=2), [ITCS 2019](https://doi.org/10.4230/LIPIcs.ITCS.2019.24). Normalize an increasing set function $f$ by subtracting its minimum. At the bottom $X$ of a nonconstant face choose an inclusion-minimal free set $T$ with $`f(X\cup T)\gt f(X)`$. For any $`v\in T`$ its marginal at $`X\cup(T\setminus\{v\})`$ is strictly positive and at $X$ with any proper subset of these other additions it is zero. Thus if $`|T|\gt1`$, the remaining $`|T|-1`$ elements form a supermodular set. Width at most $`e-1`$ suffices for the claimed bottom change. Apply this also to the dual $`f^*(X)=f([m])-f([m]\setminus X)`$ for top changes. In particular submodular functions qualify with $`e=1`$.

**Thresholds of overlapping disjunctions.** Consider a component which tests at least $a$ of an arbitrary list of monotone DNFs, each with terms of size at most $e$. Lists may repeat entries and share any variables or gates. A nonconstant component can be fixed at expected cost at most $`a b^{-e}/(1-b)`$. While its endpoints differ, choose an undecided entry and a still possible term. Probe its remaining variables up to the first miss as above. Each attempt consumes at least one bit and has conditional success probability at least $`b^e`$. Every success makes a new entry permanently true. There are at most $a$ successes on each path, even when a single success fixes many other entries. A series of misses may fix the component to zero. Summing the conditional bounds on cost and success over the at most $m$ attempts proves the estimate. This also works for the dual, with zero favored. For a component that strictly moves the rank when it changes at either endpoint, fixing it drops the span by at least one. Consequently

```math
u=\Omega(m b^e/a)
```

for such ranks with uniform maximum parameters $`a,e`$. At fixed $e$ the number of votes required can be of order $L$ for the bound in (3) of HOST. If $`a=o(L)`$ at fixed $e$, width $`O(m/L)`$ is impossible.

**Mixtures and arbitrary residual behavior.** The component arguments apply, for example, to sums with strictly positive coefficients, followed by replacing the attained values by consecutive integers in order. Mix any of the above functions with different polarities of the available endpoint change, using the worst applicable cost. All the functions themselves are nondecreasing. Include an arbitrary nondecreasing additional summand taking at most $`M+1`$ distinct values. When $`v(F)\gt M`$, some controlled component must differ at the endpoints. Any strict favorable movement of that endpoint survives in the sum and its order indexing. This proves (2) with no probes of the additional summand and no assumption about the cost of isolating any component. The summands are a description of the proposed rank only.

## A control at the target scale

Take $`r(X)=\lfloor |X|/z\rfloor`$ with $`z=\lceil L\rceil`$. Each even cut is an ordinary positive threshold. At every nonconstant face the next bottom boundary needs at most $z$ more ones. Probe until the bottom changes or all bits run out, with probability $b$ for one. The span drops by at least one and expected cost is at most $`z/b`$ by counting successes. Thus (2) with $`D=O(L)`$ is compatible with the target width from the rank geometry alone.

Conversely a face of span at most $M$ for this rank has fewer than $`(M+1)z`$ free bits. Reaching such a face on **every** path requires $`m-o(m)`$ probes. Even with the option of stopping on an easy residual, (R) prevents early termination with high probability under the allowed laws. Hence one cannot improve the ratio to $`o(L)`$ on the required faces by a different probe policy. This is an adverse example for the method. The odd cut prices for this rank remain undetermined.

## Verification

[Batches.lean](Batches.lean) checks the aggregate cost and span inequality with a survival fraction of at least one half, the conversion of attempt costs to the threshold batch cost, and the geometric identity for a trial stopped on a miss. Represent rational weights by equiprobable tapes and sum within each layer of the tree. The `Scalar.Batches.span` and `geometric` reports list `propext` and `Quot.sound`, and `quorum` lists `propext`. The tree correspondence, probability arguments including real biases, examples and asymptotics are hand proofs.

[The finite checks](batches.py) use bias $`2/3`$ only to test batch accounting. On 7581 ranks on four bits they compare the minimal changes with both supermodular widths on 332362 nonconstant faces. There are 15162 policies with two stopping allowances, including 1554 terminal histories overshooting the cutoff. A separate 840 threshold batches use five bits with repeated and overlapping votes. These controls make no assertion about the asymptotic onset of (1).
