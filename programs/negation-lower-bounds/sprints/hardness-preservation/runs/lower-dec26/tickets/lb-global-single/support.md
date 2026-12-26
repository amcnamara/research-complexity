# A price for choosing one orbit at every position

**GLOBAL · candidate.** Prescribe a polynomial bound on the number of orbits in each marginal **before** setting the price of the mixed game. Then mixed adversaries and single-orbit adversaries are equivalent up to polynomial price. A constant total error budget below one suffices. The proof even gives a joint law preserving every prescribed marginal, with high probability of satisfying all links together.

## Model

Take any group of permutations of $n$ input bits preserving a Boolean output $F$. For native HALF-CLIQUE take $`n=\binom v2`$ edge bits, threshold $`\lceil v/2\rceil`$ and the full vertex action. Use [the alternating game](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#averaging-the-alternating-game) of length $t=2K-1$ links at rank capacity $K$. Position $i$ runs from zero to $t$, with yes orbits at even indices and no orbits at odd indices. Any additional prescribed restrictions to orbits at each position are allowed.

Let $`U_a`$ be uniform on orbit $a$. An invariant marginal $P_i$ is a mixture of such laws with orbit weights $`\mu_i`$. Use

```math
d_s(P,Q)=\max_G(\mathbb E_P G-\mathbb E_Q G)
```

over positive tests of size at most $s$. A positive test is a deterministic full-cube circuit with binary AND and OR, constants and raw input bits. Charge each gate once. Depth, reuse and fan-out are unrestricted. There are two versions. In the first all positive tests qualify. In the second only those computing invariant functions qualify. All comparisons in one argument use the same version. No gate symmetry is imposed.

## Finite implication

At each position choose a set $`C_i`$ of at most $M$ support orbits with omitted mass $`\rho_i=1-\mu_i(C_i)`$. Take $`M\ge1`$ and target price $s$ and gap $`0\lt\delta\le1`$. Put

```math
L=\left\lceil 8(2n+1)/\delta^2\right\rceil,\qquad
B=\begin{cases}
Ls+2L^2 & \text{all positive tests},\\[0pt]
s & \text{invariant positive tests},
\end{cases}
\qquad S=M^2(B+2).
\qquad (1)
```

There is a joint law of orbits $`(a_0,\ldots,a_t)`$ with the **given** orbit marginals such that with probability at least

```math
1-\sum_{i=1}^t
  \big(d_S(P_{i-1},P_i)+\rho_{i-1}+\rho_i\big)
\qquad (2)
```

all $`a_i\in C_i`$ and **every** link satisfies $`d_s(U_{a_{i-1}},U_{a_i})\lt\delta`$. When (2) is positive there is a deterministic choice from the original supports with all these properties. In particular for complete supports of size at most $M$, mixed gaps **strictly below** $1/t$ at $S$ suffice for arbitrarily small requested $`\delta`$ with (1). For invariant Boolean tests the single-orbit gaps obtained are exactly zero.

### From one bad pair to a cut of the relation

On a link put an edge between selected orbits $a,b$ precisely when their directed gap at $s$ is below $`\delta`$. Leave orbits outside the chosen sets isolated. For any missing edge within the chosen sets we can buy a positive test of price at most $B$ accepting all of $a$ and rejecting all of $b$.

Indeed a witnessing invariant test does that already. For an arbitrary witness $G$ use $L$ independent uniform relabellings. For any fixed $`x\in a,y\in b`$, each difference $`G(\pi x)-G(\pi y)`$ is in $[-1,1]$ with mean at least $`\delta`$. By [Hoeffding's inequality, Theorem 2.2](https://people.eecs.berkeley.edu/~bartlett/courses/281b-sp08/13.pdf#page=2) and a union bound, the probability that any pair has nonpositive total drop is at most $`2^{2n}\exp(-L\delta^2/2)\lt1`$. Fix a successful list. Threshold the count above its maximum on $b$ using at most $`2L^2`$ positive gates for unary prefix counts. The threshold circuit may vary away from the two orbits. This is why this amplification is used only in the unrestricted version.

Write $`N_i(A)`$ for the neighbors of a subset $A$ of the left support. For each $`a\in A\cap C_{i-1}`$ take the AND of its pair tests against all $`b\in C_i\setminus N_i(A)`$. OR those conjunctions. Empty AND and OR are respectively one and zero. There are at most $`M^2`$ pairs and at most $`2M^2`$ combining gates. This one test accepts $`A\cap C_{i-1}`$ and can accept on the right only in $`N_i(A)`$ or outside $`C_i`$. In the invariant version its entire truth function is invariant. Thus for **every** $A$,

```math
\mu_{i-1}(A)\le\mu_i(N_i(A))+
    d_S(P_{i-1},P_i)+\rho_{i-1}+\rho_i .
\qquad (3)
```

The test may depend on $A$. No circuit has to compute the neighbor relation or the orbit of its input.

### A middle orbit serves both links

By [Koperberg, Proposition 6, v1 p. 8](https://arxiv.org/pdf/2202.02092v1#page=8) ([published article](https://doi.org/10.1016/j.spl.2024.110089)), (3) is exactly the finite Strassen criterion with deficiency. Equivalently, put the two orbit weights on the source and sink arcs of a bipartite network, and capacity two on allowed edges. Every minimum cut has capacity at least one minus the error term in (3). Couple any unmatched mass arbitrarily. Take this coupling on each link. Start with $`\mu_0`$ and at each step sample the next orbit conditionally on the **current** one according to the corresponding coupling. Because the two couplings at each interior position have identical marginals there, induction preserves every pair law. A union bound gives (2).

For existence alone, start with the full first support, replace it at each step by all neighbors of the reachable orbits, and telescope (3). Positive final mass supplies one path by tracing predecessors. Existence of some edge on each link separately would not suffice. Even the strict threshold in the mass argument matters. On abstract binary layers use edges $`a\le b`$ and mass $1-i/t$ at one. The deficiency on each link is $1/t$, yet a path from the initial one to the terminal zero is impossible. This sharpness example concerns arbitrary relations.

## The order of the polynomial choices

Fix a polynomially bounded $t=t(n)$ on the lengths of interest. These conditions are equivalent for either class of tests.

1. At every polynomial price and inverse polynomial gap there are, eventually, single-orbit lists with all gaps strictly below the request.
2. There is **one** polynomial $M(n)$ such that at every polynomial price there are, eventually, mixed invariant lists of that support bound per position with all gaps strictly below $1/t$.

From 1 use $M=1$ and a sufficiently small gap. From 2 request the price (1) only **after** fixing the desired single-orbit price and gap. The proof works length by length as well. It permits fixed high-mass sets instead of full supports, for instance omitted mass at most $1/(8t)$ each and mixed gaps at most $1/(2t)$.

For general mixed lists one can sample each marginal **once** and reuse it on both links. There are at most $`2^{O((S+1)\log(n+S+2))}`$ tests at price $S$, by describing gate types, predecessors and the output wire. Sampling orbit names and retaining their full uniform laws gives error at most $`\epsilon`$ in every test expectation with positive probability using

```math
O\!\left(\frac{(S+1)\log(n+S+2)+\log(t+1)}{\epsilon^2}\right)
\qquad (4)
```

orbits per marginal by Hoeffding. This adds at most $`2\epsilon`$ per link. For example gaps below $1/(2t)$ and $`\epsilon=1/(8t)`$ work at **the same** $S$. This is the [earlier sampling observation](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#a-test-with-unrestricted-positive-circuits-for-the-redesigned-cuts) with the interior positions shared. Substituting the guarantee (4) as $M$ into (1) asks to test the sampled laws at a price growing at least quadratically in the price used for sampling. Increasing the initial exponent repeats the dependence. The estimate is an upper bound on required support. It does not itself prove that no smaller support works.

## Checks

Run `python3 -B reach.py` here. [The finite enumeration](reach.py) matches the deficiency formula to optimal matchings of equally weighted atoms in 225,792 three-by-three cases. It glues two-orbit layers for three links in 1,048,576 cases, including 211,232 with positive guarantee and 75,264 where all three links individually have an allowed edge on their supports but no common path.

From the root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/Reach.lean)
```

[Reach.lean](Reach.lean) verifies the combined cut for pointwise separators and a direct shared-path argument. For the latter use integer masses by flooring each set mass after scaling by $D$, with losses rounded up. Inequality (3) survives this rounding since $`\lfloor x+y\rfloor\le\lfloor x\rfloor+\lceil y\rceil`$. A large enough $D$ preserves positive slack. Use the full orbit space with zero mass off support and isolated missing vertices. The amplification, gate cost and probabilistic coupling are hand proofs.
