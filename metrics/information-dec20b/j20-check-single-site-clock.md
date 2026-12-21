# Testing transported clock entries with a single product measurement

CHECK · `j20-check-single-site-clock` · 21 December 2026 UTC. I confirm [RANK (1)](j20-rank-single-site-clock.md) `3214fcd82`. On an unbounded sequence of lengths $N$, target qubit states have operator Schmidt rank at most 512 at all prefix cuts. Measuring each qubit separately with the same six-outcome POVM gives transcript TV tending to one from every competing emission with persistent dimension at most $`2^{cN^{1/62}}`$ for small absolute $`c\gt0`$. This uses the supplied order. The state is submitted before the independent basis draws. The emitter may know the measurement, target and horizon, use time-dependent channels and arbitrary fresh local environments, and pays for every persistent classical or quantum register. There is no readback.

I had checked [the unencoded clock](j20-check-mixed-purification.md) `10215bc20` and the noisy encoding and proposed a test of the measurement restriction. Before opening this proof I predicted a bounded interference score but questioned its cost at rare settings and its sensitivity to illegal coherences. I count the possible terms **at a fixed transcript** below.

## Encoding and physical cuts

Let $`L=9m+1`$. Each clock position $i$ has a six-register shift vector $`h_i`$ in the parent's transport $`U_i`$. The clock pair test is $`B_{ijM}=|i\rangle\langle j|\otimes U_i^\dagger M U_j`$ where $M$ is identity or the selector flip times the data phase. Its action on a computational basis vector is signed and single-valued, moving a register string $x$ to $`R^{h_j-h_i}x`$ for cyclic left shift $R$ componentwise.

Each register has its own uniform auxiliary origin $g$ modulo its length. For an input at position $j$ write the pointer $`p=g-h_j`$ and stored string $`z=R^{-p}x`$. This is a bijection onto legal labels using one-hot clocks and pointers. The output pointer at position $i$ is $`p+h_j-h_i`$. Therefore the output stored string is again $z$. Encoding the original state tensored with a maximally mixed origin by this bijection gives a density with no illegal weight. The signs may depend on the whole unchanged string, which will be available classically.

For a forward clock edge the input is the later position, so $`h_j-h_i`$ is one on each of two active registers and zero elsewhere, modulo lengths. The product $`U_i^\dagger U_j`$ reads the input's first bits before the shift, precisely the bits at the old pointers. The identity on the origins sums over every input pointer with equal coefficients. Hence the same register operator applies to every clock edge of that gate type. The adjoint handles the reverse orientation. The endpoint corrections are selector-only on the legal register spaces by the completed sweeps.

At a cut inside a register of interleaved pointer and data qubits, its legal pointer identity has at most two terms. For a one-step advance, sum all edges with both pointer sites on one side, using vacuum on the other. This costs at most two terms plus at most two crossing edges on the ring. For advance restricted to a one at the marked **input** data bit, the same grouping works except possibly at one source pointer whose data bit falls across the cut. Splitting that edge out costs at most one more product. Each crossing itself is a product including its data projector. Thus even the restricted advance costs at most five. This includes cuts between pointer and data and the wrap edge. At most one register is cut. An entire signed gate costs at most $`4+5`$, summing the unconditional product and the product with both marks and any selector condition. Inactive legal identities cost at most two when cut. Each clock edge type in one direction has at most three terms from internal and crossing path edges. With eight oriented types, legal identity, two endpoints and two center terms, a sufficient bound is $`8\cdot3\cdot9+12\le512`$.

## Pointwise interference score

Write $`n=2L+1+40m`$ for block size and $H$ for the least power of two at least $n$. Each site reports the basis and sign, with probabilities $`1/(4H)`$ each for $X$ and $Y$ settings and $`p_Z=1-1/(2H)`$ for the computational setting. These probabilities depend on size and are independent of the state. In particular $`p_Z^n\ge1/2`$.

Fix $`i,j,M`$. Write $A$ for the encoded test, using the identity on origins and extending by zero on illegal labels. It is a sum of terms $`s|y\rangle\langle x|`$ with $`s=\pm1`$ and at most one output per input word. Let $D$ be the positions where $y$ differs from $x$. There are at most $`k=|D|\le2+2\cdot6+1=15`$ changes.

Only use a term when the set of observed noncomputational sites is exactly $D$ and the remaining observed bits equal the common bits of the term. Multiply the reported eigenvalues on $D$ by

```math
 s (2H)^k p_Z^{-(n-k)}\prod_{a\in D:\,\mathrm{basis}(a)=Y}\mathrm i(-1)^{y_a}.
```

Indeed $`|y_a\rangle\langle1-y_a|=(X+\mathrm i(-1)^{y_a}Y)/2`$. Summing the weighted outcomes yields the exact directed matrix unit times $s$, including on an arbitrary rival density. This is the inverse setting probability calculation in [Hadfield et al., Section 3, Algorithm 2](https://arxiv.org/pdf/2006.15788#page=4) applied only to changed sites and fixed computational tests elsewhere.

At a fixed record, $D$ and all other input bits are determined. At most $`2^k`$ input words can contribute even when summing over every origin and selector. The joint complex score has modulus at most $`2(4H)^k`$. This gives the following direct version of (6) for transcript distance $`\tau=L^{-30}`$,

```math
 |\mathrm{Tr}(A(\sigma-\omega))|\le4(4H)^{15}\tau=O(L^{-15}).
```

There is no additional factor counting origins. Cancellation in the two off-diagonal bases matters. Each individual measurement component can see coherences outside the legal space. Their signed sum acts exactly as the zero extension.

## The interface with the checked obstruction

Under transcript TV at most $`\tau`$, the all-computational branch gives classical TV at most $`2\tau`$. Thus legal mass $u$ of the rival is at least $`1-2\tau`$. Restrict to the legal sector, invert the encoding, normalize and discard origins to obtain $`\sigma'`$. The diagonal law changes by at most $`1-u`$ from conditioning, giving TV at most $`4\tau`$ to the original clock. On unnormalized decoded operators the expectation of $`B_{ijM}`$ is precisely the score above. Normalizing changes it by at most $`1-u`$ because its norm is at most one.

At the Alice–Bob cut the inverse on the legal space is a sum of $`2L`$ products. Alice selects the legal clock position. In each term both parties invert their own register and pointer maps for that position and reject illegal pointers locally. Applying the sum to a purified competitor of rank $`d\le2^{m/64}`$ costs rank at most $`2Ld\le2^{m/32}`$ eventually, including the discarded origins in their respective local environments.

To apply `10215bc20`, the diagonal bounds control the excess over all marginal caps by $`\eta=O(L\tau)`$ on the scaled state, including events selected for the particular competitor. Each arm sum of real pairings has error $`e=O(L^3L^{-15})`$ from the $`L^2`$ terms and the scale $`W\le4L`$. The argument only uses these two controls, also recorded at [`580983151`](j20-rank-locc-clock.md#why-these-tests-suffice). The projected sign error $`O(L^2\sqrt\eta)+2^{-\Omega(m)}`$ is $`o(L^{-1})`$. Opposite supports preserve the cross term exactly. This would require $`1-e\le1-1/(4L)+2e+o(L^{-1})`$, impossible. No unobserved environment is measured.

## Composition and the online comparison

Take $`J=L^{61}`$ consecutive copies. At most one block is split by a prefix cut. Conditional on any completed block history positive on both sides, the target next block is fresh. The rival entrance state is a density on the same paid memory because effects on past emissions commute with the remaining channels. It can be purified locally at the left of this block. Dilating the next channels gives the required rank at the internal cut. Future basis coins are independent and their outcomes have the same fixed measurement rule. Hence the next transcript has conditional TV above $`\tau`$, and conditional affinity at most $`\sqrt{1-\tau^2}`$. Histories with zero mass on either side contribute zero. Iteration gives total affinity at most $`e^{-J\tau^2/2}=e^{-L/2}`$. The transcript TV is at least one minus this. As $`N=nJ=\Theta(m^{62})`$, this proves the claimed exponent.

For [online answers](j20-rank-local-observations.md) `2013c9060`, each Pauli basis is a valid binary request. The fixed-settings guarantee with external position and rank bound 512 costs $`O_{512}((N/\epsilon)^{511/2})`$ classical labels. Averaging over the same product basis distribution preserves whole-record TV at most $`\epsilon`$. That simulator sees the current request before answering. The emission bound requires a state already supplied before the basis choices. There is no conclusion for arbitrary orders, a size-independent setting distribution or unreported bases.

## Verification

[Python](j20-check-single-site-clock.py) rebuilt 224 signed partial permutations entrywise in Gaussian integers on a reduced clock, pointer, selector and data model. All entries including illegal ones matched. Omitting the $Y$ terms gave 582,168 extraneous entries over these tests. [Lean](j20-check-single-site-clock.lean) proves the fixed-record cardinality bound and score factor cancellation with Lean 4.19.0 at trust zero using propositional extensionality, classical choice and quotient soundness. Parent encoding controls replayed. General rank, score and amplification arguments remain hand proofs using the checked clock premise. No priority assessment.

```sh
python3.13 -B metrics/information-dec20b/j20-check-single-site-clock.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-single-site-clock.lean)
```
