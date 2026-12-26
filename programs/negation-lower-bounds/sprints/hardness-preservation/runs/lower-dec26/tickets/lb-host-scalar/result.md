# A growing scalar width lower bound for the fixed K3 seed

**HOST · family · deterministic candidate.** For every fixed positive $A$, every sufficiently large length and **every** scalar rank with positive comparisons of size at most $`n^A`$,

```math
u_A(n)\ \ge\ \Omega_A\!\left(\frac{m}{k\log_2 n}\right)
=\Omega_A((\log_2\log_2 n)^{3/2}).
```

Here $`u_A`$ is the minimum width over all such designs. The [proof](rise.md) repeatedly forces progress on **one** seed. It raises the necessary NOT count for each constant-root control by a divergent additive term over the tree depth. It leaves open both the unrestricted lower bound of order $`m/\log n`$ and the existence of a matching-order polynomial construction.

[Adaptive restrictions](restriction.md) give a stronger conclusion for [ranks whose range can be reduced by probing bits](batches.md). This includes new classes satisfying the requested lower bound and classes ruling out even width $`O(m/\log n)`$. No circuit must expose a cofactor, a witness, a component of its rank or the result of any probe. The [density obstruction](density.md) identifies why changing just the sampling rate in the unrestricted proof stops helping.

## Family and price

Use [Kardeş v1, §3, equations (3) and (6)](https://arxiv.org/pdf/2612.00464v1#page=6) with the [original HOST conventions](https://github.com/amcnamara/research-complexity/blob/4cc1215976375bb39b1e872816bf5e0d83751d69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). All logs below are binary.

```math
\begin{aligned}
L&=\log n,\qquad \ell=\log L,\qquad
m=\min\{p\text{ prime}\mid p\ge L^2\ell^3\},\\[0pt]
w&=\lfloor\sqrt{n/8}\rfloor,\qquad Q=\binom w2,\qquad
j=\lfloor\log(Q/m)\rfloor,\qquad t=2(2^j-1).
\end{aligned}
```

By Bertrand's bound $`m=\Theta(L^2\ell^3)`$. Use the fixed admissible $`k=\Theta(\sqrt m)=\Theta(L\ell^{3/2})`$ and $`c=\Theta(k/\log m)=\Theta(L\sqrt\ell)`$ with $`k/2-c\log m\ge\gamma k`$ for some fixed $`\gamma\gt0`$. The seed $h$ tests containment of an image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the prime field, with image size at least $`\lceil k/2\rceil`$. Zero is false, and the identity polynomial witnesses the all-one input eventually. No parameter is optimized against a circuit.

Put $`T_0=h`$ and $`T_{i+1}=\mathrm{Maj}_3(T_i,T_i,h)`$ with disjoint ballots. Take two disjoint copies of $`T_{j-1}`$. The constant-root controls $`F_0,F_1`$ take their AND and OR respectively. The full root takes the majority with HALF-CLIQUE of threshold $`\lceil w/2\rceil`$ on the separate $Q$ edges. All three preserve endpoints. There are $`tm=\Theta(n)`$ seed bits with $`tm\le2Q\le n/8`$. In the controls all $`n-tm`$ remaining bits are ignored, including the graph. In full K3 there are $`n-tm-Q`$ ignored bits.

Count binary AND and OR and unary NOT, including input negations, once per gate of an exact nonuniform DAG. Constants, wires and fan-out are free, depth unrestricted. Positive circuits have only AND and OR. Every data input on the cube is covered. A scalar is an integer map $r$ with minimum zero and maximum $u$. Require **one** map for every cut of $`2r+h`$, each priced at most $`n^A`$ at this length. Put $`u_A=\infty`$ if none exists. Even cuts force monotonicity. Strictly increasing relabelling to consecutive values preserves cut availability by shifting to the next attained level.

### Addresses and the branch readout

For $`0\le i\le u`$ the even cuts $`E_i`$ test $`r\ge i`$, and the odd cuts $`O_i`$ test $`2r+h\ge2i+1`$. Here $`E_0=1`$. All cuts outside the range are constants. Buying the $`2u+1`$ nonconstant candidates costs at most $`(2u+1)S`$ at maximum price $S$ and any sharing can be retained. For $q$ address bits with $`M=2^q-1\ge u`$ let the supplied integer $z$ encode address $`M-z`$ and use an extra bit $e$. The entirely positive circuit

```math
\bigvee_{i=0}^{u}
\left([z\ge M-i]\land (O_i\lor(e\land E_i))\right)
=[2r+h\ge 2(M-z)+1-e]
```

costs $`O((u+1)(q+1))`$ extra gates. The first eligible index gives the weakest eligible threshold. Above $u$ the OR is empty. A binary comparison against a constant needs at most $q$ gates by scanning from low to high, AND at a constant one and OR at zero with initial value one. This works at $`q=0`$ too. A single seed can be read with $`\lceil\log(u+1)\rceil`$ NOTs using the even tests to recover its rank and the odd test there.

Use [the exact controls criterion (1)–(2)](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#exact-polynomial-criterion-without-a-method-hypothesis). On any common length set and for $`0\le q=O(L)`$, either control has eventual polynomial size at this budget exactly when both do, exactly when some fixed $A$ eventually gives

```math
t\,u_A(n)\le 2^q-1. \qquad (1)
```

In particular a design of total size $s$ supplies [one positive transcript comparison](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) of size at most $`s+3q+1`$. The AND or OR split and [GLOBAL interval extraction](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals) give all $t$ local intervals with total length at most $`2^q-1`$. Clip the restricted rank to each interval and subtract its left endpoint. Each required cut is an original cut at a translated address on the specified face. This counts interval lengths, never separate copies of the source gates. Use the shortest interval. For full K3 the same extraction must also make room for graph width.

Conversely, given seed width $u$ and $`K=tu\le2^q-1`$, the controls cost at most

```math
t(2u+1)S+O((q+1)^2(t+K+q+1)).
```

Sort the even outputs, find the sum by binary search with one shared negation per level and reverse the comparators to supply all even complements. Select each odd answer and use the fixed positive trees. This is the cited readout, including the address logic. For $`u=0`$ only the odd answers are needed. A single polynomial degree may be enlarged once to cover all addresses, gates and lengths under discussion.

## What changes at every sufficiently large length

For a polynomial design take $A$ large enough to cover the extracted comparison price. [Repeated rank increases (1)](rise.md) force $`u_A=\Omega_A(m/(kL))`$. Equivalently, at arbitrary finite cut price $S$ and width $`u\ge1`$ we have $`\log(S+2)=\Omega(\min\{c,m/(ku)\})`$. At width zero the first scale applies. Substitution into (1) gives the following **necessary** count for either control at each fixed polynomial degree,

```math
q\ge\log t+\tfrac32\log\ell-O_A(1)
=L-2\ell-\tfrac32\log\ell-O_A(1).
```

In particular, for **every** integer loss $`g(n)\to\infty`$ with nonnegative resulting budget, the two controls require eventual superpolynomial size through

```math
q_{\rm low}=j+\lfloor\tfrac32\log\ell\rfloor-g(n). \qquad (2)
```

For example $`g(n)=\lceil\log\log\ell\rceil`$ gives a divergent gain over the earlier tree-depth exclusion. The exposed seed argument cannot assume an arbitrary cheap output circuit already has the chosen ranks. Necessity above is what quantifies over all redesigns.

Full K3 inherits (2), but its existing stronger [graph restriction](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) already gives exclusions at $`B(n)-g(n)`$ for every such loss, with

```math
B(n)=\lfloor L\rfloor-\lfloor\log\lfloor L\rfloor\rfloor .
```

That budget and the native graph result are unchanged. No pointwise randomized extension is claimed here.

## Which scalar designs reach the stronger lower bound?

By [the batch theorem](batches.md#width-from-the-cost-of-changing-the-range), it suffices that at hard shallow faces with remaining span above $`M=\lfloor m/(2^{23}dk)\rfloor`$, $`d=\max(4,\lceil AL\rceil)`$, a batch of adaptive coordinate probes has expected cost at most $D$ times its expected span loss. The biases can favor either answer up to a fixed $`b\gt1/2`$ within the seed margin. The conclusion is $`u=\Omega(m/D)`$. This hypothesis restricts only the scalar map.

* $`D=O(L)`$ suffices for the target lower bound with a uniform class constant. For $`D=o(L)`$ even $`u=O(m/L)`$ is impossible.
* [Examples](batches.md#classes-meeting-the-bound) include mixtures of bounded supermodular width functions and their duals, and thresholds requiring $a$ votes of overlapping monotone DNFs of term width at most $e$. For the latter, $`D=O(a b^{-e})`$. An arbitrary monotone extra contribution with at most $`M+1`$ distinct values is permitted in the stated sum construction.
* If a fixed positive fraction of the extracted seed intervals meet the hypothesis with the same $D$, their widths already sum to $`\Omega(n/D)`$. This would force $`q\ge\log(n/D)-O(1)`$. No step proves this property for an arbitrary extraction.

## Remaining comparison and next test

The [strongest conditional construction used here](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) takes $`\sigma=\log\log m`$, $`a=\lfloor\alpha L/\sigma\rfloor`$ for fixed $`\alpha\gt0`$, and uses rank zero at weight zero and $`\lfloor(|X|-1)/(a+1)\rfloor`$ otherwise. Its width is $`\lceil m/(a+1)\rceil-1=O(m\sigma/L)`$. This uses the fixed seed's witness size at most $k$. For $`J=\lceil\mathrm e(k+1)\ln(2m)\rceil`$ the whole positive interval table costs

```math
O\left((m+1)^5(J+1)(C(h)+1)
\sum_{i=0}^{a}\binom Ji\right)
\le (C(h)+1)n^{5\alpha/2+o(1)} .
```

Here $`C(h)`$ is the ordinary size at this length. The binomial estimate uses $`J=O(L\ell^{5/2})`$. Add quadratic-size weight counters and the readout above, reusing the table per copy. The conditional controls budget is $`B(n)+\log\sigma+O(1)`$ if $`C(h)`$ is polynomial in $n$ at one fixed degree. Eventual ordinary polynomial K3 size suffices by restriction. This is distinct from a proof of that premise. The [explicit deletion obstruction](https://github.com/amcnamara/research-complexity/blob/75b964a823541d0be507a819ed1f57e1bfd49f4c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/barrier.md) and [earlier cofactor obstruction](../lb-host-easy/barrier.md) impose extra duties on a construction. Neither follows from a scalar comparator alone.

For the [original (3)](https://github.com/amcnamara/research-complexity/blob/119623a2073fa3a9490d6f60e628874bec400e6d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-easy/result.md#what-would-decide-the-unrestricted-comparison), one needs $`u_A\ge\kappa_A m/L`$ eventually for **each** fixed $A$, with $`\kappa_A\gt0`$. This is equivalent to the controls having the full collection of exclusions through $`B(n)-g(n)`$. Its failure gives one fixed degree and an increasing subsequence with $`u_A=o(m/L)`$ there. One can choose that subsequence so $`tu_A+1\le2^{B(n)-i}`$ at its $i$-th length, using loss $i$ up to the next such length. This would defeat one eventual exclusion. An all-length upper at some diverging loss requires eventual little-oh at one degree. An eventual $`O(m/L)`$ construction at one degree instead corresponds to $`B(n)+O(1)`$ and is consistent with (3).

**Next test.** Keep the input laws and reductions separate. [SYNTH's alternation and drift results and the new local obstruction](density.md) change the next decision. Retire the route that only thins the independent additions while retaining a universal local short-DNF error estimate and the same output test. Even a reweighted adaptive leaf needs many fresh ones for a guarantee based just on covering its positives. Test the requirement on **two consecutive odd cuts with their common even cut** on backgrounds where the rank changes slowly. A concrete adverse design is $`\lfloor |X|/\lceil L\rceil\rfloor`$. Its span meets the target and its even cuts are cheap. The missing implication is either a common positive implementation of the odd cuts at that interval scale, or a stronger lower bound surviving arbitrary redesign of the map. Failure of that one weight design would leave the unrestricted question open.

## Evidence and attribution

* Starting revision `185d7f6715d5c35c59370ddc7836a0efe18f5bdf`. This ticket supplies [the adaptive estimate](restriction.md), [the unrestricted iteration](rise.md), [the span bound](batches.md) and [the local density obstruction](density.md). Compare [CKR v2, §§2.3–2.7](https://arxiv.org/pdf/2012.03883v2#page=7), [Sheshadri v2, Theorems 7 and 8 and Lemma 16](https://arxiv.org/pdf/2608.07611v2#page=11) and [Fathi v1, Lemmas 7–8, Theorem 9 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). The specific estimates used and differences from the earlier claims are given at their applications. The choice of a matched term and an extremal core has precedent in Sheshadri. The identity of the prime, vote tree and gate model comes from the pinned comparison.
* December 26 searches of the shared history, lexical and semantic indexes, academic graph and external sources covered value-set tests, robust sunflowers, biased restrictions, bounded independence, scalar comparisons and supermodular width. The graph had S2AG CS v2 of November 10, arXiv through December 25 and partial Crossref links from July, all 2026. Citation and reference searches included preprint and published identifiers where found. Several vectors were stale. Some recent papers lacked S2AG edges, Sheshadri's identifier also resolved to an unrelated record there, and the ITCS conference link needed direct verification. The [source ledger](https://github.com/amcnamara/research-complexity/blob/185d7f6715d5c35c59370ddc7836a0efe18f5bdf/metrics/2026-12-25-circuits/documents.tsv) and primary versions above leave priority and subsequent corrections open.
* [Integer controls](lengths.py) test 77628 address cases through five bits, including empty and out-of-range addresses, and the least prime and rounded budgets for $`L=32,64,\ldots,2048`$ doubling. The illustrative sample size there is $`\lfloor\sqrt m\rfloor`$. The asymptotic results apply to the fixed admissible parameters. Each proof file describes its finite tests and formal coverage. Lean 4.19.0 checks selected combinatorial and arithmetic lemmas. The largest axiom list is `propext`, `Classical.choice` and `Quot.sound`. The full probability and circuit proofs are by hand. Independent verification is pending.

Replay from the repository root with the pinned Lean toolchain.

```sh
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar
for file in "$p"/*.py; do python3 -B "$file"; done
(cd lean && for file in "../$p"/*.lean; do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"; done)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```
