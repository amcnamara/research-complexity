# A free answer on part of a question defeats the deletion test

**TIMING · `i20-timing-many` · 20 December 2026.** Starting revision `67cb0bd8e`. The [binary deletion theorem](i20-synth-timing.md) at `bd9b7bbe4` and the [two-party dual argument](i20-timing-bipartite.md) at `36e18b3c7` both give a linear bound on gain in terms of discarded message probability when all deletion gaps are positive. This fails for three players with more settings.

**Counterexample.** There is a three-party XOR game with independent uniform questions of sizes $`6,320,320`$ and a deterministic target on every triple. Its optimal entangled no-message bias is

```math
u=\frac{7+6\sqrt2}{150}.
```

Deleting any one setting without renormalizing the law lowers the optimum by at least $`1/(4096\cdot150)`$. Yet the minimum marginal message entropy for gain $`\delta`$ is of order $`\delta^2\log(1/\delta)`$. In fact the gain can be proportional to the square root of the total leading eigenvalue loss. An optimal local strategy allows a free answer on an event of probability $`1/12`$ inside one setting.

## Model

Use [the same entropy convention](i20-timing-bipartite.md#cost-and-conclusion) with three parties. Allow any finite input-independent prior entanglement, one independent private classical question per party, any finite fixed schedule of messages and one answer sign per party. Encode all branches, routes and switches on the wires. Keep local environments. Sum the actual marginal von Neumann entropies in bits at all sends, including repeated hops. The score is the expectation of the target sign times all answers. There is no free public selector. All trials count.

Without communication the observables are local Hermitian contractions on a shared unit vector $`\psi`$. Deletion means setting the terms involving one setting to zero, without redistributing their weight. Equivalently permit all the same strategies and force the corresponding observable to be zero. We give the construction first as a sparse sum, then fill every missing sign while preserving strict gaps.

## The 23 terms that determine the value

Alice's labels in order are $`+, -, Z, X, 3, 4`$. Bob and Charlie each use $`0,1,2,3,4`$ before adding private tags. Write $`A,B,C`$ for the respective observables with those subscripts. Products across parties commute. Take expectations in the shared state throughout. Define

```math
J(U,V;R,S)=U(R+S)+V(R-S).
```

Here $U,V$ act on one party and $R,S$ on the others. The sparse operator is

```math
\begin{aligned}
K={}&A_+(B_0+B_1)(C_0+C_1)+A_-(B_0-B_1)(C_0-C_1)\\[0pt]
&+A_Z B_1 C_0+A_Z B_0 C_1+A_X B_2 C_2\\[0pt]
&+J(A_3,A_4;B_1 C_0,B_2 C_2)\\[0pt]
&+J(B_3,B_4;A_Z C_0,A_X C_2)\\[0pt]
&+J(C_3,C_4;A_Z B_0,A_X B_2).
\end{aligned}
```

Its first line has expectation at most four. Bound the two terms by the products $`\|(B_0\pm B_1)\psi\|\|(C_0\pm C_1)\psi\|`$ and apply Cauchy–Schwarz and the parallelogram identity. The next three terms have bounds one. Each $J$ has bound $`2\sqrt2`$, by Cauchy–Schwarz applied to the pair of vectors on either side. Write $`K_*=7+6\sqrt2`$ and $`D=K_*-\langle K\rangle`$. All individual grouped deficits are nonnegative.

Use the three-qubit GHZ state $`(\lvert000\rangle+\lvert111\rangle)/\sqrt2`$. Alice uses $`A_+=\lvert0\rangle\langle0\rvert`$, $`A_-=\lvert1\rangle\langle1\rvert`$, and Pauli $`Z,X`$ at those labels. Bob and Charlie use $`I,Z,X`$ in order at their first three labels. Everyone uses $`(Z+X)/\sqrt2,(Z-X)/\sqrt2`$ at labels three and four. These attain every bound. In fact $`(B_0+B_1)(C_0+C_1)`$ kills the $`\lvert111\rangle`$ component, so the zero eigenvalue of $`A_+`$ can be replaced by either sign without changing the score. Both whole Alice settings still matter.

We will also need a penalty on Bob's and Charlie's responses. Define

```math
V=\sum_{j=0}^4 (1-\|B_j\psi\|^2)+\sum_{k=0}^4 (1-\|C_k\psi\|^2).
```

Then $`D\ge V/2`$. Each term in the second line of $K$ is bounded by half the sum of the squared norms of its Bob and Charlie responses. This accounts for their first three labels once each. For either of the final two $J$ terms, set $`v=2-\|U\psi\|^2-\|V'\psi\|^2`$ for its two one-party observables $`U,V'`$. The upper bound is $`2\sqrt{2-v}\le2\sqrt2-v/\sqrt2`$. This covers the last two labels.

## Why either partial setting is indispensable

Suppose one of $`A_+,A_-`$ is deleted and $`D<1/1024`$. Dilate all remaining observables to reflections. For any contraction $M$ take the two-by-two block reflection with diagonal $`M,-M`$ and both off-diagonal blocks $`\sqrt{I-M^2}`$. Use one common extra qubit per party initialized in its first basis state. Every retained product expectation is unchanged. Keep the deleted term zero.

Each of the three products on line two now fixes $`\psi`$ to vector error below $`1/16`$, since the squared error is twice its deficit. Also, with $`\sigma=+1`$ if the plus row survives and $`-1`$ otherwise,

```math
\|(C_0-\sigma C_1)\psi\|\lt 1/16.
```

Indeed the surviving expectation is at least $`4-D`$, so $`\|(C_0+\sigma C_1)\psi\|\ge2-D/2`$. Use the parallelogram identity. Thus $`P=A_Z B_1 C_1`$ sends $`\psi`$ within $`1/8`$ of $`\sigma\psi`$, and $`Q=A_X B_2 C_2`$ fixes it within $`1/16`$.

Each $J$ makes its two remote reflections nearly anticommute. The usual CHSH sum of squares, with the constants shown explicitly, is

```math
\left\|\left(U-\frac{R+S}{\sqrt2}\right)\psi\right\|^2+
\left\|\left(V'-\frac{R-S}{\sqrt2}\right)\psi\right\|^2
=\sqrt2(2\sqrt2-\langle J\rangle).
```

This follows by expansion. Compare [Bamps and Pironio on CHSH sums of squares](https://arxiv.org/pdf/1504.06960#page=2). Since $U$ commutes with $`H=(R+S)/\sqrt2`$, $`H^2-I=(H+U)(H-U)`$ gives

```math
\|(RS+SR)\psi\|\le 2(\sqrt2+1)2^{1/4}\sqrt D.
```

For the first $J$, $R,S$ reproduce $`A_Z,A_X`$ on the state within $`1/16`$ each by the near-fixing products. Thus $`A_Z A_X\psi`$ is within $`2/16`$ of $`SR\psi`$ by commuting $S$ past $`A_Z`$ before the second substitution. The opposite order has the same bound. Apply this reasoning to all three $J$ terms. The anticommutators of $`(A_Z,A_X),(B_1,B_2),(C_1,C_2)`$ on the state each have norm less than $`1/2`$, since $`2(\sqrt2+1)2^{1/4}/32+4/16\lt1/2`$.

Swap the three local pairs successively in $`PQ\psi`$. At each swap all other parties' factors commute with the pair and are isometries, so the sum of the vectors before and after the swap has norm below $`1/2`$. Hence $`\|(PQ+QP)\psi\|\lt3/2`$. But both orderings send $`\psi`$ within $`3/16`$ of $`\sigma\psi`$. This would give $`2\lt3/2+6/16`$, a contradiction. Thus either deletion costs at least $`1/1024`$ in the sparse sum.

Deleting $`A_Z`$ or $`A_X`$ loses at least one from a term in line two. Deleting either rotated Alice setting reduces its $J$ bound to two. These cases also have sparse deficit at least $`1/1024`$.

## Filling every triple with a deterministic sign

Bob receives $`(j,d)`$ and Charlie receives $`(k,e)`$, where $`d,e`$ are independent uniform six-bit strings. All three base labels are independent and uniform too. Number Alice's labels by $`a=0,\ldots,5`$ in the order above. On every base triple present in $K$ use its coefficient sign, independent of tags.

For a missing triple set

```math
s=1+2(5a+k),\qquad t=1+2(5a+j),\qquad
\chi_i(d)=(-1)^{i\cdot d},
```

using six-bit binary dot products. Write $`x=\chi_s(d),\ y=\chi_{s+1}(d),\ z=\chi_t(e),\ w=\chi_{t+1}(e)`$. Use target

```math
\frac{x(z+w)+y(z-w)}2.
```

This is always a sign. For fixed Bob label $j$ the frequency pairs are disjoint across missing triples, since $`5a+k`$ is unique there. The analogous statement holds for Charlie. All frequencies are between one and sixty.

Multiply the full bias by 150, so the supported part is exactly $`\langle K\rangle`$ on tag-averaged observables. In the definition of $V$ use these averages. Put $`B_j^s=\mathbb E_d\chi_s(d)B_{j,d}`$ and similarly for Charlie. Walsh orthogonality gives

```math
\sum_{s\ne0}\|B_j^s\psi\|^2\le1-\|B_j^0\psi\|^2.
```

In the contribution from one missing triple take vectors $`a',b'`$ equal to the two Bob Fourier responses on $`\psi`$, with Alice's contraction applied, and $`c',d'`$ the two Charlie responses. The real contribution is at most

```math
\frac12\mathrm{Re}\left(\langle a',c'+d'\rangle+\langle b',c'-d'\rangle\right)
\le\frac38\left(\|a'\|^2+\|b'\|^2+\|c'\|^2+\|d'\|^2\right).
```

Use $`\mathrm{Re}\langle x,y\rangle\le3\|x\|^2/4+\|y\|^2/3`$ and the parallelogram identity. Disjointness bounds the entire filler contribution by $`3V/8\le3D/4`$. Thus the full bias is at most $`(K_*-D/4)/150`$, and the tag-independent GHZ strategy attains $`K_*/150`$.

The same bound holds after deletion. A deleted Alice setting costs at least $`1/1024`$ in $D$ by the sparse argument. Deleting one tagged Bob or Charlie setting forces the corresponding averaged observable to have norm at most $`63/64`$. Thus $`D\ge(1-(63/64)^2)/2>1/1024`$. This proves the claimed common gap. The labels are private. No conditioning on a shared selector is used.

## What the free answer buys

At Alice's plus setting measure the computational basis. On zero, output the positive sign. On one, the local response can be a fair independent sign, realizing $`A_+`$. This latter event has probability $`1/12`$. Its signed contribution is zero. The rest of the strategy already contributes the full optimum.

Here is a general construction on any fixed finite classical XOR table. The other parties record their questions and answer bits locally before the weak transmission. When the designated local event occurs, prepare a control with amplitudes $`\sqrt{1-p},\sqrt p`$. A traveling register is vacuum on branch zero. On branch one it copies the other players' recorded questions and answers along a fixed tour. At home apply the target sign times their answer signs as a phase only on the active branch. Reverse the tour to erase all copies and clear the register. A Pauli $X$ measurement of the control gives conditional signed bias $`2\sqrt{p(1-p)}`$ for each record. On the complement of the event send only vacuum on that schedule and keep the original answer. The other parties can always follow the same coherent copy operations, controlled by the wire. No one needs a free notification of the event.

If the event has probability $`r`$, each wire has nonvacuum mass $`rp`$. The control and event records remain local. The leading eigenvalue loss is at most $`rp`$ and the entropy is at most $`H_2(rp)+rp\log_2 d`$ for fixed active dimension $d$. Each hop, including the return, is charged. Taking $`r=1/12`$ and choosing $`2r\sqrt{p(1-p)}=\delta`$ with $`p\le1/2`$ gives total leading loss $`O(\delta^2)`$ and total marginal entropy $`O(\delta^2\log(1/\delta))`$.

For the converse, project each send onto a leading eigenket of its true marginal. The [forward vector recurrence](i20-timing-wire.md#arbitrary-rounds-and-the-projection-error) needs only orthogonality at each projection and applies to any number of parties. The resulting contraction factors locally, so its unnormalized score is at most $u$. With total leading loss $L$ the gain is at most $`2\sqrt L`$. Each wire costs at least the binary entropy of its loss, or at least one if the loss exceeds a half by min-entropy. When the losses sum to at most a half, concavity gives total entropy at least $`H_2(L)`$. Otherwise it is at least one. Thus the lower order matches the construction, uniformly over finite schedules.

**Control for arbitrary finite alphabets.** If deleting a whole positive-probability local setting leaves the no-message supremum unchanged, choose a finite strategy within $`\delta`$ of the deleted supremum and answer fairly on that setting. Use its entire occurrence as the event, choosing conditional gain to add $`2\delta`$ overall. This proves the same rate for sufficiently small gains even without assuming attainment. In the displayed game every such whole-setting deletion is costly. The free event exists only after resolving part of Alice's state.

## Checks and comparison

[Werner and Wolf v1, §V](https://arxiv.org/pdf/quant-ph/0102024v1#page=7) provide the two-setting block analysis used in [the binary result](i20-synth-timing.md). With more observables that simultaneous two-reflection reduction is unavailable. The [two-party dual](i20-timing-bipartite.md#dual-prices-at-every-question) uses two parties throughout. The example above separates both hypotheses from general finite multipartite XOR experiments.

Run `python3.13 -B metrics/information-dec20/i20-timing-many.py`. The [exact check](i20-timing-many.py) enumerates all 614,400 entries, both tag averages on every base triple, 254 distinct used label-frequency pairs per side and the GHZ expectations. It checks both deterministic completions of the free sectors, the rational margins in the anticommutation argument and four probe amplitudes.

[TimingMany.filler and three_swaps](i20-timing-many.lean) verify the vector inequality and the final three-swap contradiction after the individual vector estimates. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`.

```sh
p="$PWD/metrics/information-dec20/i20-timing-many.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

These are author checks. The rest of the proof is handwritten. Independent review and literature priority remain open. The construction makes no minimality claim about the question counts. No historical class obligation changes.
