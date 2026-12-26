# The advantage scale for a bounded residual guard

Fix any integer $`q\ge1`$. In an internal one-NOT circuit suppose **every** [residual guard](selector.md) has deterministic decision-tree depth at most $q$ on the data. There is no such bound on the output or the number of coin variables influencing the guard. Write $`\ell=\log_2 N`$ and prescribe any integer tape cap $`H=H(N)\ge128\ell`$. Put

```math
s_H=\min(\sqrt H,\ell).
```

**Universal decision.** [Logarithmic middle agreement](middle.md) is equivalent to obtaining signed advantage $`\lambda s_H/N`$ for one fixed $`\lambda\gt0`$ on every member of one [source class](universal.md#decision) $`V_{a,k}`$ with $`a\gt1`$, at all large lengths. Require one polynomial bound and one internally charged NOT with the stated residual restriction and tape cap. The same equivalence holds for $`U_a`$. In the forward direction one can prescribe **any** fixed $`\lambda`$, with a degree depending on it. In particular for a logarithmic tape of sufficient constant factor this gives the test at $`\sqrt{\log_2 N}/N`$. At the square of a logarithm it gives the test at $`\log_2 N/N`$.

## Entropy of the residual guard

Choose a uniform fair tape $R$ of length $H$ and label it by the entire residual Boolean function $`Z=g_R`$. Unused bits may be ignored. The base-two Shannon entropy satisfies

```math
\mathcal H(Z)\le 2^q\sqrt H. \qquad (15)
```

Here is the cube boundary argument. By the entropy chain rule and independence,

```math
\begin{aligned}
\mathcal H(Z)
&=\sum_j (1-\mathcal H(R_j\mid Z,R_{\lt j}))\\[0pt]
&\le\sum_j(1-\mathcal H(R_j\mid Z,R_{\ne j}))
=\sum_j\Pr[Z(R)\ne Z(R^{(j)})],
\end{aligned}
```

where $`R^{(j)}`$ flips bit $j$. With the other bits fixed, the label either identifies the remaining bit or gives no information. This is also [weak edge isoperimetry](https://arxiv.org/abs/1702.01675) summed over the label classes.

Now the guard is **positive jointly in coins and data** because it precedes the only NOT. Neighbors therefore have comparable labels. The accepting fraction of a tree of depth $q$ on uniform data is a multiple of $`2^{-q}`$, by adding the leaf probabilities. Distinct comparable labels differ on at least this fraction of data. Thus the last sum is at most $`2^q`$ times the average over data $x$ of the total influence on the coin cube of the positive bit $`g_R(x)`$. For fixed $x$, positivity makes this total influence equal to

```math
\mathbb E_R\left[(2g_R(x)-1)\sum_j(2R_j-1)\right]\le\sqrt H
```

by conditioning on all bits except each summand's bit and then using Cauchy–Schwarz. This proves (15). No circuit gates are being charged to an entropy computation.

Call a label heavy if its probability is at least $`N^{-1/2}`$. There are at most $`\sqrt N`$ such labels. Each depends on fewer than $`2^q`$ data positions by counting internal tree nodes. The remaining labels have total probability

```math
\theta\le \min(1,2^{q+1}\sqrt H/\ell)\le 2^{q+1}s_H/\ell . \qquad (16)
```

In particular constants occurring frequently cause no difficulty. A mere **external** list need not have comparable neighbors in its sampling space.

## From middle agreement to internal advantage

Use [sliding votes](https://github.com/amcnamara/research-complexity/blob/7fec979b68a6567eeaf8709ab3add8646a9ea0b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-literals.md#from-bands-to-votes) with width $`\lfloor C\ell\rfloor`$ from the middle assertion. This yields $`J=2N+\lfloor C\ell\rfloor`$ entries with signed advantage asymptotic to $`C\ell/(2N)`$, with literal or constant guards. Apply [(14)](selector.md) using the largest even $`m\le\min(H/2,\ell^2)`$. Then $`h=\ell+O(1)`$ there and $`m\ge8h`$ eventually. Its extra tape $2b+1$ fits the remaining cap, since $`b\le\ell+O_C(\log \ell)`$ by the window probability bound. The advantage is at least a positive absolute constant times $`C s_H/N`$ eventually for each fixed $C$. Choose $C$ large enough for the requested $`\lambda`$. The cost is polynomial by padding for this fixed band coefficient. This proves the claim even for $q=1$.

## From internal advantage to middle agreement

Take any increasing bit $f$ on a large multiple $n$ of four with ordinary size at most $n$. Constants are immediate. The following source uses a **mask chosen after seeing the circuit**, encoded as part of a larger total function chosen before the circuit.

* Begin with $2n$ data positions and $2n$ pairs of control bits. When each pair encodes a mask bit and its complement and exactly $n$ positions are marked, compact the marked positions first, in their original order. Use a [sorting network](https://doi.org/10.1145/1468075.1468121) on the control key and index, dual control wires for both directions and positive switches on data. Keep the first $n$ wires. This costs $`O(n\log^3(2n))`$ gates. On arbitrary controls run the very same positive gates.
* Apply the [inverse router](routing.md#a-small-family-of-routing-circuits) on these $n$ wires with its own $u=Cn-O(1)$ controls and then apply $f$. In that construction use, for instance, $`\delta=1/2`$ and $`C\ge\max(128,2^{k+2})`$. The permutation claim (12) uses $n$ positions, with no condition on the meaning of the bit fed by those positions. Use $N=(C+6)n+2$ with optional bounded spares. Attach the [essentiality guard](routing.md#the-single-routed-target), with enough spares to witness it. All-zero data always route to zero. Simultaneous inversion and the positive routers give source size at most $`N^a`$ and at most $L-k$ NOTs eventually. The mask and inverse router have disjoint control inputs.

Apply the guarantee just once, obtaining one internal DAG of signed advantage $`\gamma=\lambda s_H/N`$. By (16) all heavy labels together depend on fewer than $`2^q\sqrt N\lt n`$ original data positions. Mark any $n$ of the $2n$ avoiding all those positions. Freeze the mask accordingly, with every unmarked data position and spare and the essentiality guard low.

As in [the subcube argument](routing.md#why-the-guard-cannot-follow-the-routing), draw a uniform valid routing control $s$ independently of the tape, and feed $`\pi_s x`$ in order on the marked wires. The total answer is required to agree with $f(x)$ with the stated pointwise advantage on this distribution. For each tape and fixed marked word $y$, the restricted guard on the routing controls has at most $`2^q`$ leaves. Thus (12) and the small-leaf estimate still apply. In detail, the small leaves now have mass at most $`2^{q+8n}/|V|\le2^{-3n}`$ on valid controls before summing over $y$. The mean guard $G(x)$ is within

```math
e_n=2^{-n}+2^{-2n}+n^{-5}
```

of the mean with a uniform word of weight $`|x|`$ on those wires **independent** of $s$ and the tape. This conclusion uses no simultaneous constraint on the continuations.

Heavy labels have zero variation in that independent mean as the weight changes. For each other label fix $s$ first and couple the uniform words at weights $v,w$ as prefixes of one uniform ordering. They differ on any specified position with probability $`|w-v|/n`$. The label reads fewer than $`2^q`$ marked positions in total. Averaging gives

```math
|G(x)-G(x')|\le 2e_n+2^q\theta\,\big||x|-|x'|\big|/n. \qquad (17)
```

By (16) and $`N=\Theta(n)`$ choose a sufficiently small fixed $`\alpha\gt0`$ so that the right side is at most $`\gamma/2`$ on the $`\lfloor\alpha\log_2 n\rfloor`$ consecutive weights from $n/2$ for every large $n$. The conditional probability of output one separates every yes and no pair there by $`\gamma`$. Hence the mean of guard plus output separates them by at least $`\gamma/2`$. Sample $`O((n+1)/\gamma^2)`$ joint choices within error $`\gamma/8`$ on every word as in [the positive comparison](middle.md#extracting-one-positive-comparison). One positive threshold of the two cuts per draw agrees on the whole band. This proves the universal equivalence.

For a hypothesis valid simultaneously on all eligible sources at infinitely many lengths, choose the largest multiple $n$ of four with $`(C+6)n+2\le N`$ and use the bounded spares. This yields the comparison at infinitely many such $n$. As with the [other length transfers](universal.md#length-quantifiers-and-the-actual-host-decision), no eventual conclusion follows just from that subsequence.

The constant $128$ provides room for the construction. No assertion about the least constant in a logarithmic tape is intended. In particular (15) alone cannot measure the tape required when arbitrary positive functions may serve as residual guards.
