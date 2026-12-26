# How many calls are necessary when masks can depend on earlier replies?

**Candidate strengthening.** Use the [subgraph repair interface](subgraphs.md#interface-and-cost). Write $`t=w/n`$, $`0\le w\lt n^2-n`$ and use natural logarithms. The [fixed-mask estimate](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md) suggests that the constant in the exponent can be one. This note obtains that constant even with variable subgraphs, and separates calls from gates.

For a finite input-independent law of repairs let $A$ and $q$ denote the **expected** numbers of external binary gates and calls. Deterministic circuits are included. Require pointwise error at most a fixed $`\epsilon_0\lt1/2`$. On a single adverse continuation, as $`t\to\infty`$,

```math
\ln(2+A+q)=o\big(\min(t,n^{1/16})\ln n\big)
\quad\Longrightarrow\quad
q\ge \exp\big((1-o(1))t\big).                                    \qquad (5)
```

In particular the following conclusions hold also for a maximum cost bound per draw.

* For a polynomial external and call budget, $`w=(c+o(1))n\ln n`$ with constant $`c\gt0`$ requires $`n^{c-o(1)}`$ calls. The fixed menu attains $`n^{c+o(1)}`$ calls and gates. For polynomial total cost and bounded $q$ this forces $`w=O(n)`$. Conversely in that range one call suffices by the [unchanged-data correction](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/consequences.md#the-first-not-on-an-overlapping-matching-panel).
* Let $C$ be the maximum over legal continuations of minimum total cost $`A+q`$. In the range $`t\to\infty`$, $`t=o(n^{1/16}\ln n)`$, we have $`\ln C=(1+o(1))t`$. Indeed the deterministic fixed-menu construction costs $`\exp((1+o(1))t)`$, which satisfies the budget hypothesis in (5). Apply (5) to an optimal or near-optimal repair for the adverse continuation.
* If $`t/\ln n`$ is unbounded, apply (5) along any subsequence where it diverges to rule out polynomial cost. The [elementary proof](subgraphs.md#bounds) of this polynomial cutoff requires no permanent estimate.

The [supervisor's upper bound](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#achieving-the-constant-one) uses batches to avoid an extra factor growing with $n$. In brief take $`a\sim Dt`$ rows, with $D$ growing sufficiently slowly that $`D^2=o(t)`$ and $`Dt=o(n)`$. Round $a$ up to a multiple of $`D^3`$ so that $`a\lfloor n/D\rfloor\gt w`$. Omit one of $D$ balanced column classes per row. A uniform omitted word on a batch of $`D^3`$ rows misses the permutation's word coordinatewise with probability $`p=(1-1/D)^{D^3}`$. Greedily cover at least a $p$ fraction of the remaining words at each step. At most $`1+\lceil D^3\ln(D)/p\rceil`$ words per batch suffice. Take the product of these lists and OR the replies at query bit one. Its log cost is $`(a/D^3)(-\ln p+O(\ln D))+O(1)=(1+o(1))t`$.

## Revealing part of a permutation

Here is the counting step for a variable subgraph. Let $`D(P)`$ be **any** set of board cells assigned to each matching $P$ of at most $k$ edges. Assume $`k=o(t)`$, $`t\to\infty`$ and $`s=(1-o(1))w`$. For a uniform permutation $`\pi`$ consider the event

```math
\begin{aligned}
&\exists P\subseteq\pi,\quad |P|\le k,\quad |D(P)|\ge s,\\[0pt]
&\forall R\subseteq\pi,\quad |R|\le k\ \Longrightarrow\ \pi\cap D(R)=\varnothing .
\end{aligned}                                                     \qquad (6)
```

Its probability is at most $`\eta=\exp(-(1-o(1))t)`$ uniformly over the assignment. The universal condition in (6) is essential to the proof. We will get it from the actual data of each call on a permutation. A union bound over all possible witnesses on the first line could lose the desired exponent.

**Avoiding a fixed set.** A uniform permutation on a square of side $m$ avoids $v$ fixed cells with probability at most $`\exp(-(1-o(1))v/m)`$ uniformly in the set as $`m\to\infty`$. This is the [fixed-mask calculation](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#how-often-can-a-sparse-mask-keep-a-permutation) from [Brégman's theorem, as stated by Radhakrishnan, p. 161](https://doi.org/10.1006/jcta.1996.2727). If all allowed row counts $`r_i`$ are positive, the log probability is at most $`\sum_i(\phi(r_i)-\phi(m))`$, where $`\phi(j)=\ln(j!)/j`$. For $`j\ge2`$, the integral upper bound on $`\ln((j-1)!)`$ gives $`\phi(j)-\phi(j-1)\ge(1-\ln(j)/(j-1))/j`$. This is at least $`(1-o(1))/m`$ uniformly, splitting at $`\sqrt m`$. Sum the increments. An empty allowed row makes the probability zero.

**Reveal and select.** Take $`\ell=\lceil n\sqrt{k/t}\rceil`$ for $`k\ge1`$ and reveal the pairs $J$ on a uniform independent set of $`\ell`$ rows. Here $`k=o(\ell)`$ and $`\ell=o(n)`$ since $`t\le n`$. Write $`D_J(R)`$ for the cells of $`D(R)`$ avoiding all endpoints of $J$. From $J$ alone choose $`R\subseteq J`$ of size at most $k$ maximizing $`|D_J(R)|`$ with a fixed tie rule. Put

```math
v_*=\left(1-\frac{4\ell}{n-k}\right)s-2kn=(1-o(1))w .
```

If the maximum is at least $`v_*`$, the conditional probability that the remaining permutation avoids the selected set is at most $`\exp(-(1-o(1))t)`$ by the fixed-set estimate on side $`n-\ell`$. The remaining permutation given $J$ is uniform. This bounds the unconditional probability of seeing both a large maximum and avoidance.

Conversely fix any full permutation satisfying (6), and fix one of its witnesses $P$. The chance that $`P\subseteq J`$ is at least

```math
\frac{(\ell)_{|P|}}{(n)_{|P|}}
\ \ge\ \left(\frac{\ell-k+1}{n}\right)^k
=\exp(-o(t)).
```

Here the parentheses are falling factorials, and $`k\ln(t/k)=o(t)`$. Conditional on this inclusion, at most $`2kn`$ cells are incident to $P$. For any remaining cell, at most two other pairs of the fixed permutation can delete it. Each is sampled with probability at most $`\ell/(n-k)`$. The expected further loss is at most $`2\ell|D(P)|/(n-k)`$. With probability at least one half the further loss is at most twice this bound. Consequently the maximum is at least $`v_*`$. The second line of (6) ensures avoidance **even if the selected subset differs from** $P$. Comparing these probabilities proves the estimate. The conditional upper bound never conditions on (6).

## One error event per call

Use $`H_*=\mathrm{Maj}(g,T,z)`$ from [the first proof](subgraphs.md#the-adverse-continuation). For now fix a deterministic draw. Keep the [same zero labels and closure](subgraphs.md#label-the-entire-adaptive-circuit), **changing the initial call family**. For each partial permutation $P$ define

```math
D(P)=\{e:P\in F_{y_e}\},\qquad
F_{\mathrm{initial}}= F_z\ \cup\ \{P:|D(P)|\ge s\}.                \qquad (7)
```

This family is upward. Its assignment is fixed for that call because all earlier labels were built in topological order before sampling any input. Wires can be repeated. Counts are by distinct cell indices.

Outside the ordinary errors from closure and the union of the events (6) for the individual calls, induction shows that a permutation in a node's represented set gives value zero there. The new step is as follows. If the label in (7) admits $`\pi`$ via $`F_z`$ then $`z=0`$. Otherwise some $`P\subseteq\pi`$ satisfies the size test. If this call were one, its actual query would have $`y=\pi`$ since $`b\gt n`$ and $`y\subseteq\pi`$. At every $`R\subseteq\pi`$ of size at most $k$, **all** cells in $`D(R)`$ are zero in $y$ by induction. This gives (6), a contradiction. Thus the total excess probability on permutations is bounded by $`Gn^{-7k}+q_{\mathrm{draw}}\eta`$, with $G$ counting nodes including inputs and constants.

## The separating gap

Allow the path cutoff $h$ to be any positive integer with $`d=2(h-1)`$ and $`3d\lt k-1`$. Write $`\delta=d/(k-2d)`$ and use $`s=(1-\delta)w`$. We will take $`d=o(k)`$. The [reviewed path count](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#adaptive-paths-by-fixing-positions-first) bounds the probability of a failed tree for one closed label by $`2n^{-h/5}`$ for $`k\le n^{1/16}`$ and all sufficiently large $n$. Using this variable $h$ is a deduction here. The total of the bounds for all compositions of $j$ is at most $`(8k^4/\sqrt n)^j`$. Start the geometric tail at $h$. Before failure, attempted total below $h$ uses at most $d$ pairs, so there is room. The proof of the minimal extension bound and its closure parameter $`n^{-10k}`$ are unchanged.

Choose independent uniform shores $`U,V`$ of sizes $`k,k-1`$ and the negative $X$ missing $`U\times([n]\setminus V)`$. Except with probability $`2Gn^{-h/5}`$ all trees succeed. As before every zero node on $X$ then has only yes leaves. At a zero call with $`z=1`$, more than $w$ indices have zero data wires. From a no leaf $P$, the [one unmatched row argument](subgraphs.md#two-counting-facts-for-a-single-call) gives a completion $Q$ inside $`U\times V`$ for which at least a $`1-\delta`$ fraction of those indices satisfy $`Q\in F_{y_e}`$. Thus $`|D(Q)|\ge s`$ and (7) already contains $Q$. The other cases use exactly the binary and query-bit steering of the first proof.

If the output is zero on $X$ and all trees succeed, a uniform matching $Q$ covering $V$ lies in the output label with probability at least $`1-\delta`$, now using the same argument from the empty record. Sample $Q$ this way for **all** shores regardless of success, and extend uniformly to a full permutation. Its unconditional law is uniform by symmetry under independent row and column permutations. Hence the represented output mass is at least $`\Pr_X[f(X)=0]-2Gn^{-h/5}-\delta`$, where $f$ denotes this draw's output function. No assertion about a uniform permutation conditional on a successful restriction is needed.

Combining the two bounds and averaging over draws gives, with $`G_*=n^2+2+A+q`$,

```math
1-2\epsilon_0
\le \Pr_\pi[f(\pi)=1]-\Pr_X[f(X)=1]
\le \delta+2G_* n^{-h/5}+G_*n^{-7k}+q\eta .                     \qquad (8)
```

Both probabilities include the draw. In particular, (8) prices the calls themselves and does not spend any of them on amplifying success. The same upper bound on the gap works for distributional separation.

**Parameters.** Under (5)'s premise set $`M=\min(t,n^{1/16})`$, $`h=\lceil 10+10\ln(G_*)/\ln n\rceil`$ and $`k=\lceil\sqrt{hM}\rceil`$. Then $`h=o(M)`$, $`h=o(k)`$, $`k=o(M)`$, and $k$ diverges. All restrictions above eventually hold. The first three terms of the upper bound in (8) vanish. Hence $`q\eta\ge1-2\epsilon_0-o(1)`$, proving (5).

**Standing.** [CHECK](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) confirmed the parent separator and independently counted the paths. Its pin has identical bytes for `separator.md` to those used here. The review does not cover (5)–(8), the adaptive call argument, or the supervisor's batch construction. Brégman's theorem is an established external input only to this sharper estimate. No sparse-host or exponential matching premise is used. For larger $`t`$ the exact exponent of adaptive cost is open here.
