# A sparse set of live vertices recovers the full advantage scale

## Statement

On $V$ labelled vertices write $`N=\binom V2`$. Native HALF-CLIQUE (HC) asks for a clique of size $`\lceil V/2\rceil`$. Use one output, binary AND and OR, charged unary NOTs, unrestricted sharing and depth, free constants and wires. Positive means no NOTs. All results concern nonuniform size.

Assume an input-independent finite law at this native length with mean size polynomial in $V$, at most one NOT per draw, and success probability at least $`(1+\gamma)/2`$ **on each word** in the middle third of weights. Full-cube success is sufficient. Assume the positive guard feeding the NOT has a monotone constant-depth circuit of polynomial size with unbounded fan-in. The positive continuations have no depth restriction. More precisely, the auxiliary shallow descriptions may have mean gate count $`V^A`$ for fixed $`A\ge1`$ and the depth bound in [the switching estimate](switching.md#iteration-and-the-support-bound). We only use them to bound residual support. If using them in the original draws, count each fan-in $a$ as $`\max(0,a-1)`$ binary gates and retain the polynomial mean cost hypothesis. In particular for polynomial per-draw shallow size, eliminating duplicate inputs makes the binary expansion polynomial since each gate has at most the number of inputs plus the number of gates as fan-in.

**Conversion.** Take $`V=v^2`$, $`n=\binom v2`$. For $`N\gamma\to\infty`$, every band of $d$ consecutive data weights satisfying

```math
1\le d\le n+1,\qquad d-1\le N\gamma/2048 \qquad (7)
```

has an exact positive circuit for HC on $v$ vertices. One polynomial size degree works for all bands and lengths. In fact the argument works under $`\gamma\ge 1/N`$ eventually. Taking the law at every sufficiently large native length supplies all required larger lengths. A law on unrelated sparse lengths gives no such schedule.

This keeps the width of order $`N\gamma`$ up to the size of the smaller cube. A lower bound $`c\log N/N`$ on signed advantage gives logarithmic width. It is important that the law is an extra assumption. Ordinary polynomial size alone has not supplied it.

## Embedding

Fix $`B=\lfloor V/4\rfloor`$ pool vertices, a disjoint set of $`H=\lceil V/2\rceil-\lceil v/2\rceil`$ vertices forming a clique joined completely to the pool, and isolate the rest. The total weight is always between $`\binom H2+HB`$ and $`\binom{H+B}2`$, asymptotically $`(1/2+o(1))N`$ and $`(9/16+o(1))N`$. Thus all images lie in the promised range.

In the pool choose a uniform set $D$ of $v$ vertices. Keep its internal edges live. Choose one common density $p$ uniformly in $`[1/8,1/4]`$. Set every other pool edge independently to a Bernoulli bit of that parameter. Throughout the proof this experiment is independent of the entire draw of the law. It induces a finite distribution on restrictions, since only the set and Boolean edge values are retained. Finally label $D$ by an independent uniform bijection with the data vertices.

Condition the experiment **before** that last bijection on both of the following properties.

* Every outside pool vertex has at most $`v/3`$ neighbours in $D$.
* The outside pool graph contains no clique of size above $`v/8`$.

The failure probability is $o(1)$ uniformly in $p$. For the first property use Hoeffding with upper bound $`B\exp(-v/72)`$. For the second use $`B^j4^{-\binom j2}`$ where $`j=\lfloor v/8\rfloor+1`$. These estimates also hold for $`V=v^6`$ used below. Conditioning costs at most a factor of two on any nonnegative expectation at large lengths. No efficient way to check or choose a restriction is claimed.

For every remaining embedding, every clique in the pool meeting its outside part has size at most $`v/3+v/8\lt\lceil v/2\rceil`$. Consequently an accepting clique exists in the larger graph exactly when it exists in $D$ at the smaller threshold. This works **simultaneously** for every assignment in $D$. Because the restriction is independent of the draw, each original pointwise guarantee survives, also after conditioning.

## The mean number of relevant edges

Write $`L=\binom B2`$. For a positive draw set its guard to zero. Fixing the clique, join and isolate constants leaves each guard as an increasing function $f$ of the $L$ pool edges. First work **without** conditioning the pool experiment. Let $X$ be the number of semantically relevant edges in the restriction of $f$ to $D$.

**One relevant edge.** At parameter $p$ let $`I_e(p)`$ be the probability that changing edge $e$ from zero to one changes $f$ when the other edges are independent Bernoulli bits of parameter $p$. There is a useful exact integral

```math
\int_0^1\sum_e I_e(p)\,dp=f(\mathbf 1)-f(\mathbf 0)\le1. \qquad (8)
```

Give each edge an independent uniform arrival time in $[0,1]$. Almost surely there are no ties. The increasing bit switches exactly once if its endpoints differ, otherwise never. For an edge arriving at $p$ the other earlier edges have precisely the product law in $`I_e(p)`$. Summing the probabilities of causing the switch proves (8), the integrated Margulis–Russo identity.

Conditional on the restriction, finish filling its live edges independently with the same parameter. If $X=1$ the increasing residual function is that one literal, pivotal under every completion. Thus the conditional expected number of pivotal live edges dominates $`[X=1]`$. Before exposing the restriction, at each fixed $p$ the completed pool graph has the independent product law and is independent of $D$. Each fixed pool edge is live with probability $`n/L`$. Integrating over the chosen interval gives

```math
\Pr(X=1)\le \frac{8n}{L}\int_{1/8}^{1/4}\sum_e I_e(p)\,dp\le8n/L . \qquad (9)
```

This step uses monotonicity but no size bound. A single fixed density could be at the steepest part of a threshold.

**Two or more.** Generate the same experiment in stages. Conditional on $p$, first leave $`U=\lfloor BV^{-1/8}\rfloor`$ uniform pool vertices, then take the uniform $v$-subset $D$ of these, filling the newly exposed edges independently at $p$. The composite has exactly the stated distribution. By [the switching argument](switching.md), except with probability $`2V^{-6}`$ the intermediate function has at most $`K\le V^{1/100}`$ relevant edges. This holds also averaging over guard descriptions with the stated mean size.

Fix a successful intermediate outcome. Further substitutions cannot make an inessential coordinate relevant. Two distinct relevant edges touch at least three vertices. The probability all their endpoints land in $D$ is at most $`(v/U)^3`$. Use ordered pairs, since $`X\le X(X-1)`$ when $`X\ge2`$. Similarly eleven distinct edges touch at least six vertices. With $`V=v^2`$,

```math
\begin{aligned}
\mathbb E[X\, [X\ge2]] &\le 2nV^{-6}+K^2(v/U)^3=o(n/N),\\[0pt]
\Pr(X\gt10)&\le 2V^{-6}+K^{11}(v/U)^6=o(1/N).
\end{aligned} \qquad (10)
```

Here $`v/U=O(V^{-3/8})`$, so the respective exponents in the thinning terms are at most $`2/100-9/8\lt-1`$ and $`11/100-18/8\lt-2`$. The second bound concerns a rare event, not just an average.

**After conditioning.** Combining (9)–(10), using $`L/N\to1/16`$ and the factor two, gives

```math
M=\mathbb E X\le512n/N,\qquad \Pr(X\gt10)=o(1/N) . \qquad (11)
```

Both inequalities include all random choices. Conditioning is applied to the **joint** bounds at the end. Conditioning the background bits before using the product estimates would require a different argument.

## Paying for the actual score

The first inequality in (11) already suffices by the [literal score for a restricted guard](../sim-limit-guards/restriction.md#applying-the-lemma-to-the-not-wire) at `f2f7757e934c7be460b6883a14b0e3aac6ca46a2`. Here is an alternative with constant range and constant additive gate cost per draw beyond the two frozen positive continuations and the original guard. It uses both bounds.

Take output $y$ and guard $g$ after restriction. The [positive cuts](tribes.md#what-the-raw-correction-pays-in-the-third-row) realize $y+g$ at cost at most a constant times the supplied binary size plus a constant. For a positive draw use $g=0$. For each embedding and draw identify the relevant set $T$ of the restricted guard on its whole residual cube, before the input and before labelling $D$. Put $`u=\sum_{e\in T}x_e`$ after that labelling.

* For $`|T|\le10`$ add $`1+u-g`$. This nonnegative integer is increasing. A strict increase of the input on $T$ raises $u$ by at least one and $g$ by at most one. Off $T$ neither changes. Implement all its cuts by listing the minimal true inputs for each cut on at most ten variables, a constant cost in binary gates. The total score is $`1+y+u`$.
* Otherwise add the constant one. The score is $`1+y+g`$.

The output law is unchanged. Score range is at most 12. The mean score on a word $x$ has the form

```math
1+\Pr(y=1\mid x)+M_0 |x|/n+E(x),\qquad
M_0=\mathbb E[X\, [X\le10]]\le M,\qquad 0\le E(x)\le \Pr(X\gt10).
```

Indeed every data edge has the same inclusion probability in the first case by the independent last bijection. No symmetry of the supplied circuit or independence of $g$ from $y$ is needed.

Across (7) the non-output part varies by at most $`512(d-1)/N+o(1/N)\le\gamma/2`$ eventually. Thus every yes mean exceeds every no mean by at least $`\gamma/2`$. Take $`J=\lceil 2^{16}(n+1)/\gamma^2\rceil`$ independent score draws. The union bound and Hoeffding put the probability of any empirical mean differing by more than $`\gamma/8`$ below

```math
2^{n+1}\exp(-J\gamma^2/4608)\lt1/4.
```

With probability at least $`3/4`$ the total binary cost is at most four times its mean by Markov. Fix one list satisfying both requirements. A separating integer threshold on at most $`12J`$ positive bits costs $`O(J^2)`$ binary gates by counting prefixes. Use a constant for a band with one label. Mean original size $S$ gives total size $`O(J(S+1)+J^2)`$, polynomial in $n$ since $`N=\Theta(n^2)`$ and $`\gamma\ge1/N`$. Each band can have its own fixed list, and even a joint list for a partition costs only one further factor $`n+1`$. No random input, real weight or description oracle remains in the exact circuits.

## Keeping just the raw guard

If the larger schedule is $`V=v^6`$, we may even keep $y+g$ without any correction to its load. The multi-edge probability before conditioning is now at most

```math
2V^{-6}+K^2(v/U)^3=O(V^{-6}+V^{2/100-17/8})=o(1/N).
```

For zero relevant edges the guard is a constant per draw. For exactly one it is the positive literal, by monotonicity. Their combined mean is a constant plus $`\Pr(X=1)|x|/n`$ after the final relabelling. Equation (9) and the factor two control the slope, and the remaining load is uniformly $`o(1/N)`$. The same proof of (7) applies with $`N=\Theta(n^6)`$. This option changes the length schedule and polynomial degree. It does not improve the constant-factor embedding of the matching test.

## Checks and limits

[Pool.lean](Pool.lean) checks uniqueness of an ordered pivotal step, monotonicity of the helper, the ordered-pair charge and the final separation inequality. Printed axioms are within propext, Classical.choice and Quot.sound under the [pinned setup](tribes.md#checks). [pool.py](pool.py) checks the integrated pivotal identity and the singleton estimate, integrating over the full unit interval using exact beta integrals on all 7,581 monotone functions of five out of six edges. It finds 38,864 singleton restrictions, tests 1,455,552 helper comparisons, 222 support thinnings and 20,000 size and parity cases. The general probability arguments, HC embedding, circuit costs and asymptotics are hand proofs.

The proof needs accuracy on the embedded images. A guarantee on a single short central band need not cover the density mixture. The embedding also explains the use of polynomial rescaling. It is not a same-length statement.
