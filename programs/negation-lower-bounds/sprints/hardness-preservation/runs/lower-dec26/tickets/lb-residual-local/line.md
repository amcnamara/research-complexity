# One winner against simultaneous incomparable leaves

Let $h$ be the [fixed polynomial image seed](overlap.md) with acceptance cutoff $`s=\lceil k/2\rceil`$. Fix $t$ and $`\alpha\gt0`$. For $`1\le j\le t`$ let $`F_j`$ be **any Boolean function** on the same source word ignoring a set $`H_j`$ of at least $`\alpha k`$ coordinates. The functions and omitted sets may vary at every length. There is no assumption of an upper estimate, a lower estimate, or even monotonicity.

For all sufficiently large lengths there is a winning word $P$ and a losing word $N$ such that

```math
(F_j(P))_{j=1}^t=(F_j(N))_{j=1}^t. \qquad (8)
```

Moreover the winner can be chosen inside a relabelled union of a fixed number of sampled images, simultaneously with any event on those samples and the relabelling of probability $`1-o(1)`$. If all $`F_j`$ are increasing, (8) in particular yields an inclusion-minimal winner $`P_*`$ and an inclusion-maximal loser $`N_*`$ with

```math
F_j(P_*)\le F_j(N_*)\qquad\text{for every }j. \qquad (9)
```

In (9) the permitted event can constrain the original $P$ and the sampling experiment. It need not hold for an arbitrary maximal extension of $N$.

## A line of losing words

We use the finite Hales–Jewett theorem in the form of [Shraibman v2, Theorem 2](https://arxiv.org/pdf/1706.02277v2#page=1). For alphabet $`[t]`$ choose a length $a$ so that every coloring of $`[t]^a`$ by at most $`2^t`$ colors contains a monochromatic combinatorial line. A line fixes some positions and puts the same variable letter at every other position, with at least one variable position. For $`t=1`$ take $`a=1`$. With $`t=0`$ one may add an unused constant bit ignoring all positions, taking $`\alpha\le1`$.

Take $L$ so large that $`\beta L/4\ge a`$, where $`\beta`$ is from [the affine hitting lemma](hits.md). Sample the $L$ rows of [the private-set lemma](rows.md) and one independent uniform invertible affine map. The probability of obtaining (3) and at least $a$ successful relabelled private sets is bounded below by a positive constant. Indeed (3) and at least half the rows satisfying (5) hold together with probability at least $`1/2-o(1)`$. On these samples the expected number of successful rows over the map is at least $`\beta L/2`$ and the count is at most $L$. Thus the conditional probability of at least $a$ successes is at least $`\beta/4`$. This also proves the assertion about imposing additional high probability events.

Use the relabelled sets, with notation unchanged. Keep $a$ successful rows indexed by $`i\in[a]`$. Set every other private set to zero and retain the pins of (3). In each retained row choose $`x_{ij}\in K_i\cap H_j`$ for all $j$. These positions can be distinct since the omitted sets were shrunk to disjoint sets. For $`w\in[t]^a`$ start with the retained rows full and delete just $`x_{i,w_i}`$ in each row $i$. Call the result $`N_w`$. Every such word loses by (3). Color it by the entire vector of $t$ answers.

Choose a monochromatic line and form $P$ by retaining the deletions at its fixed positions and making every variable row full. This word wins by (3). For each $j$, let $`w(j)`$ be the member of the line with letter $j$ in the variable positions. The only difference between $P$ and $`N_{w(j)}`$ consists of positions in $`H_j`$. Thus

```math
F_j(P)=F_j(N_{w(j)})=F_j(N)
```

for **one** common $N$, any member of the line in its losing encoding. This is (8). When the functions are increasing, minimize $P$ among its winning subsets and maximize $N$ among its losing supersets. Monotonicity gives (9). This argument uses every alternative in the output rule simultaneously. The relation between lines and different omitted parts is the familiar partition argument of [Shraibman, Theorem 4](https://arxiv.org/pdf/1706.02277v2#page=4). Here the rows must first be found inside the given seed.

## Applying it to an arbitrary fixed projected subtree

Consider any full K3 subtree with a fixed number $`B=2^\ell`$ of bottoms. Include all its fresh leaves, for $`2B-1`$ physical words. Each position is a projection of one of the $m$ input bits or a constant. All repetitions are permitted. At a leaf the answer is $h$ of the supplied word and the score is the threshold at $s$. At a node take majority on the three answers and score $`(s_1+s_2+s_3-1)_+`$. Write $`T,S`$ for the root answer and score and $`d=S(0)`$. Suppose

```math
h(x)=0\quad\Longrightarrow\quad S(x)=d . \qquad (10)
```

A high leaf already has score one at zero. Its answer ignores at least $s$ coordinates since the fixed ones occupy at least that many slots. Apply (8) to all high answers, with $`\alpha=1/2`$, padding by dummy constants to $`t=2B-1`$ as needed. They are increasing. We show that we can require $`S(P)=d`$ as well.

For a low leaf let $`b\lt s`$ count its fixed ones and let $`v_x`$ be the multiplicity of source coordinate $x$. Its score equals the test

```math
\left[\sum_{x\in W}u_x\ge1\right],\qquad
u_x=\min\left(1,\frac{v_x}{s-b}\right)
```

on any input word $W$. If $`\sum_x u_x\le\sqrt k`$, the probability the threshold passes on the entire relabelled union of the $L$ images is at most $`Lk\sqrt k/m=o(1)`$ by the first moment, since each position has inclusion probability at most $`Lk/m`$. This estimate uses the original, unconditioned random map. Impose failure of all these thresholds in (8), possible since the number of leaves is fixed.

For all remaining low leaves, a **single losing word** raises their scores together. Take a product mask of fixed density $`p\gt0`$ sufficiently small that $`m^c p^s=o(1)`$, possible since $`c\log m=O(k)`$. It loses with probability $`1-o(1)`$ by a union bound over the polynomials. Each remaining weighted sum has mean above $`p\sqrt k`$ and variance at most its mean since $`u_x\in[0,1]`$. By Chebyshev and a union bound they all reach one with probability $`1-o(1)`$. Fix such a losing word. Its leaf scores dominate those at $P$ and hence by (10) and monotonicity $`d\le S(P)\le d`$. The same holds for $`P_*`$.

Let $`T_0`$ be the tree expression with every low leaf answer replaced by zero and all high answers unchanged. For any $x$,

```math
T_0(x)\le T(x),\qquad
S(x)=d\ \Longrightarrow\ T(x)=T_0(x). \qquad (11)
```

Indeed, every passing node has positive score. If a passing proof uses a low leaf, follow the proof from that leaf to the root. The score strictly increases over base there. At a parent with positive sum of base scores this increase persists. At a parent with zero sum, another passing child also has positive score, so the increase persists after subtraction. This proves (11), including a subtree consisting of just one leaf. It is the score implication in [the earlier local test](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/local.md#what-a-successful-local-construction-would-buy).

For the minimal winner and maximal loser just constructed, (9)–(11) give

```math
T(P_*)=T_0(P_*)\le T_0(N_*)=T(N_*).
```

This contradicts exact computation of $h$. Thus **no fixed projected subtree with constant score on losers computes the seed**, for every sufficiently large length. This proof needs no bound on how the projections were selected and no premise about the complexity of any one leaf answer.
