# Expected calls on one fixed table

Let $`u\ge2`$, $`N=2^{u^2}`$ and let $f$ be a Boolean table on the $N$ labelled digraphs with loops allowed. A uniform graph and an independent uniform relabelling give different bits with probability $`\Delta_f`$. Write $`p_f`$ for the fraction of directed path orders on which the compiler outputs one. Two independent orders use the same deterministic program, with no memory between them. Let $`D_f`$ be their probability of disagreement. No source information is available except by querying $f$ at size $u$.

On each orbit $O$ of the vertex permutations let $`\mu_O`$ be the mean of $`(-1)^{f(G)}`$. Set

```math
S_f=\sum_O\frac{|O|}{N}\mu_O^2=1-2\Delta_f,\qquad
\Phi_f=1-2p_f,\qquad D_f=2p_f(1-p_f)=\frac{1-\Phi_f^2}{2}.
```

Conditional on the orbit, the source graphs are independent uniform orbit members by equal stabilizer sizes. The two path orders are independent **conditional on the table**. Averaging over a random table before squaring the path bias would in general change the answer.

Assume $`D_f=0`$ on invariant tables, and define $`\epsilon=\sup_{\Delta_f\gt0}|D_f/\Delta_f-1|`$. Then for every table

```math
|\Phi_f^2-S_f|\le\epsilon(1-S_f). \qquad (1)
```

All tables at each fixed size are admissible in this supremum. Even with clocked polynomial-time sources each one can be realized by a finite lookup with zero elsewhere. The path compiler is the same for all these sources.

## A fixed, efficiently evaluable input

Let $\sigma$ exchange vertex names in disjoint consecutive pairs, leaving the last name fixed when $u$ is odd. Use the one table

```math
f_0(G)=\mathbf 1\{G\lt \sigma G\}
```

with the row-major binary order. Write $`Q_0`$ for the expected number of calls on **this** input, over one uniform traversal. Count repeated addresses with multiplicity. With $`b=2^{-\lfloor u^2/2\rfloor}`$ we have

```math
\epsilon+b\ \ge\ \frac{1}{36\max(1,Q_0)^2}. \qquad (2)
```

Moreover along any sequence with $`\epsilon\to0`$,

```math
\liminf_{u\to\infty} Q_0\sqrt{\epsilon+b}
 \ \ge\ \frac{1}{2(1+\sqrt 2)}. \qquad (3)
```

The bounds allow arbitrary stopping and adaptive addresses. They do not require a bound on path length or on the costs for the perturbed tables, beyond termination. Under a fixed polynomial worst-case clock, $b$ is negligible even against $`1/Q_0^2`$ once $`Q_0\ge1`$. Hence uniformly bounded expected cost fails. Even an expected bound allowed to depend on the fixed source fails if the uniform accuracy in (1) is retained.

**Balance.** Nonfixed pairs under $\sigma$ cancel within each orbit. The orbit mean sign of $`f_0`$ is just the orbit fraction fixed by $\sigma$. Squaring this number cannot increase it. On the $`u^2`$ matrix positions the involution has zero fixed positions for even $u$ and one for odd $u$. Each of the $`\lfloor u^2/2\rfloor`$ transposed pairs imposes one independent equality on a fixed matrix. So $`S_0=S_{f_0}\le b`$. Put $`L=1-S_0`$ and $`\tau=u!/N`$. Each orbit has mass at most $\tau$, and $`\tau/b\to0`$ by $`u!\le2^{u(u-1)/2}`$.

## A charge before the first different reply

Fix the traversal rank. Couple the runs on $`f_0`$ and $g$ using this rank. Up to the first query with unequal answers the two histories agree, including the decision to stop. Thus

```math
\left||\Phi_g|-|\Phi_{f_0}|\right|
\le |\Phi_g-\Phi_{f_0}|
\le 2\,\mathbb E_{r}\sum_{i=1}^{T_r(f_0)}
 \mathbf 1\{f_0(X_{r,i})\ne g(X_{r,i})\}. \qquad (4)
```

Here $`T_r(f_0)`$ and $`X_{r,i}`$ are the actual call count and addresses on the base input. A changed run could continue far longer. Only its first different reply is needed in (4). This also treats a single shared query that causes many ranks to reverse their output signs.

For an orbit let $`s_O=|O|(1-\mu_O^2)/N`$ with the means of $`f_0`$. This is the increase of $S$ on making that orbit constant. There are two orientations for doing so. Choose the one changing the less frequently queried reply class on that orbit, and let $`c_O`$ be its expected charge on the right of (4), before the factor two. Then

```math
\sum_O s_O=L,\qquad 0\le s_O\le\tau,\qquad
\sum_O c_O\le Q_0/2 .
```

Discard zero gains. Sort the others in increasing order of $`c_O/s_O`$. For any $`0\lt x\le L`$, take the shortest prefix reaching gain $x$, and define $g$ by the chosen constant assignments on just these orbits. Its gain $`y=S_g-S_0`$ lies in $`[x,x+\tau]`$. The prefix ratio of total cost to total gain is no larger than the overall ratio, since every later ratio is at least the prefix average. It follows from (4) that

```math
|\Phi_g|\le|\Phi_{f_0}|+Q_0 y/L .
```

Let $`w=\epsilon+b`$ and $`C=4+2\sqrt2`$. When $`w\lt1/16`$, take $`x=Cw\lt L`$. Equation (1) at the two inputs yields

```math
\sqrt{(C-1)w}\le\sqrt{x-\epsilon}\le|\Phi_g|
\le\sqrt w+Q_0(Cw+\tau)/L.
```

Since $`\sqrt{C-1}=1+\sqrt2`$, we get $`Q_0\sqrt w\ge L\sqrt2/(C+\tau/w)`$. The right side is greater than $`1/6`$ using $`L\gt15/16`$ and $`\tau\le b\le w`$. For $`w\ge1/16`$ the bound in (2) holds directly. Taking the lower limit proves (3). This argument never chooses a global branch of a square root of $`\Phi_f^2`$.

## Relation to previous methods

The fixed-input charge is a form of the usual query hitting argument. Compare [Ben-David and Kothari, ICALP 2016, proof of Theorem 28](https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.60/LIPIcs.ICALP.2016.60.pdf#page=13) for hitting sensitive blocks. Here the required change in absolute bias varies with the gain on a whole set of disjoint orbits.

[Nacu and Peres, v5, Proposition 23](https://arxiv.org/pdf/math/0309222v5#page=20) obtain Lipschitz regularity from bounded expected cost for an exact factory on a compact interval inside the unit interval. [Mendo, v5, Theorem 3](https://arxiv.org/pdf/1612.08923v5#page=6) gives a derivative lower bound for fast factories on an open set. Their independent coin premises do not give an oracle for a squared orbit mean. Our pair of deterministic inputs realizes a finite change near the endpoint, with no differentiation, exact simulation hypothesis or imposed tail law. The square-root singularity and first-hit method themselves are prior ideas.

[Kaniewski, Lee and de Wolf, Definition 8](https://arxiv.org/pdf/1411.7280v1#page=6) put the expectation on the nonnegative output with a maximum depth cost. Here the output is a bit, the cost is averaged over ranks on each fixed input and the target is a quadratic function of the output expectation.

## Checks

Run `python3 -B coupling.py` in this directory. [The test](coupling.py) computes $`S_0`$ exactly as $`1/4`$, $`5/192`$ and $`3/2048`$ at $`u=2,3,4`$. It tests every greedy prefix with a skewed price distribution at those sizes. For a decision tree with a common query, repeated addresses, data-dependent stopping and rare long transcripts, it checks (4) on all 65,536 tables at size two. The base cost is $`593/97`$ and 30,433 tables reverse the sign. These artificial trees test the charge independently of whether they solve the approximation problem.

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-adaptive/Coupling.lean
```

[Coupling.lean](Coupling.lean) checks `first_hit` for finite binary trees, `change` for the signed sum before normalization by the number of ranks and `cheaper` for choosing the lower of the two costs on any set. The first uses `propext`. The others also use `Quot.sound`. The orbit construction, weighted prefix and analytic deductions are hand proofs.
