# Narrow tables can cost essentially the full positive size

Take the [two-selector construction](lift.md) for a graph with $`\sigma\ge N/80`$. Its **total function** is fixed in what follows. We allow every equivalent one-NOT circuit, including a different guard, cofactor DAGs, order, depth, fan-out and arbitrary repeated inputs. Tables use the new circuit's own default proof language. Even allowing every product test to fail, one has

```math
B'\ \ge\ B_0(F)-\big(320nN+6N+3n+4\big)
\qquad\text{or}\qquad
w\ \ge\ 2^{N/2560}. \qquad (18)
```

Here $`B'`$ is full binary size and $`w\ge1`$ bounds the number of rectangles per physical binary gate in the proof-context matrices, hence can be taken to be the mixed table width.

Indeed the two copies in [equation (17)](lift.md#two-uses-of-the-original-computation) can **share the whole computation**. Route the input through

```math
X_i^*=(P x_i)\lor(QY_i),\qquad
F=PQ\lor\big((P\lor Q) f(X^*)\big). \qquad (19)
```

This works because the only cases that depend on the value of $f$ have exactly one selector on. It costs at most $`3n+4`$ gates beyond one copy and the selector and color graphs. It holds for positive circuits and also preserves one NOT. Thus $`B_0(f)\le B_0(F)\le B_0(f)+320nN+6N+3n+4`$. If $`B'\lt B_0(f)`$, then [equation (12)](lift.md#statement) gives

```math
B'w\ge(17/16)^{N/80}\ge 2^{N/1280}.
```

But $`B'\lt 2^{n+1}`$ and $`N\ge65536(n+1)^2`$. This proves (18), without any external circuit lower bound.

**Existence of the graphs.** Use the two paths in [CHAIN's cut argument](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/cut.md#linear-source-lengths-and-costs) at `e84b7f233eb5c8a06067605e922d981b98f71bc9`. For a fixed balanced cut the side labels along one uniform random spanning path are uniform at their weight. At most $`2^{1+NH_2(1/20)}`$ such strings have at most $`N/20`$ transitions by choosing the initial bit and transition locations. The denominator is at least $`2^{NH_2(1/3)}/(N+1)`$ by taking the mode of the binomial distribution at the specified weight. Here $`H_2`$ is binary entropy in bits. Since $`H_2(1/3)-H_2(1/20)\gt1/2`$, squaring the probability bound for two independent paths and summing over at most $`2^N`$ cuts tends to zero. Their simple union has maximum degree at most four and can keep at least $`N/20`$ crossing edges on every balanced cut for all large $N$. At least $`N/80`$ vertices are needed to touch them. This choice is nonuniform.

## Consequence with the published one-NOT size comparison

There is a family on $l$ inputs at unbounded lengths with one-NOT binary size $`S=l^{1+o(1)}`$ for which every equivalent implementation with any subexponential width $`2^{o(l)}`$ satisfies

```math
B'\ge B_0(F)-O(S)\ge (1-o(1))B_0(F),
\qquad B_0(F)\ge S^{2-o(1)}. \qquad (20)
```

In particular every fixed subquadratic cost cap in $S$ forces exponential width in the full input length, even before counting missed products. With at most one miss, paying for a positive circuit and using the NOT of zero as a true conjunct achieves width one within one binary gate of the positive size. Thus the size comparison in the first part of (20) is tight to relative error tending to zero.

**Imported step.** Use the deterministic unpadded parent of [SHARE, (4)–(5) and the source](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md#the-source-and-the-price-of-error) at `9401024dc145c8eca7328190b2ed31e306896355` with one NOT. The required strength also follows from [the separate level comparison](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) at `05f3ab61e48a1b7f2d13c730c6dfb838bf67d134` using deletion count one. The latter checked `b324db8a895f2e73ae287de5ba46b7959a931809`. The two versions of the source price note agree byte for byte.

Specifically, there are increasing bits $f$ on $`n=K^{o(1)}`$ inputs, $K$ unbounded, with binary size $`O(K)`$ at one NOT and $`B_0(f)\ge K^{2-o(1)}`$. The external input is the [degree-three host theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94). Its promise concerns all-pairs inputs supported on a chosen host. The published comparison uses a total slot encoding with at most three variables per left vertex. It then clips by weight intervals and compares logarithms of positive sizes on successive levels. The maximizing parent needs the asserted size while its two children have positive circuits of size at most $K$. A single weight switch selects the child. I checked the statement and the two published uses. I did not rebuild the external Lean development. Equations (11)–(19) do not rely on this premise.

**Deduction here.** Put $`N=\lfloor K/n\rfloor`$ and use the preceding graph and (19). Eventually $`N\ge65536(n+1)^2`$, $`l=n+2N=K^{1-o(1)}`$, and all the extra binary costs are $`O(K)`$. Take a source size cap $`S=\Theta(K)`$. If using the actual size, it too is $`l^{1+o(1)}`$ since each of the $2N$ port bits is essential. To test a port, take $`f(x)=1`$, use only zero-ports at the other vertices and leave the other port of the tested vertex off. Now apply (18). Its second conclusion is incompatible with $`w=2^{o(l)}`$. The additive cost in its first conclusion is $`O(K)=o(B_0(f))`$, proving (20). The graph estimates used in the lift are insensitive to which hard parent is selected.

**Limit of the inference.** The examples force a choice between a costly source and wide tables on the **same** answer. They give no superpolynomial cost in an already supplied narrow source with one missed query. Proving that every such source can be made positive with polynomial overhead remains a separate task.
