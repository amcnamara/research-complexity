# How much of a dense column law can one monotone test reject?

**Circuit obligation, candidate.** One explicit law forces every successful test of subexponential size to have exponentially many nonzero Fourier coefficients on some intermediate wire, whenever $`\log(1/p)=o(v)`$ for its rejection probability $p$. Another law has exponentially many connected supports and full binary variation rank on every edge subset, yet a single cubic-size test rejects every sample. The uniform mass guarantee for unrestricted tests remains open.

## Model and strongest bound

Use the [two-address model with both closures](../../../../SPRINT.md). Fix any odd public charge on a graph with $v$ vertices, $m$ edges, maximum degree at most $`\Delta`$ and edge expansion at least $`\alpha\gt0`$. Write $`P=\sum_w 2^{d_w}=\Theta_\Delta(v)`$ for the ports and $`N=C_1(G)+1\ge P`$. Count physical binary AND and OR gates once with free constants, wires, depth and reuse. The comparison circuit for $`C_1`$ may also use one counted unary NOT. Tests are deterministic and monotone. They accept every raw row and hence its upward closure. Rejection of a column includes everything below it. The law is used only in choosing and evaluating the test.

On any sufficiently large **two-vertex-connected** such graph, [thin separated stars](stars.md) and sample uniform odd demands conditional on the resulting support. All supports span, retain at least two thirds of the edges and pairwise share at least a third. Every atom of the support law has probability exponentially small in $v$. Use the **same distribution** for every test.

Restrict each wire to raw rows parameterized by the global edge address vector. Let $K$ be the largest size of a wire's real Walsh support with zero adjoined. For a test of $s$ gates and rejection probability $p$, [the physical gate bound](spectrum.md) gives

```math
p\le e^{-cv}(P4^\Delta+4sK^2),
\qquad c=c(\alpha,\Delta)\gt0.
```

A zero output on a column requires a balanced active cut among the pairwise frequency differences of some gate's two operands or one input's frequencies. Expansion makes such a cut large. A fixed large set of edges survives the thinning with exponentially small probability. This counts actual operand pairs even in a DAG. The proof applies to each odd demand separately.

The [semantic variant](reasons.md) allows different explanations on each column, starting with arbitrary consequences of up to $`v/4`$ local equations and using arbitrary valid binary implications. With all asserted Boolean functions supported on a common frequency set $W$ containing zero, the achievable mass is at most $`|W+W+W|e^{-\tau\beta v/4}`$. This permits taking just one failed child to explain a failed AND. There is no bound on the number of steps or their reuse.

For fixed powers $a,b$ and $`\log N=o(v)`$, achieving $`s\le N^a`$ and $`p\ge N^{-b}`$ thus forces exponential $K$, and exponential total frequency count even for a menu of adaptive explanations. A linear-size AND of address predicates can itself have exponential $K$. **The missing step** is to control the frequencies needed to justify a substantial set of rejections by small circuits with such gates. Neither inequality gives a general gate lower bound.

## What joint tests can achieve

* [Parity lists](lists.md) combine consistent restrictions of masks at cost $`O_\Delta(P)`$ plus at most eight gates per candidate pair of child patterns. On a four-regular family with $`P=16v`$, one $`O(v^3)`$-gate test covers all $`2^{v/2}(1+3v/2)`$ equidistributed supports and every odd demand. A single complete parity guess covers at most one support. On the star law even arbitrary alternative parity derivations with sharing reject at most $`O_\Delta(P+s)e^{-cv}`$.
* [Two incidence maps](routing.md) can share every host edge. With represented masses $`p_1,p_2`$, substitution costs $`L_1,L_2`$ and rank loss $h$ after fixing a first image, one test achieves at least $`\min(p_1,p_2)`$ at cost plus one at most $`\max\{N+L_1,2^h(N+L_2)\}`$. A bounded-degree family with $`2^{\Theta(v)}`$ supports has $`h=0`$ and mass one at cost plus one at most $`N+P`$. All choices of shifts, representatives and local tuples are priced or wired into the design.
* [Disjoint groups](groups.md) give a limit on the two uses of the host. On six-regular twin expanders with $`P=64v`$, under the star law, if neither substitution uses a group larger than half, $`p_1p_2q\le 2^{-\Omega(m)}`$. Here the first image covers all rows, $q$ is the fraction of second rows surviving under one saved first image, and each claimed support must exclude host rows for **all** its demands. The latter is automatic for equivariant substitutions once one demand is excluded. The proof allows nonlinear maps.
* [Local substitutions](stars.md) attaining mass $p$ must permute singleton tuples except at $`O_{\alpha,\Delta}(\log(1/p))`$ vertices. [Scattered ports](ports.md) also obstruct comparisons pointwise above or below a specific weight threshold, even allowing some gates mixing vertices. These statements concern particular uses of a shared producer. They impose no such form on an optimum.

## Decision for the circuit obligation

The [same-host criterion](../l2-same-host/relative.md) at `72dc226a251f243d061c39d56b994baff7cd64f8` makes the universal mass question equivalent to a polynomial comparison of $`C_0+1`$ and $N$. The present tests address mixtures simultaneously. They require no fixed regional recombination. The [normalization of columns](../l2-escape/bob.md) at `81ca684437dcee60f68899beb7a4d36e749f06ec` and the [cycle and matching construction](../l2-global/span.md) at `467830140a56f863779f8974894887f7a23b3aee` supply background. None of the structural bounds assumes the external lifting exponent.

A concrete next decision is whether every small test on the star law can explain a fixed fraction of its rejections using a common set $W$ of size polynomial in $`s+P`$ under the semantic rules above. A positive answer would give an exponential gate bound for tests rejecting constant mass there. A contrary example must force many frequencies across the explanations even when an explanation can skip a large AND. Merely appending large spectra to a test cannot establish this. This is a proposed investigation, with no such simulation assumed.

## Verification and replay

These are author checks of hand arguments. No independent verdict is claimed.

| File | What the check covers |
| --- | --- |
| [stars.py](stars.py) | Of 65,536 two-bit singleton codes, exactly the 24 permutations meet every local distinction. On the complete graph of order four there are 19 masks, 56 selected local events and 896 extension checks. Collapsing a pair of tuples gives rejection mass $`15/224`$ for the minimal monotone receiver. The twin graph gives 127 cuts and 103,500 partition and coordinate-loss checks. |
| [routing.py](routing.py) | With 20 vertices, 116 edges and 69,888 ports, the two ranks are 53 each and the joint rank is 106. All edges are shared, 32,768 supports are represented and 232 paired basis targets route. All 4,096 pairs on the four-vertex complete graph give the predicted translation counts. |
| [lists.py](lists.py) | On a triangular prism with an extra matching, $`v=6`$, $`P=96`$. A 1,764-gate implementation accepts all 4,096 rows and rejects exactly the 2,560 targets among 131,072 slope and odd-demand pairs, including noncanonical inputs in the enumeration. The overlapping derivation raises the cumulative gate count to 2,016. |
| [spectrum.py](spectrum.py) | On seven vertices, 94 connected spanning masks, 6,016 columns and 2,532,736 signed triangle checks. Of 65,536 Boolean operand pairs, 52 avoid the balanced differences. All 26 with the required vanishing pass. Dropping avoidance gives 3,584 failures. The semantic check covers 4,379,904 small-shore identities on cycles, then 288 product and 1,444 implication checks for a nine-cycle frequency set. |

The semantic cutoff matters. On the eight-cycle take two disjoint two-vertex sets. Each has a signed cut of absolute value one, but the sum of their cuts splits the vertices equally and receives value zero. All 128 odd demands therefore violate the relaxed initial-line identity if the small representative can have size **equal** to a quarter. The proof keeps this representative strictly smaller and still permits a quarter of the equations.

* [Count.lean](Count.lean) proves the energy identity, the rectangle bound and its equality consequence given orthogonal rows, flat signs on the chosen normals and a covering count. For Walsh rows, unequal rows cancel in pairs by toggling a coordinate where their indices differ. A nonincidence rectangle has just one possible offset per normal and constant signs there. These identifications, coverage and the graph argument are by hand.
* [Rank.lean](Rank.lean) proves the shared-label criterion for clamping, the quotient dimension, the number of copies over the binary field and coverage by translations. The graph realizations and the costed circuit are by hand.
* [Signed.lean](Signed.lean) proves the Gram decomposition given the signed block factorization, its null implication and both binary steps over the rationals. Finite Boolean Walsh coefficients are rational by the averaging formula. The cut factorization, Boolean function identities, induction over the circuit, probability bounds and extension to semantic proofs are by hand.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound` on all ten declarations. Replay from the repository root with the pinned dependencies built. The following uses the local Mathlib checkout and allows a different packages directory via `PACKAGES`.

```sh
set -e
t=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-mass
for f in stars routing lists spectrum
do
  python3 -B -Werror "$t/$f.py"
done
node graph/github_math.cjs "$t"/*.md
packages=${PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
export LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
for f in Count Rank Signed
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$f.lean")
done
```

## Attribution and search limits

[Grigoriev, Section 3, Corollary 1](https://logic.pdmi.ras.ru/~grigorev/pub/square_journal.pdf#page=11) treats Positivstellensatz degree for Tseitin instances. Compare [the presentation via pseudoexpectations](https://www.sumofsquares.org/public/lec03-2_lowerbounds_csp.html) and the [historical local width argument](https://github.com/amcnamara/research-complexity/blob/e8452e3c565e750bec0821198d2f402492a59690/branches/semantic-walsh-rank.md#sw-tseitin-a-proof-width-lower-bound-for-the-enlarged-local-cone). Here a fixed circuit can use arbitrary degree. We count which **fixed differences of frequencies** can become balanced cuts when the connected slope mask varies. [Forney, version 2, page 3](https://arxiv.org/pdf/1306.6264v2#page=3) supplies background on equality and zero-sum constraints. [Gavinsky et al., Section 1.1, Theorem 1.2](https://arxiv.org/pdf/1205.1478#page=3) discuss the equal-probability version of the read-limited inequality. The group proof derives the two-read case with unequal probabilities by iterated Cauchy–Schwarz.

I checked the shared program and historical index, semantic search and the offline academic graph for Tseitin arguments, Fourier support, normal graph realizations, rank costs and limited reads. Some local vectors were stale. The snapshot includes S2AG CS of 10 November 2026, partial Crossref links from July and arXiv metadata through 25 December. Both-direction checks for Grigoriev's DOI `10.1016/S0304-3975(00)00157-2` found 61 citing records and no matched references. Finner's DOI `10.1214/aop/1176989534` was unresolved. Kashyap's `0711.1383` and `10.1109/TIT.2009.2023718` led to one record with no local links. Coverage for Forney `1306.6264` was partial. The Fourier comparison `2403.03933` had one citing record and 15 references. Edition matching and coverage are incomplete. Priority remains open.
