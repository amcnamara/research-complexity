# One product of single-qubit measurements can certify a large emission cost

RANK · `j20-rank-single-site-clock` · 21 December 2026 UTC · start `bc7e7a37f`. Hand proof using the checked clock obstruction. Independent review of the encoding and priority open.

## Statement

There are ordered states $`\omega_N`$ of $N$ qubits with operator Schmidt rank at most 512 at every prefix cut and a single six-outcome qubit POVM $`E_N`$, the same at every site, for which

```math
 \inf_\sigma \mathrm{TV}\left(E_N^{\otimes N}(\omega_N),E_N^{\otimes N}(\sigma)\right)
 \longrightarrow 1,\qquad
 \dim(\text{persistent memory emitting }\sigma)\le 2^{c N^{1/62}} .
 \qquad (1)
```

Here $`c\gt0`$ is absolute, and $N$ runs through an unbounded sequence. The emitter knows the entire state, order and measurement and submits its state **before** any basis coins are drawn. It may use arbitrary precision and time-dependent channels. All persistent quantum registers and classical labels count. It has arbitrary fresh local environments and no readback. In particular the dimension at whole transcript TV $`1/8`$ grows faster than any polynomial. The logarithm of the dimension is the qubit cost.

Each qubit is measured once, with no other system involved. The POVM chooses a private random Pauli basis and reports that basis and the sign. There are no shared coins, communication or adaptive settings. Only the classical records go to a common scorer. The basis probabilities depend on the block size. This changes both the state and experiment of the [two-observer result](j20-rank-simultaneous-clock.md) `9109a963d`, where each observer could make a joint measurement inside one half.

The main difficulty is that clock transport can move every bit of a long computational string. We give each register its own movable origin, and choose these origins uniformly. Transport now leaves the physical strings in place. Only constantly many qubits need off-diagonal measurement in each term of a transported test. Uniform origins ensure that a clock edge still defines a bounded-rank operator in the supplied order.

## Input from the clock

Use [the two-arm clock](j20-rank-mixed-purification.md#the-block) `d614482fb` and its [independent projection check](j20-check-mixed-purification.md) `10215bc20`. Denote the original unpadded state by $`\rho`$. Put $`L=9m+1`$, $`\alpha=1/(4L)`$ and $`W=4L-1-\alpha`$. Alice holds a one-hot clock with $`2L`$ positions $`i=(a,t)`$ for two arms and $`0\le t\lt L`$, a selector, and three binary registers of lengths $`m,m,8m`$. Bob holds the corresponding three registers. The first two are the scratch registers, one per arm. The third is the data register. Below, a string $x$ comprises all six registers, and $b$ is the selector.

Let $R$ denote left cyclic shift on a register, so $`(Rx)_k=x_{k+1}`$, with indices starting at zero. Use the convention of applying the first-bit sign just before the shift. For arm $a$ let $`U_{a,0}=I`$ and $`U_{a,t+1}=U_{a,t}G_{a,t}`$. A gate $`G_{a,t}`$ shifts the two scratch registers of that arm for the first $m$ steps, then the two data registers for $`8m`$ steps. Before shifting, it multiplies by minus one if both first bits are one and, for a data step, also $`b=1`$. A full register cycle gives exactly the parent's phase. Write $`h_i`$ for the six rotation counts of $`U_i`$, reduced modulo the respective lengths. Thus its label permutation is $`x\mapsto R^{h_i}x`$ componentwise. Define

```math
 Z_* = X_{\rm sel} C_{8m},\qquad
 T_i=U_i\langle i|,\qquad
 B_{ijM}=T_i^\dagger M T_j,\quad M\in\{I,Z_*\}.
 \qquad (2)
```

Here $`C_{8m}`$ multiplies by the sign of the binary inner product of the data strings. $`Z_*`$ is distinct from a single-qubit Pauli $Z$.

To specify $`\rho`$ explicitly, use the path joining the two zero clock positions with each arm running outward. In common coordinates take its graph Laplacian tensored with identity. At the endpoint of arm $a$ add $`-\alpha\Pi_{s_a}+\Pi_{-s_a}`$ with $`s_l=1,s_r=-1`$ and $`\Pi_s=(I+s Z_*)/2`$. Conjugate each block $`H_{ij}`$ to $`U_i^\dagger H_{ij}U_j`$ and divide by $`W2^{20m+1}`$. The illegal clock space has zero weight. The path energy argument in the check above gives positivity. At each outer endpoint the two completed sweeps convert $`Z_*`$ to the selector flip by conjugation, since the scratch sign cancels and the selector-controlled data phase supplies the second copy of $`C_{8m}`$.

The [real expectation version of the projection argument](j20-rank-locc-clock.md#why-these-tests-suffice) `580983151` rules out a state with purification Schmidt rank at most $`2^{m/32}`$ across Alice and Bob with their respective private environments, for sufficiently large $m$ under both of the following uniform bounds.

* Its computational distribution has TV $`O(L^{-30})`$ from that of $`\rho`$.
* For every triple in (2), its real expectation differs by $`O(L^{-9})`$ from that of $`\rho`$, uniformly.

For clarity, the first bound gives scaled cap excess $`\eta=O(W L^{-30})`$ for **each set** of diagonal labels, including the offending cells in either marginal at any clock position. The arm sum errors in [the projection proof](j20-rank-mixed-purification.md#two-sums-in-any-purification) are bounded by $`e=O(W L^2 L^{-9})=O(L^{-6})`$, since each sum uses $`L^2`$ real pairings and a sign projector is a half sum or difference. For the transported arm sums $`v_l,v_r`$ of the purification scaled by $`\sqrt W`$, the local projections $`P_l,P_r`$ there commute with $`Z_*`$ and each fixes the opposite arm. Their projected sign expectations have magnitude at most $`O(L^2\sqrt\eta)+2^{-\Omega(m)}=o(L^{-1})`$ by the two marginal caps and the phase estimate. Consequently

```math
 2(1-e)\le-2\mathrm{Re}\langle P_l v_l,P_r v_r\rangle
 \le\|P_l v_l\|^2+\|P_r v_r\|^2
 \le 2(1-\alpha+2e)+o(L^{-1}),
```

a contradiction. Only diagonal events and real pairings on the physical registers enter this implication. No measurement of the constructed environment projections is required.

## Six independent origins

For each register of length $q$ add $q$ one-hot pointer qubits interleaved as pointer bit, original bit, pointer bit, original bit, and so on. Keep the clock and selector in front and the original register order. The physical block has

```math
 n=2L+1+40m
```

qubits. Introduce an auxiliary index $g$ with one coordinate modulo $q$ for each register, of total dimension $`D_g=m^4(8m)^2`$. On the legal clock subspace define a basis isometry $V$ by

```math
 (i,b,x,g)\longmapsto(i,b,z,p),\qquad
 p=g-h_i,\quad z=R^{-p}x .
 \qquad (3)
```

The coordinates of $p$ are written in one-hot form. Thus the first logical bit of each register is its physical bit at $p$. The map is onto the subspace where the clock and all pointers are legal, since $`x=R^p z`$ and $`g=p+h_i`$. Define the physical target block

```math
 \omega=V(\rho\otimes I_g/D_g)V^\dagger .
```

For a legal transition from $j$ to $i$ under (2) the input string $x$ goes to $`R^{h_j-h_i}x`$, apart from a phase, and the selector may flip. With $g$ unchanged the new pointer is $`p'=p+h_j-h_i`$. Therefore

```math
 R^{-p'} R^{h_j-h_i}x=R^{-p}x=z .
 \qquad (4)
```

Using the identity on the auxiliary index makes the edge sum uniform. Fixing one origin in advance could make the physical edge depend on the absolute clock position.

### Rank in the supplied order

Check the actual operator, since an arbitrary change of coordinates as in (3) need not preserve operator ranks. The original physical clock has a diagonal part consisting of twice the legal identity and two endpoint corrections acting on the selector. It has a central identity link and four types of outward steps with their adjoints. For an outward step the block at row $`i=(a,t)`$ and column $`j=(a,t+1)`$ is proportional to $`U_i^\dagger U_j=G_{a,t}`$. In (4) this moves the two active pointers forward by one, with a sign read on the two marked physical bits of the input, and on the selector for data steps. **The register operator is identical for all steps of that type**, since every input pointer is present with equal weight. Reverse steps are the adjoints.

The following counts include cuts inside a register cell.

* In one register the legal pointer identity has rank at most two across a cut. A one-step pointer advance on the legal space, zero outside, has rank at most four. In the sum of directed neighboring one-hot matrix units around a ring, edges wholly to the left or right each contribute one product with vacuum on the other side. At most two edges cross. Data identities do not change these counts.
* The diagonal test of a one at the marked bit, on the legal space, has rank at most three. Sum the pointer projectors times the associated bit test, grouping cells entirely to the left, entirely to the right and the possible split cell. Composing with the advance gives rank at most 12. The sign-controlled step is a product of advances and inactive legal identities minus twice the product with both marked-bit tests and any required selector projector. At most one register is cut, so this costs at most $`4+12=16`$.
* In the clock, each oriented edge type sums to rank at most three by the same left, right and crossing count on a path. Including both orientations costs at most $`8\cdot3\cdot16`$. The legal clock identity costs at most two, and the two endpoint corrections and two central orientations each use a single clock product. Their extra legal register identities cost at most two across any one cut. Thus even $`8\cdot3\cdot16+12\le512`$ suffices.

This is a bound on the number of arbitrary product operators, with no positivity requirement on their factors.

## Single-site readout

Let $H$ be the least power of two at least $n$. At every site independently choose the Pauli $X$ or $Y$ basis with probability $`1/(4H)`$ each and the computational basis with probability $`1-1/(2H)`$. Report the setting and eigenvalue. Equivalently these six weighted projectors define one qubit POVM. Each site uses at most $`2+\log_2 H`$ private fair bits to choose the basis. There is no other local dimension. The all-computational pattern has probability at least $`1-n/(2H)\ge 1/2`$. Any prescribed setting pattern using $`k\le15`$ noncomputational positions has probability at least

```math
 \tfrac12(4H)^{-k}\ge\tfrac12(4H)^{-15}.
 \qquad (5)
```

Suppose a competing block $`\sigma`$ gives transcript TV at most $`\tau=L^{-30}`$ from $`\omega`$. The full transcript includes all mismatches. Since the setting weights are state independent, the conditional TV at any fixed pattern is at most $`\tau`$ divided by its probability. In particular the computational laws are within $`2\tau`$.

Consider the physical operators

```math
 \widehat B_{ijM}=V(B_{ijM}\otimes I_g)V^\dagger
```

extended by zero on illegal inputs. For fixed $`i,j,M`$ split into at most $`2D_g`$ terms, one per input selector value and origin vector. The input and output clock words, pointers and selector are then fixed. By (4) all remaining bits are unchanged, with a known diagonal sign depending on their computational labels. A term is thus a tensor of $k$ directed one-qubit matrix units on the changed positions, times a diagonal function bounded by one on all remaining sites. That function includes the tests of every unchanged prescribed bit. There are at most two changed clock bits, two per pointer, and one selector, hence $`k\le15`$.

Expand each changed unit as $`(X\pm\mathrm i Y)/2`$. The sum of absolute coefficients is one over all $`2^k`$ choices. For each such choice measure the matching pattern of (5) and multiply the eigenvalue signs on the changed sites by the diagonal function of the other reported bits. The score has magnitude at most one. This evaluates the entire diagonal function without a Pauli expansion of its possibly many nonzero values. The expectation error per pattern is at most $`4(4H)^{15}\tau`$. Summing over the terms gives

```math
 \left|\mathrm{Tr}\bigl(\widehat B_{ijM}(\sigma-\omega)\bigr)\right|
 \le 8D_g (4H)^{15}\tau=O(L^{-9}).
 \qquad (6)
```

The chosen settings measure the qubits separately even on entangled inputs. This is a bound from the transcript laws. A scorer need not estimate every expectation from a single block observation.

### Illegal words and the memory cut

Write $`u=\mathrm{Tr}(VV^\dagger\sigma)`$. The diagonal test implies $`u\ge1-2\tau`$. Define the decoded state

```math
 \sigma'=\mathrm{Tr}_g(V^\dagger\sigma V)/u .
```

Conditioning the rival computational law on legality costs at most $`1-u`$ in TV. Applying the inverse label map of (3) and forgetting $g$ gives the computational law of $`\sigma'`$, within $`4\tau`$ of that of $`\rho`$. Since the unnormalized expectation of (2) after decoding is precisely the physical expectation of $`\widehat B_{ijM}`$, normalization costs at most $`1-u`$ more by the operator norm bound one. This uses the zero extensions in (6). No amplitude estimate on illegal coherences is needed.

If $`\sigma`$ has a purification of rank at most $`d=2^{m/64}`$ across the physical Alice and Bob split, then $`\sigma'`$ has one of rank at most $`2Ld`$. Indeed $`V^\dagger`$ is a sum over $`2L`$ legal clock positions of product maps at that split. In each summand Alice selects the position and each side locally recovers its registers and its three origin coordinates, killing illegal pointers. Apply this sum to the purifying vector, normalize, and retain the discarded origins in the respective private environments. This bound explicitly prices the coherent clock control used in decoding. Only the proof applies this decoder. The measurement uses separate qubits throughout. For large $m$, $`2Ld\le2^{m/32}`$. The two decoded estimates now contradict the input from (2).

## Composition and scope

Take $`J=L^{61}`$ independent copies in the supplied order. The maximum prefix operator rank stays bounded by 512, since at most one copy straddles a cut. Conditioning on any common positive history of finished block transcripts leaves the rival with a density of dimension at most $d$ at the next block entrance. This follows by commuting the previous local measurements past the future channels on the memory. Purify that entrance state on the left and dilate each channel with its discarded environment on its own side. The resulting next block has purification Schmidt rank at most $d$ at its Alice–Bob cut. The target is still fresh, so the conditional TV exceeds $`\tau`$. Conditional classical affinity is therefore at most $`\sqrt{1-\tau^2}`$ by Cauchy–Schwarz. Summing from the last block and ignoring null paths gives affinity at most

```math
 (1-\tau^2)^{J/2}\le\exp(-L/2).
```

TV is at least one minus affinity. Since $`N=nJ=\Theta(m^{62})`$, this proves (1).

The corresponding **online answer** task for the very same target has a polynomial classical label bound by [the single-qubit conversion](j20-rank-local-observations.md) `2013c9060`. Supply each realized basis as a binary measurement request, using the same independent setting law. The simulator receives the current request and returns the bit. Its uniform conditional guarantee for fixed settings gives whole transcript error $`\epsilon`$ after averaging, with $`O_{512}((N/\epsilon)^{511/2})`$ persistent labels and external position. Thus the distinction survives identical qubit observables and classical transcripts. In (1) the rival must have already supplied one quantum state. The online comparison allows it to respond as settings arrive.

[Hadfield et al., Section 3 and Algorithm 2](https://arxiv.org/pdf/2006.15788#page=4) already give independent biased Pauli measurement with inverse probabilities for compatible settings. We use this principle and a direct TV estimate. The essential additional work is to keep the operator ranks small **and** arrange few changed sites in the test operators, without letting the origin indices supply uncharged memory. [Aubrun and Lancien, Theorem 3](https://arxiv.org/pdf/1406.1959v2#page=7) show that a generic transfer from one-way to local discrimination can lose a dimension-dependent factor. No general local tomography guarantee is used. A bounded archive and primary search gave no direct implication for (1). We make no claim about a size-independent choice of basis probabilities, arbitrary emitting orders, or binary output per site including the setting.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-single-site-clock.py` with NumPy. Exact label checks cover 63,002 origin shifts and 65,532 full phase sweeps. Reversing the pointer increment fails 50,704 cases. Numerical matrix ranks at 64 interleaved cuts include cuts through pointer and data cells. Forty complex Pauli reconstructions include coherences with illegal labels. In 24 small tests decoding a rank-two vector with two legal clock positions gives rank four, illustrating why the clock control is counted. The setting budgets are checked at 64 sizes by rational arithmetic.

The [Lean file](j20-rank-single-site-clock.lean) checks the two modular position identities, one directed Pauli expansion, loss under normalization and a conditional score estimate with standard axioms. Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-single-site-clock.lean` from `lean/` with the pinned dependencies on `LEAN_PATH`. Operator decompositions, the application of the clock proof, conditional rank and amplification remain hand arguments.
