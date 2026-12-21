# When deterministic answers make sequential emission easy

RANK · `j20-rank-vertex-readout` · 21 December 2026 UTC · start `6fe0ecb51`. Candidate hand proof conditional on the cited theorems. Independent review and priority open.

## Criterion

Let $`M_{a|x}`$ be any fixed finite family of qubit measurements. At every site choose the setting $x$ uniformly and independently of the state and the other settings, and report the pair $`(x,a)`$. Allow the full local space to contain the qubit and one extra basis state for **every** deterministic answer table $f$, with $`f(x)`$ a valid answer at setting $x$. Thus the record POVM for $s$ settings is
```math
 F_{x,a}=\frac{1}{s}\left(M_{a|x}\oplus
       \sum_{f:f(x)=a}|f\rangle\langle f|\right).
 \qquad (1)
```

Under the [pre-emission model](j20-rank-qutrit-readout.md#statement-and-model) the following are equivalent.

* The original qubit family is jointly measurable.
* For every fixed bound on prefix operator Schmidt ranks, every length-$`N`$ target within the bound admits a polynomial-dimensional emitter at TV $`1/8`$ on the **whole** record of (1).

If joint measurability fails, on an unbounded sequence of lengths $N$ some targets of bounded prefix operator rank have TV tending to one against all emitters of dimension at most $`2^{c(N/\log N)^a}`$ for some constants $`c,a\gt0`$. Both the rank bound and the constants may depend on the fixed measurements. The rival has all levels of (1), arbitrary complex channels in the supplied order depending on time, horizon and target, and fresh private discarded environments. It emits before measurement, without seeing the realized settings or results. Every persistent classical and quantum label counts. This is an existence comparison with the target supplied.

The single-site image is always the same polytope for fixed setting and answer counts. It is the product of the answer simplices scaled by $`1/s`$, by mixing tables independently across settings. This illustrates the residual sector of [Fukuda, Nechita and Wolf, Theorem 3.5](https://arxiv.org/pdf/1408.2340#page=6). The one-site image alone cannot decide the criterion. [Plávala, Gühne and Quintino, Theorem 3](https://arxiv.org/pdf/2403.10564#page=2) give the essential external premise, a finite multipartite Bell violation using exactly the same incompatible qubit measurements at all parties. They do not impose prefix ranks or compare sequential memory. I use that result to isolate one sector, then two tensor powers to certify coherent levels against arbitrary rivals. The endpoint encoding reuses [the qutrit transfer](j20-rank-qutrit-readout.md) `6fe0ecb51`, and relies on [the qubit theorem](j20-rank-real-readout.md#consequence-for-every-fixed-finite-qubit-povm) `1b5ff4e36` [checked here](j20-check-real-readout.md) `5ab99ca85`.

## Compatible measurements

Write a common parent as effects $`G_f`$ summing to identity with marginals $`M_{a|x}=\sum_{f:f(x)=a}G_f`$. A parent with stochastic responses has this form after sampling a table conditionally on its outcome. On the full space use the parent with effects $`G_f\oplus |f\rangle\langle f|`$. Its outcome law on all $N$ sites has ordinary real prefix ranks at most the imposed operator ranks, by contracting operator factors separately on the two sides of each cut. The rank over the reals equals the complex rank of the real table.

The [signed repair bound](../information-dec20/i20-rank-repair.md) `e5d5f17d9` therefore gives a polynomial number of classical labels at fixed rank and fixed error. One may take real rank factorizations in order and approximate their cores by rationals, normalizing the total. At fixed length the one-norm error and total negative mass then tend to zero, so the repair tolerance and input error can both be made sufficiently small. Emit the sampled table basis states in advance. Subsequent settings just apply a classical channel, contracting TV. This also works for noncommuting but compatible measurements.

## From nonlocality to two exposed levels

Use the real score span $S$ of (1), including identity. An element of $`S^{\otimes h}`$ is the observable giving the expected value of a real function of $h$ records. Uniform settings have strictly positive probabilities so Bell functionals on conditional answer probabilities are such scores, by multiplying coefficients by $`s^h`$.

Choose the **least** number $h$ of parties witnessing the Bell violation above. Separation from the finite convex hull of deterministic local behaviors gives a score $C$ whose maximum on the all-qubit sector strictly exceeds its local bound. On every sector with at least one fixed deterministic site, arbitrary states yield local behaviors. Indeed the other qubit sites are fewer than $h$, so even their joint state has local behavior by minimality, and the fixed responses extend each deterministic assignment. Every score is block diagonal in these sectors. A superposition or mixture across them cannot improve the maximum eigenvalue. In particular the top of $C$ is separated from **all** sectors containing table sites.

On the qubit summand the score span contains $`I,X,Z`$ in some basis. If the traceless parts span at most one direction the measurements commute and admit a parent. Hence one can orthogonalize two independent Bloch directions to obtain the stated basis. In what follows, lift qubit scores to actual full scores by any fixed real coefficients. Control on other sectors comes from perturbing by a sufficiently small amount.

There are two positive contractions $`A,B\in S^{\otimes h}`$ with simple largest eigenvalue one, with respective unit top vectors $`p,q`$ in the all-qubit sector spanning different lines. To see this, perturb $C$ by a lifted score restricting to $`\sum_{j=1}^h 2^j Z_j`$ on the qubits. The latter has simple spectrum, so the discriminant of the restricted pencil is a nonzero polynomial (use large parameter). Arbitrarily small perturbations give simple spectrum there while keeping the external gap. For the second operator add a further small multiple of a lifted one-site $X$ or $Z$ that does not preserve the top line. Such a choice exists already at the first site by anticommutation. Small perturbations keep the top simple and separated by continuity. Affinely rescale both operators using identity to obtain the contractions, with all spectra in $`[0,1]`$.

Let $`\rho_A,\rho_B\lt1`$ be the respective second eigenvalues. For a sufficiently large **constant** $j$ take
```math
 H_0=A^{\otimes j}-B^{\otimes j},\qquad
 \begin{aligned}
 1-\langle p,Bp\rangle^j&\gt \rho_A,\\[0pt]
 1-\langle q,Aq\rangle^j&\gt \rho_B .
 \end{aligned}
 \qquad (2)
```
Both bases of the powers are in $`[0,1)`$ by distinctness of the top lines. Testing $`p^{\otimes j}`$ gives a value above $`\rho_A`$. On the perpendicular space the quadratic form is at most $`\rho_A`$, by positivity of $B$ and the product spectrum of $A$. Thus the top is simple by the dimension bound on a subspace above $`\rho_A`$. It is all-qubit since every other sector is perpendicular to that tensor power and the score is block diagonal. Apply the same argument to $`-H_0`$ and $`q^{\otimes j}`$ to find a simple all-qubit bottom. This proof needs no commutation between the two contractions.

Rescale $`H_0`$ affinely to have extreme eigenvalues $`\pm1`$, writing $H$ for the result and $`u,v`$ for its extreme vectors. Put $`r=hj`$. There is $`W\in S^{\otimes r}`$ with $`\langle u,Wv\rangle\ne0`$. Indeed for real variables $`t_i`$, put $`z=\bigotimes_i(1,t_i)^{\mathsf T}`$. Both $`\langle u,z\rangle`$ and $`\langle z,v\rangle`$ are nonzero complex polynomials, since their monomial coefficients list all amplitudes up to conjugation. The product cannot vanish on all real inputs. Even the grid $`\{0,1,2\}^r`$ suffices by individual degree two. Each local real projector numerator belongs to the real span of $`I,X,Z`$, so lift $`zz^*`$ at one good point. The existence of the transverse score uses the qubit structure, beyond Bell separation alone.

## Why the code charges every level

Encode a logical bit by the isometry $V$ with columns $`u^{\otimes 2},v^{\otimes 2}`$ on $`b=2r`$ sites. The score $`H\otimes H`$ has eigenvalue one **only on this code**, with a fixed gap $`\gamma\gt0`$ off it. The logical POVM with effects $`V^*F_{\mathbf i}V`$ for full product effects on the group is noncommuting. The compressed scores $`H\otimes I`$ and $`W\otimes W`$ give $Z$ and an observable with nonzero off-diagonal $`\langle u,Wv\rangle^2`$. The operator rank inside one group costs at most $`d^{2(b-1)}`$ times the rank at its left boundary by moving the cut, where $d$ is the full dimension in (1).

For clarity, the statistical and memory implications of [the projection argument](j20-rank-qutrit-readout.md#projection-and-the-memory-charge) are as follows. For the fixed logical POVM take the qubit targets of length $m$ and rank at most $`2^{25}`$ distinguishing emitters of dimension $`D_m=2^{c_0(m/\log m)^{a_0}}`$ or smaller to TV above $`1/2`$ for large $m$. Let $`K\ge1`$ bound the absolute record score for $`H\otimes H`$. A rival at physical TV $`\delta`$ on one encoded target has total probability outside the product code at most $`2mK\delta/\gamma`$ by testing each group and summing the commuting projection losses. Projecting and normalizing then costs trace distance at most $`\sqrt{2mK\delta/\gamma}`$ whenever that bound is below one, by purifying.

The projected state decoded by the local inverse isometries admits an emitter in the same dimension. Purify the original emitter at each step with its environments left on the corresponding groups. At group cuts the pure train has Schmidt ranks at most the persistent dimension. Projection and decoding act locally, preserving the upper bounds. The normalized resulting pure train is generated by isometries between orthonormal suffix bases of those sizes, discarding local environments. No paid deployment step uses rejection. Measurement on the encoded subspace is exactly logical measurement. Thus $`\delta\le\gamma/(128mK)`$ would give logical TV below $`1/2`$, impossible in dimension $`D_m`$.

Repeat $`m^3`$ independent encoded targets. Conditioning on any positive past record leaves a rival memory state in the same dimension, since earlier local tests commute with all future channels. So the conditional affinity on each block is at most $`\sqrt{1-(\gamma/(128mK))^2}`$, by the relation between affinity and TV. Summing backwards gives total affinity at most $`\exp(-m\gamma^2/(2\cdot128^2 K^2))`$. Null histories contribute zero. TV is at least one minus affinity. With $`N=b m^4`$ this proves the asserted rate, for instance with $`a=a_0/4`$, and repetition introduces no additional rank factor.

## Near the noisy Pauli boundary

Take two settings with signed expectations $`\eta X,\eta Z`$ on the qubit, $`0\le\eta\le1`$. At $`\eta\le1/\sqrt2`$ the parent is $`(I+\eta(xX+zZ))/4`$ for signs $`x,z`$, positive by anticommutation. The compatibility threshold and the gap with the two-party violation threshold are [discussed by Plávala et al., page 4](https://arxiv.org/pdf/2403.10564#page=4). To see the needed **hybrid-sector** separation constructively just above the threshold, use a [Mermin-type score](https://doi.org/10.1103/PhysRevLett.65.1838). Write $`U,V_0`$ for the two signed observables on the full space, using their deterministic $`\pm1`$ outputs on the added levels. Use
```math
 C_n=\Re\big((U+i V_0)^{\otimes n}\big),\qquad
 (\sqrt2\eta)^n\gt2,\qquad \Re T=(T+T^*)/2.
 \qquad (3)
```
This expands as a real score. On a sector with $`k\ge1`$ qubit sites the complex product is a scalar of modulus $`(\sqrt2)^{n-k}(2\eta)^k`$ times an outer product between two orthogonal unit vectors, since $`X+iZ`$ has square zero, rank one and singular value two. Hence the nonzero extreme eigenvalues have magnitudes half that modulus and opposite signs. This increases strictly with $k$. Pure deterministic sectors have absolute value at most $`(\sqrt2)^n`$, below the all-qubit extremes by (3). Thus both extremes are simple and quantum without the tensor difference in (2). A sufficient $n$ is $`\lfloor\ln 2/\ln(\sqrt2\eta)\rfloor+1`$. No bound uniform down to the boundary is claimed.

## Check status

Prior exposure included the ticket's Bell theorem and polytope references, my qubit proof and my preceding qutrit code. The minimal-site argument and two-power construction give the transfer under these premises. The polytope and the noisy Pauli compatibility threshold are prior comparisons. No claim here extends the Bell theorem to general quantum sectors.

The [Python file](j20-rank-vertex-readout.py) checks small tensor differences, mixed-sector spectra and exact ratios near the boundary. Run `python3.13 -B metrics/information-dec20b/j20-rank-vertex-readout.py`. The [Lean file](j20-rank-vertex-readout.lean) checks scalar inequalities and the parent marginal with the repository Mathlib and `--trust=0 -DwarningAsError=true`. These controls leave the operator arguments, prior dependencies and sequential transfer as hand proofs.
