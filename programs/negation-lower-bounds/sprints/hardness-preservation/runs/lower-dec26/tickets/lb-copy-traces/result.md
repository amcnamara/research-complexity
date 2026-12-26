# No exponential count on every accepting section

**COPY · copies · candidate proof.** For each fixed $`0\lt\delta\lt1`$ let $`b=\lfloor\log_2 h\rfloor`$ and $`t=\lfloor\delta h/b\rfloor`$. Let $`F_b`$ be the [fixed three-slot matching sequence](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). In **any** one positive binary AND and OR DAG of $`s=O_\delta(h)`$ gates on the $t$ disjoint blocks, one can fix $`o(t)`$ blocks at minimal accepting words and leave the rest high so that the following holds at once for **every remaining block**.

Vary just that block over its minimal accepting words $Y$. There are only $`2^{o(b)}`$ gates that are nonconstant there. This includes gates unused by any output. In particular the number $u$ of distinct proper high sets from OR gates with incomparable child high sets cannot reach $`2^{\epsilon b}`$ in every section for any fixed $`\epsilon\gt0`$ at arbitrarily large lengths. The result holds with free inputs, constants, fan-out, arbitrary depth and sharing. It uses no assumption about physical slots.

## A common setting

Apply the [pin bound (6)](losses.md#one-circuit-along-a-chain) with $`m_i=3b`$ and with each list equal to $Y$. The all-high word accepts, and there are minimal accepting words. For example, take a perfect matching and set exactly its slots high. Choose $d$ so that $`L=4^d`$ is the largest power of four at most $`b/\sqrt{\log_2 b}`$ for large $b$. Thus $`d=\Theta(\log b)`$ and $`dL=\Theta(b\sqrt{\log b})`$.

Whenever any remaining block has at least $`2^{4L}`$ possible gate losses on its list, choose such a block and put it at a word maximizing pin losses. Each step keeps the whole input accepting for the conjunction of the blocks. The number of steps is at most

```math
\frac{32(3bt+2s)}{dL}
=O_\delta\!\left(\frac{t}{\sqrt{\log b}}\right)=o(t),
\qquad (7)
```

since $`bt=\Theta_\delta(h)`$. At termination consider any unchosen block. A gate with nonconstant high set on $Y$ starts high by positivity and can fall on some word of $Y$. Every counted OR has such a high set, since its union is proper and incomparability makes it nonempty. Thus $`u\le D\lt 2^{4L}=2^{o(b)}`$ at this section. We get one common background for all these one-block tests. There is no assertion about changing several of the remaining blocks together.

The argument tolerates a prescribed prefix of arbitrary accepting choices on any fixed fraction strictly less than one of the blocks. Start from those words and keep the rest high. The budget for all subsequent steps is still at most $2s$ pins. One may also use the list of **all** accepting words. In that version an extremal substitution can still be chosen minimal, because lowering an accepting word to a minimal one preserves every pin loss.

## What follows for a correct identity

Now additionally assume exact equality on the entire input cube,

```math
F_h(P(x))=\bigwedge_{i=1}^t F_b(x_i),
\qquad (8)
```

where the DAG supplies the $`3h`$ physical slots via one fixed map $P$. Use the [positive trace simulation (14)–(16)](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-inactive/traces.md#consequence-of-testing-every-realization) with the same $Y$ as above. It needs exactness on rejecting words as well. The [matching lower bound](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) and its [earlier review](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md#descent-and-the-fixed-host) provide the positive constant $c$ for the single free block. For $`w=3b+u+2`$ and $p$ the number of minimal elements of the set of slot vectors $`P(Y)`$ in the section, that comparison gives

```math
2^{cb}\le O(w^4+wp).
\qquad (9)
```

Here $`w=2^{o(b)}`$, so $`w^4=o(2^{cb})`$. On each remaining section of (7) this forces

```math
p\ge 2^{cb-o(b)}.
\qquad (10)
```

The argument also applies after [the universal test reduction (12)](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-inactive/repair.md#hypothesis-and-consequence) under its additional testing assumptions. Use the resulting side $`b'=\Theta(b)`$ and $`t-k`$ factors with $`(t-k)b'=\Theta_\delta(h)`$. Projections add no gates. The exponent in (10) then uses $`b'`$.

The counting question alone is settled by (7). Equation (10) is a necessary condition **given** the identity and the earlier lower bound. Even linearly many varying signals can encode an exponential antichain. To exclude (8) one would still need, for example, a reason from the physical matching or from joint correctness why those minimal vectors cannot coexist. This gives no new negation budget or exclusion of unrestricted identities.

[A component consequence](components.md) strengthens (10) to an exponential local matching cover for any spanning subgraph preserving all the positive answers on the section. [Background tests](controls.md) distinguish the mixed sections from both homogeneous cases and exhibit the limitation of counting slot vectors alone. See [verification](verification.md) for the formal scope and finite tests and [comparison](comparison.md) for earlier work.
