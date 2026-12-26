# Under ordinary HC size, the weak test holds even on the full cube

Keep [the native conventions and two games](alternatives.md). The only representation hypothesis for this construction is eventual ordinary size $`N^A`$ of native HALF-CLIQUE. For every fixed $`\beta,\gamma\gt0`$ with

```math
\beta+\gamma\lt 1/2
\qquad (9)
```

there is a **single polynomial signed DAG**, exact on the entire cube, with $`W_m\le N^{-\gamma}`$ for $`m=\lceil N^\beta\rceil`$. In fact one law on sets works pointwise on every true input at every weight. The law can be a polynomial list. None of the arguments identifying the limits of the common test are needed to construct it.

## A fixed circuit for approximate sizes

The first ingredient is the classical approximate counting method of [Stockmeyer, STOC 1983](https://doi.org/10.1145/800061.808740), [SIAM Journal on Computing 1985](https://doi.org/10.1137/0214060). We give the required nonuniform specialization and charge all the gates.

Any existential test with a polynomial number of bits and a polynomial-size Boolean verifier on those bits and the supplied parameters has polynomial ordinary size under the hypothesis. In detail, use local record parts for the verifier, as in [LIMIT at 392ace1af](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit). Each wire can be checked for consistency between records by cross edges. Each gate has at most four input assignments with the corresponding output. Require the output one, leave witness inputs unrestricted, and fix parameter bits by compatibility with an anchor, using either sign. A transversal is exactly an accepting assignment to the witness inputs. Use an even order $`V'=O(P+N)`$ with half-order at least the number of parts and at least the number of record vertices, where $P$ bounds verifier gates and input count. Join singleton parts to reach half-order and add isolates to reach $`V'`$. No extra clique is created. Use one ordinary circuit at length $`\binom{V'}2`$, plus input signs and fixed wiring, for size $`O((P+N)^{2A}+P+N)`$. This use of larger orders is covered by the eventual premise.

For the sets here, a candidate is a $V$-bit characteristic vector of $K$ vertices satisfying a prescribed polynomial predicate. The parameters are a ternary history on the $N$ positions and optionally one edge. We need ordinary circuits for estimates $`B(S)`$ satisfying simultaneously

```math
B(\varnothing)=0,\qquad |S|/2\le B(S)\le8|S| \quad(S\ne\varnothing).
\qquad (10)
```

For $`j=0,\ldots,V`$ take independent random affine maps of the vectors to $j$ bits over the field of two elements. Use the existential test of whether any member maps to zero. Distinct vectors have independent uniform outputs since their difference is nonzero and the offset is uniform. For $`n=|S|`$ the expected number of hits is $`a=n/2^j`$ and its second moment is at most $`a^2+a`$. Thus if $`n\ge2^j`$ the test succeeds with probability at least half by Cauchy–Schwarz. If $`n\le 2^j/8`$ the success probability is at most an eighth by the first moment.

Take $`128(N+V+1)`$ maps per $j$, declaring success if the empirical fraction is at least $`5/16`$. The bounded independent trials have wrong-side probability at most $`\exp(-2(3/16)^2\cdot128(N+V+1))`$ in either prescribed regime by Hoeffding. This beats a union bound over $`3^N(N+1)(V+1)`$ choices. Fix maps succeeding simultaneously, including on histories that depend on earlier outputs. Return the largest $`2^j`$ declared successful, or zero if none. At $`j=0`$ the test is exact. For nonempty $S$ the level $`\lfloor\log_2 n\rfloor`$ succeeds and no level at least $`8n`$ in scale does, proving (10). Each map uses at most $`O(V^2)`$ Boolean gates to evaluate in the verifier. All the existential tests, empirical counts, comparisons and selected powers are paid. The fixed maps are nonuniform constants, with no random gates at evaluation.

## Accounting for negative answers

Consider a circuit with $N$ successive stages. Each stage has the history of values already read and uses only that history to specify the next address. A stopped history just persists. The address circuits are fixed before the input and **independent of the sampled set of (1)**.

For a threshold $`1\le t\le N`$, consider all $K$-sets avoiding the known absent edges and having at least $t$ **unread** internal edges. Call these the long candidates. They are defined by a polynomial predicate. If none remain, stop. Otherwise an unread edge belongs to at least a $`t/N`$ fraction of these candidates on average over all possible edge addresses, counting read addresses as having zero incidence. Select a maximum estimated incidence count using (10) for each unread edge, with ties fixed. The true incidence fraction is at least $`t/(16N)`$. The empty test is exact.

On a negative response at least that fraction disappears. No response can create a long candidate. Initially there are at most $`2^V`$. If there are $b$ negative responses, just before the last one the count is at least one. Hence for $`b\ge1`$

```math
1\le2^V(1-t/(16N))^{b-1},\qquad
b\le1+16NV\log(2)/t\le32NV/t.
\qquad (11)
```

This holds regardless of whether any true clique exists. At termination **every actual clique** has fewer than $t$ unread edges. It avoids all known absent positions and otherwise would still be a long candidate.

Using $N$ stages with at most $`N+1`$ estimated counts apiece requires at most $`O(N^2(V+1)(N+V+1))`$ existential circuit copies, plus polynomial-size comparisons and routing. Each verifier uses $`P=\mathrm{poly}(N)`$ gates and input bits at a fixed degree. Round and threshold choices can be fixed separately at each length. This prices the history circuit at one polynomial exponent depending on $A$. The construction concerns existence of a nonuniform circuit for the requested representation comparison.

[How the signed proof uses the history and why (9) suffices](weak.md)
