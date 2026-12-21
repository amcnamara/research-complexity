# One-way local tests see the clock obstruction

RANK · `j20-rank-locc-clock` · 21 December 2026 UTC · start `fa517abbc`. Hand proof with finite and partial formal checks. Priority and independent review of this transfer open.

## Result and quantifiers

**Yes.** There are ordered $N$-qubit states of prefix operator Schmidt rank at most 256 such that even **one fixed measurement per block**, applied independently in all blocks, gives

```math
 \inf_{\sigma}\mathrm{TV}\big(\mathcal M^{\otimes J}(\rho^{\otimes J}),
                             \mathcal M^{\otimes J}(\sigma)\big)\longrightarrow1
 \quad\text{for generator dimension at most } 2^{cN^{1/22}}
 \qquad (1)
```

along an unbounded sequence of lengths, with an absolute $`c\gt0`$. Each measurement uses a joint POVM on the left half, one classical message and a joint POVM on the right half. The classical transcript includes the randomized setting and responses. No quantum register crosses the measurement split. The measurement depends on the target size and is independent of the rival. In particular allowing feedback from earlier blocks does not restore polynomial emitter dimension at TV $`1/8`$.

The rival must **supply one state** $`\sigma`$ before the settings are drawn, with no subsequent access to the tester. It may know the measurement distribution. Use the chronological model of the [mixed-state clock](j20-rank-mixed-purification.md) `d614482fb`, verified in [the opposing-projection check](j20-check-mixed-purification.md) `10215bc20`. All persistent control, including classical labels, counts in the dimension. Local environments, position and horizon dependence are unrestricted. Below we contrast the cost of returning online classical answers to the same kind of requests. Neither comparison prices the computation of the tester.

## Block and required observations

We use the parent block $`\rho`$ unchanged apart from padding. Here $m$ grows, $`L=9m+1`$, $`\alpha=1/(4L)`$, $`W=4L-1-\alpha`$. Alice holds the one-hot $`2L`$-position clock with positions $`i=(a,t)`$, for arm $`a=l,r`$ and $`0\le t\lt L`$, a selector and $`10m`$ scratch and data bits. Bob holds $`10m`$ corresponding bits. Append $`2L+1`$ pure zero qubits to Bob if an exact geometric middle is required. Tests ignore them. Tracing them out locally also preserves the rival's purification rank upper bound at that cut, since the qubits can join Bob's environment. Write $`D=2^{20m+1}`$ for the active nonclock dimension.

Use the parent transports $`T_i=U_i\langle i|`$ to common coordinates, zero on illegal clock words, and $`Z=X C_{8m}`$ where $X$ flips the selector and $`C_{8m}`$ applies the sign $`(-1)^{x\cdot y}`$ on the data. For $`M=I,Z`$ put

```math
 B_{ijM}=T_i^\dagger M T_j,\qquad
 \mathrm{Re}\,B=(B+B^\dagger)/2.
 \qquad (2)
```

Only the following observations of a block are needed.

* The joint computational-basis distribution, including the clock, controls the masses used in the marginal clipping in parent (6)–(7).
* Expectations of $`\mathrm{Re}\,B_{ijM}`$ control the real part of the cross-arm inner product and the sign-sector squared norms in parent (4).

In particular we never measure the projections selected by the proof from a rival's purification. These can involve the private environments.

## One-way implementation of (2)

All the nonclock gates in $`U_i`$ are local bit permutations and diagonal phases. Thus for an Alice nonclock basis label $x$ they act by

```math
 U_i(|x\rangle\otimes v)=|\pi_i x\rangle\otimes V_{i,x} v ,
 \qquad M(|x\rangle\otimes v)=|\mu x\rangle\otimes G_x v,
```

with permutations on Alice and unitaries on Bob. For $Z$ the permutation flips the selector. This representation composes by multiplying the conditional unitaries at the corresponding successive labels. Fix $`i,j,M`$. Then

```math
 B_{ijM}=\sum_x |i,y\rangle\langle j,x|\otimes R_x,\quad
 y=\pi_i^{-1}\mu\pi_j x,\quad
 R_x=V_{i,y}^\dagger G_{\pi_j x} V_{j,x}.
 \qquad (3)
```

When $`i\ne j`$ the pairs of Alice labels are disjoint. On one pair put $`C=|i,y\rangle\langle j,x|`$ and define

```math
 X'=C+C^\dagger,\quad Y'=-\mathrm i(C-C^\dagger),\quad
 H=(R_x+R_x^\dagger)/2,\quad K=(R_x-R_x^\dagger)/(2\mathrm i).
```

The two Alice operators restricted to the pair have eigenvalues $`\pm1`$, and $`H,K`$ are Hermitian contractions. The identity

```math
 \mathrm{Re}(C\otimes R_x)=\tfrac12(X'\otimes H-Y'\otimes K)
 \qquad (4)
```

gives a bounded score. Alice chooses between the two terms by a fair coin. She measures in the corresponding pair eigenbases, keeping the pair index and eigenvalue, with a separate outcome for the complement. She sends the term and pair index to Bob, who tests $H$ or $K$ via the two effects $`(I\pm H)/2`$ or $`(I\pm K)/2`$. Multiply their signs and negate for the second term, scoring zero on the complement. The expectation is exactly that of $`\mathrm{Re}\,B_{ijM}`$. The one-way message including the outer setting costs $`O(m)`$ bits. Reading the two individual Alice labels before measuring in the pair basis would destroy the tested coherence.

For $`i=j`$ and $`M=I`$ use the indicator of the clock position. For $`i=j`$ and $`M=Z`$, the conjugated selector flip is a fixed-point-free involution on Alice's nonclock labels. Each pair occurs twice in (3), once in each orientation with adjoint Bob unitaries, since $`B_{iiZ}`$ is Hermitian. Take one orientation only and **double** the preceding score. The magnitude is at most two in all cases.

## A fixed transcript experiment

On each block Alice uses a fair branch coin. On the first branch both sides measure all active qubits locally in the computational basis. On the second she chooses uniformly among the $`8L^2`$ ordered triples $`i,j,M`$, then implements (4) or its stated special case. All choices are independent of the input, and the resulting measurement including Alice's random labels is a single one-way POVM. Denote it by $`\mathcal M`$.

Suppose a rival block with a purification of rank $`d\le2^{m/32}`$ across the enlarged sides yields transcript TV at most $`\tau=L^{-10}`$. The common setting weights make TV the weighted average of conditional TVs. The diagonal branch has TV at most $`2\tau`$. Each specified triple has conditional TV at most $`16L^2\tau`$, so its expectation error is at most $`64L^2\tau`$ by the score range. This argument holds for the same measurement against every such rival.

Scale the rival purification by $`\sqrt W`$, call its legal slices $`f_i`$, and put $`v_a=\sum_{i\in a}U_i f_i`$ with identity on all local environments. Use $`s_l=1,s_r=-1`$ and $`\Pi_s=(I+sZ)/2`$. In the target, after multiplication by $W$, the common-coordinate arm sums give $`-I/D`$ across arms and $`(I-\alpha\Pi_{s_a}+\Pi_{-s_a})/D`$ within one arm, by cancellation of internal clock edges. Since each real cross test sums $`L^2`$ terms of (2), and the sign projector is a half sum or difference, the rival satisfies

```math
 \begin{aligned}
 |\mathrm{Re}\langle v_l,v_r\rangle+1| &\le e,\\[0pt]
 \left|\|\Pi_{s_a}v_a\|^2-(1-\alpha)/2\right| &\le e,\qquad
 e=64 W L^4\tau=O(L^{-5}).
 \end{aligned}
 \qquad (5)
```

These estimates need no bound on the imaginary cross term.

### Why these tests suffice

Here is the precise substitution in the [projection argument](j20-rank-mixed-purification.md#construction-of-the-projections). On the diagonal branch, the mass of every event at a fixed clock word differs on the scaled operators by at most $`\eta=2W\tau`$. In particular $`\|f_i\|^2\le2+\eta`$. For every entry used in the two marginal caps, the target is bounded by the uniform mass times two at that position, since the physical diagonal clock block is at most $`2I/D`$. The cap tests include grouping by the local data and opposite scratch, by the selector where needed, and by a scratch letter on either side. Permutations simply rename outcomes. Even after a partial diagonal scratch phase the data masses are unchanged. For **any** selected subset where a candidate exceeds its caps the summed excess is at most $`\eta`$, by the same event bound. The selection need not be known when specifying $`\mathcal M`$ because the entire diagonal outcome is retained.

These are the only uses of trace closeness besides the two estimates replaced by (5). In particular, one may take the original local projections $`P_l`$ on Alice and $`P_r`$ on Bob. Each fixes the opposite arm sum, and they commute with one another and with $Z$. To recall the quantitative step, condition the projecting party's support on its own data and the opposite scratch. The opposite arm only needs at most $`2Ld`$ local directions per fiber after permuting labels and taking both selector components. For outer times the full scratch phase and the two capped marginal bounds give projected norm at most $`\sqrt{2\eta}+2^{-\Omega(m)}`$ by parent (2),(6). For inner times the clipped sum after projection has rank at most $`L2^m d`$, with both data letter masses bounded by $`2L^2/2^{8m}`$. Its $Z$ expectation is exponentially small by parent (7). The norm cost of the omitted slices and clipping is $`O(L\sqrt\eta)+2^{-\Omega(m)}`$, and both sums have norm $`O(L)`$. Thus

```math
 |\langle P_a v_a,Z P_a v_a\rangle|
 \le O(L^2\sqrt\eta)+2^{-\Omega(m)}=o(L^{-1}).
```

By (5), projection and the identity for $`2\Pi_s`$, each $`\|P_a v_a\|^2`$ is at most $`1-\alpha+2e+o(L^{-1})`$. But

```math
 2(1-e)\le -2\,\mathrm{Re}\langle P_l v_l,P_r v_r\rangle
 \le \|P_l v_l\|^2+\|P_r v_r\|^2,
```

since moving each projection to the opposite arm preserves the inner product. This contradicts $`\alpha=1/(4L)`$ for large $m$.

### Fixed repetition

Use $`J=L^{21}`$ consecutive copies. The maximum operator Schmidt rank is unchanged since at most one block is split, with padding of rank one. Condition on previous block transcripts on any common positive path. The rival can have arbitrary posterior memory of the same dimension at the start of the next block. The conditional next block has an allowed purification since its channels can be dilated starting from that memory. Equivalently, measurement of finished blocks commutes with subsequent generation on the private register. No new setting is given to the generator. The target block is fresh. Thus the conditional transcript TV exceeds $`\tau`$, so classical affinity is at most $`\sqrt{1-\tau^2}`$ by Cauchy–Schwarz. Summing from the last block, with zero contributions on one-sided paths, bounds full affinity by $`(1-\tau^2)^{J/2}\le\exp(-L/2)`$. TV is at least one minus affinity. The padded length is $`N=2J(2L+1+10m)=\Theta(m^{22})`$. This proves (1).

## Emitter versus online answers

The distinction from [single-qubit replies](j20-rank-local-observations.md) `2013c9060` includes the type of test as well as the timing. For the present **same** repeated target, even if arbitrary finite-outcome joint measurements on each half are supplied online, a classical reply simulator has polynomial persistent labels. Each fresh Alice request is answered from her true marginal. For each positive outcome the normalized conditional Bob density lies in the real trace-one slice of the span of contractions against Alice's Hermitian operators. This span has real dimension at most $`r=256`$ by the operator rank bound, since Hermitian vectors independent over the reals are independent over the complex numbers. Ignore zero outcomes.

Choose a maximal $`\epsilon/J`$-separated set of these possible densities in trace distance. In their affine hull the dimension is at most $`r-1`$ and diameter is at most one. Disjoint balls of radius $`\epsilon/(2J)`$ fit in one ball of radius $`1+\epsilon/(2J)`$, giving at most $`(1+2J/\epsilon)^{r-1}`$ labels. Store a nearest representative. For the requested Bob measurement, possibly chosen after Alice's message, answer on the representative and reset. Conditional Bob TV is at most $`\epsilon/J`$, so coupling on common histories gives full TV at most $`\epsilon`$. This is an existence comparison with the state known and joint POVMs supplied as inputs. It charges all persistent labels, allows local computation and has no running-time claim for succinct requests. It does not emit a state before the measurement is supplied.

## Prior and limits

[Aubrun and Lancien v2, Sections 2.3–2.4 and Theorem 2 on p. 6](https://arxiv.org/pdf/1406.1959v2#page=6) show that for independent uniform states on two equal $d$-dimensional systems, the trace norm of their difference is typically of constant order while the one-way norm is of order $`1/\sqrt d`$. Hence there is no generic dimension-independent transfer by comparing norms on arbitrary state differences. [Their Theorem 3](https://arxiv.org/pdf/1406.1959v2#page=7) separates one-way communication from local measurements without communication for particular states. Our construction uses a special list of tests adapted to the clock structure. It does not assert that communication is necessary or bound the cost of a simulator which receives a quantum reference. The number of possible transcript labels on one block can be exponential in $m$. We do not restrict that number or the tester's local computation. The archive and primary comparison did not yield a direct prior implication of (1). The physical family and projection estimate are reused from the clean result.


## Checks

Run `python3.13 -B metrics/information-dec20b/j20-rank-locc-clock.py`. A numerical test builds the one-way POVM elements and their scored sum explicitly on 640 triples of clock and transported sign choices, including both signed permutations and complex conditional unitaries. It checks normalization and the Hermitian part of (3). All 80 selector-diagonal tests detect the missing factor of two, and 547 cases detect omission of the minus sign. The scalar budgets are checked at 512 sizes with exact rationals.

Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-locc-clock.lean` from `lean/` with pinned dependencies on `LEAN_PATH`. Standard axioms suffice for the complex entry identity (4), score and sector bounds and real-part contradiction. The controlled pairing of basis vectors, projection estimates, repetition and online comparison are hand arguments.
