# How many disjoint changes can affect one marginal?

**Candidate class-wide necessity for reuse.** A decision escaping every large hard installation must have unbounded block sensitivity at a typical task, even when testing at any one predetermined corner of the donor cube. The test is on the **change of the actual word** caused by moving that task. No degree assumption is needed. There is a polynomial separation for the [full diffuse decision](diffuse.md) on the direct pieces.

## One test at a time

Use the [same decisions, count, premises, tasks and independent hard laws](fibre.md#statement-and-sampling-law). Fix an arbitrary corner $A\subseteq[m]$ of the donor cube before the independent sample $z$. For each task $i$ put $`A_i=A\setminus\{i\}`$ and define on subsets of the other tasks

```math
    h_i(S)=p_z(S)-p_z(S\cup\{i\}),\qquad
    g_i(S)=[h_i(S)\ne h_i(A_i)] .
```

Let $b_i$ be the maximum number of pairwise disjoint sets of other tasks whose individual flips from $A_i$ change the value of $h_i$. This is block sensitivity of $g_i$ at $A_i$. Every test starts over at the same corner. Flip means symmetric difference, with no requirement to change every task in the same direction.

Suppose for a uniform independent task and the donor sample

```math
                           \Pr[b_i\le b]\ge \rho .
```

With $M=2^k=\Theta(m)$ at the endpoint, we get one installation with

```math
      n\ \ge\ \frac{\rho m}{4(b+1)}-mMP^{-4}                              \qquad (1)
```

tasks having additive label losses under one fixed minimizing policy. Keeping at least half of these gives at most

```math
                      2\log_2\big((b+1)/\rho\big)+O(1)                    \qquad (2)
```

common exceptions when $\rho m/(b+1)$ tends to infinity. Thus the desired transfer follows for bounded $b$ and fixed positive $\rho$. Conversely any escaping sequence forces $b_i$ to diverge in probability, uniformly over the corner and the independent hard laws. This is a necessary test. Evasion cannot be inferred from high sensitivity alone.

## Proof by disjoint changes

Use $q_0=2(b+1)$ colours. Independently colour every task uniformly. Take the first colour for $R$. Freeze tasks outside $R$ as indicated by $A$. At fixed $z,i$, colour just the other tasks first. Of those $q_0$ colour classes, at most $b_i$ have a subset whose flip changes the response at $A_i$. Otherwise choosing one such subset per class would contradict disjointness. By symmetry, if $b_i\le b$, the probability of any change within the first class is at most $b/q_0$. Independently, $i$ belongs to the first class with probability $1/q_0$.

When there is no such change, the marginal is constant for **every** setting of the other members of $R$, since every such setting is a flip from the corner on a subset of those members. Thus the expected number of constant responses among the selected tasks is at least $\rho m/(4(b+1))$. Apply [the conditional donor argument](fibre.md#a-thinning-test-without-a-degree-assumption) on this random restriction. In counting light response classes condition on the colouring and the **other** donors alone, without conditioning on $b_i$. This proves (1). The fixed tie policy, halving by magnitude and [common coarse block](fibre.md#uniform-witnesses-and-limits) give (2). If $A$ is to depend on the donors, the same calculation is valid for a predetermined menu of $J$ corners by allowing the error $JmMP^{-4}$, summing the light-class exceptions before selecting the corner. The colouring remains independent.

Two consequences for other ways to observe the response are useful.

* If a randomized decision tree with worst-case error at most one third computes $g_i$ from the other task statuses, it needs at least $b_i/3$ expected probes at this corner. Couple its coins on the corner and on each single block change. Until that block is read, the replies agree, yet the output probabilities differ by at least a third. Sum the hitting probabilities over the disjoint blocks.
* By [Nisan and Szegedy, Definition 3.6 and Lemma 3.8](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=9), real degree $d$ approximating the Boolean test $g_i$ uniformly within one third implies $b_i=O(d^2)$. Thus even this approximation on a fixed positive fraction suffices for $n=\Omega(m/(1+d^2))$ and $4\log_2(1+d)+O(1)$ exceptions when $d^2=o(m)$. This is the degree of a *single test*, with the reference donors built into it. No approximation to the decision or to its individual NOT inputs is being supplied to the circuit.

## Test on a full decision

Take the circuit of [the direct obstruction](diffuse.md#orders-eliminating-a-rectangle) at $\epsilon=1/6$ and a standard direct installation of $m=\Theta(P/\ell)$ coherent-row tasks. For **every** corner and every assignment of coherent donors, fewer than a $P^{-1/400}$ fraction of tasks can have $b_i\le P^{1/400}$ for all sufficiently large orders. Here one may choose the corner after the donors.

Indeed on this installation every donor of a piece has the same effect on all the scores and markers at every context of top and coherent choices. Thus any fixed $z$ suffices. Use the colouring proof with that fixed $z$ and without the light-class loss, keeping entire hard coherent sets. If the assertion fails, at least $\Omega(mP^{-1/200})$ tasks can be retained even after halving. These are direct pieces with the exterior held at successes. They outnumber $P^{5/6}$ eventually. By (2) at most $\ell/100+O(1)$ gates would have to be omitted. The missing rectangle requires at least

```math
             \min\{\ell/60-O(1),\ell/24-O(1)\}
```

omissions, a contradiction. In particular the probe and approximation costs of the tests exceed constant multiples of $P^{1/400}$ and $P^{1/800}$ respectively for almost all tasks, at each corner.

This also forces real degree $\Omega(\ell)$ of the **integer label** on each such whole cube. Indeed [the marginal support bound](fibre.md#why-bounded-degree-passes-the-test) would otherwise give support $2^{O(d)}$ for at least half the marginals at degree $d$. Block sensitivity is at most support. These conclusions do not concern the degree of the output on successes, which is zero.

The same full circuit has a good translated installation by [edge translations](relabel.md#edge-translations). The reviewed raw binary selector has bounded jumps on the ordinary direct trials by [the previous comparison](../l3-common-contacts/move.md#a-sufficient-condition-with-sharp-local-density). Neither requires a universal escape or a change in the NOT lower bound.

[Disjoint.lean](Disjoint.lean) checks extraction and disjointness of the changes and the colour count. [disjoint.py](disjoint.py) checks all 2,048 rooted Boolean tests on three other tasks, 55,296 partitions and 1,662 rounded comparisons of the two omission bounds at normalized scale. The application, conditioning and asymptotic inequalities are hand arguments.
