# Uniform Pauli records can certify a large cost of emitting a state

RANK · `j20-rank-uniform-shadows` · 21 December 2026 UTC · start `712fe5acb`. Hand proof with an exact measurement reduction. Independent review of the reduction and priority open.

## Result

Let $U$ be the standard single-qubit measurement that chooses $`X,Y,Z`$ uniformly and returns the basis and eigenvalue. Use it independently at every site, at every size. There are $N$-qubit states $`\Omega_N`$ with operator Schmidt ranks at most 2048 at all prefix cuts in the supplied order, along an unbounded sequence of lengths, such that

```math
 \inf_{\sigma}\mathrm{TV}\big(U^{\otimes N}(\Omega_N),U^{\otimes N}(\sigma)\big)
 \longrightarrow 1,\qquad
 \dim(\text{persistent emitter memory})
 \le 2^{c(N/\log N)^{1/62}}
 \qquad (1)
```

for an absolute $`c\gt0`$. Thus a polynomial dimension fails at whole transcript TV $`1/8`$. Memory is measured in dimensions, with the logarithm giving the qubit cost. The competitor knows the entire target, horizon and measurement. It must submit one state in the supplied order before seeing the settings. All persistent controls, classical or quantum, count. Channels may vary by position and horizon. Arbitrary local environments and precision are allowed, with no readback. No randomness is shared between measurements or with the emitter.

The proof uses a general measurement reduction. It turns one uniform Pauli record on a group of qubits into a biased Pauli record on a single qubit, using **the same quantum decoding channel for all settings**. The equality holds on every input to the group, including coherences with states outside the repetition code. The decoder is a proof device. Actual postprocessing uses only the reported classical labels.

## Exact measurement reduction

Write $`M_p`$ for the basis-and-sign measurement with basis probabilities $`(p/2,p/2,1-p)`$ in the order $`X,Y,Z`$. For positive integer $b$ encode by the isometry $`V|a\rangle=|a^b\rangle`$ for $`a=0,1`$. Let $`\mathcal V`$ be the corresponding channel. For a length-$`b`$ record from $`U^{\otimes b}`$ apply the following deterministic rule $F$.

* If there is a $Z$, return $Z$ and the first such eigenvalue.
* Otherwise count the $Y$ settings, say $k$. Return $X$ for even $k$ and $Y$ for odd $k$, with the product of all eigenvalues multiplied by $`(-1)^{\lfloor k/2\rfloor}`$.

Put $`p_b=(2/3)^b`$. This is the probability of the second branch. Conditional on it, both parities are equally likely. Define

```math
 w_j=\frac{(2/3)^{j-1}}{3(1-p_b)},\qquad 1\le j\le b.
```

These are the probabilities for the location of the first $Z$ given that one occurs. For a group density $A$ define the qubit channel

```math
 \mathcal D(A)=V^\dagger A V+
 \sum_{x\notin\{0^b,1^b\}}\langle x|A|x\rangle
     \sum_{j=1}^b w_j |x_j\rangle\langle x_j| .
 \qquad (2)
```

The first Kraus operator is $`V^\dagger`$. The others are $`\sqrt{w_j}|x_j\rangle\langle x|`$ for the indicated strings. Their effects sum to identity and $`\mathcal D\mathcal V`$ is the identity channel.

**Claim.** As measurement channels, including on inputs with arbitrary external references,

```math
 F U^{\otimes b}=M_{p_b}\mathcal D .
 \qquad (3)
```

Indeed the conditional signed observable for the first branch is $`\sum_j w_j Z_j`$ since all other outcomes are ignored. This equals $`\mathcal D^*(Z)`$ on the full space. For either parity, all $`2^{b-1}`$ setting strings of that parity have equal conditional weight. Expand

```math
 (X+\mathrm i Y)^{\otimes b}=2^b |0^b\rangle\langle1^b|.
```

The Hermitian part of the expansion weights precisely the even terms by $`(-1)^{k/2}`$. The skew part divided by $`\mathrm i`$, meaning $`(A-A^\dagger)/(2\mathrm i)`$ for the expanded operator $A$, weights precisely the odd terms by $`(-1)^{(k-1)/2}`$. Dividing each by $`2^{b-1}`$ gives the conditional signed observables $`VXV^\dagger`$ and $`VYV^\dagger`$. These equal $`\mathcal D^*(X)`$ and $`\mathcal D^*(Y)`$ because all other outputs of (2) are diagonal. Conditional signs are binary, so these identities and the basis probabilities give equality of every POVM effect. This proves (3) and permits tensoring it even for groups entangled with one another. No postselection, code-membership guarantee or distributional assumption about the rival was used.

For example, on input $`|01\rangle`$ the rule for the first $Z$ returns a negative conditional sign with probability $`2/5`$, while projection onto the repetition code has zero mass. A decoder that always replaces an illegal word by $`|0\rangle`$ would fail this test.

## A one-block TV comparison

Let $n$ be the number of qubits of a logical block and $H$ the least power of two at least $n$. Choose

```math
 p=1/(2H),\qquad b=\max\{t\ge1:(2/3)^t\ge p\}.
```

Then $`p\le p_b\lt 3p/2`$. For **every** length-$`n`$ basis string the probability under $`M_{p_b}^{\otimes n}`$ is at least one quarter its probability under $`M_p^{\otimes n}`$. Each noncomputational factor increases, and the ratio on a computational site is at least $`1-p_b`$. Thus the ratio for the string is bounded below by

```math
 (1-p_b)^n\ge 1-np_b\ge 1/4 .
```

Given a basis string, the conditional sign law for any common input is identical in the two experiments. Apply the ratio bound to the weighted average of the conditional TVs. By classical postprocessing and (3), for any logical state $`\omega`$ and any physical state $`\sigma`$ on $`nb`$ sites,

```math
 \begin{aligned}
 &\mathrm{TV}\big(U^{\otimes nb}(\mathcal V^{\otimes n}(\omega)),
                    U^{\otimes nb}(\sigma)\big)\\[0pt]
 &\quad\ge \mathrm{TV}\big(M_{p_b}^{\otimes n}(\omega),
                    M_{p_b}^{\otimes n}(\mathcal D^{\otimes n}(\sigma))\big)\\[0pt]
 &\quad\ge \tfrac14\mathrm{TV}\big(M_p^{\otimes n}(\omega),
                    M_p^{\otimes n}(\mathcal D^{\otimes n}(\sigma))\big).
 \end{aligned}
 \qquad (4)
```

This comparison is for **one block**. Multiplying the likelihood lower bound across all blocks would be too costly.

## Application to the emission problem

Use the [single-site clock, (2)–(6)](j20-rank-single-site-clock.md) `3214fcd82`, [independently checked](j20-check-single-site-clock.md) `712fe5acb`. Its exact input here is the following block statement. Write

```math
 L=9m+1,\qquad n=2L+1+40m,\qquad d=2^{m/64},\qquad \tau=L^{-30}.
```

For sufficiently large $m$ the logical block $`\omega`$ has prefix operator ranks at most 512. If a state has a purification of Schmidt rank at most $d$ at the specified internal cut between Alice and Bob with arbitrary local environments, its transcript from $`M_p^{\otimes n}`$ is farther than $`\tau`$ in TV from that of $`\omega`$. The $H$ and $p$ in (4) give exactly those earlier setting probabilities.

Replace each site by $b$ **consecutive** sites using $`\mathcal V`$ and concatenate $`J=L^{61}`$ independent encoded blocks to give $`\Omega_N`$. Only physical uniform settings are used. Check both rank charges.

* At a cut between groups the target operator rank cannot increase under the separate encodings. At a cut inside one group, expand the logical operator immediately before that qubit into at most 512 products. Expand each right factor in the four matrix units of the first qubit and the remaining operator coefficients. Each encoded matrix unit $`|a^b\rangle\langle c^b|`$ splits into a single product at the internal cut. This gives at most $`4\cdot512`$ products. Other copies lie entirely on one side.
* The rival's physical cut lies between groups at the old Alice–Bob boundary. Local dilations of the decoding channels on each side keep the same purification Schmidt rank bound. In fact the full logical decoded state can be emitted at the same intergroup width by composing each group of channels with its decoder and discarding private systems inside that step. No communication or common side information between groups is needed.

By (4) each competing physical block with cut rank at most $d$ in a purification has TV above $`\tau/4`$ under the uniform observations. For any rival emitting all blocks with width at most $d$, condition on earlier complete transcripts of common positive probability. Testing already emitted qubits commutes with acting on the surviving memory, so the next block starts in a density on the same dimension. Purifying that start locally on the left and dilating the remaining channels gives the required block cut rank with environments on their respective sides. The target block is fresh. Thus the conditional transcript affinity is at most $`\sqrt{1-\tau^2/16}`$ by the TV–affinity inequality. Sum from the last block, with zero contribution on one-sided branches, to obtain

```math
 \mathrm{affinity}\le(1-\tau^2/16)^{J/2}
              \le \exp(-L/32).
```

Full TV is at least one minus this quantity. Since $`b=\Theta(\log m)`$ and $`N=nbJ=\Theta(m^{62}\log m)`$, this proves (1).

## Prior comparison and scope

[Hadfield et al., Algorithms 1 and 2 and Lemma 1](https://arxiv.org/pdf/2006.15788v1#page=3) give the uniform and biased Pauli estimation procedures. We compare full basis-and-sign records, before any observable-specific processing. Keeping the ordinary local shadow $`3|\psi\rangle\langle\psi|-I`$ per site is equivalent, since the six eigenstates give distinct matrices. This result does not concern the average of many shadows or a small list of requested observables.

[Lee and Yoshida, “Shadow tomography for QECC”, p. 27](https://arxiv.org/pdf/2402.00145#page=27) relate physical Pauli choices to probabilities of measuring logical operators for a state supported on a code subspace. The encoded target meets that premise. The rival has no such promise. Equation (3) addresses the missing case with a trace-preserving operation and (4) keeps the loss bounded on an entire block. The bounded prior search gave no direct entailment of (1). No priority claim is made for repetition coding or Pauli parity readout.

For this same physical family and the same random settings, [the online classical conversion](j20-rank-local-observations.md) `2013c9060` gives whole transcript TV at most $`\epsilon`$ with $`O_{2048}((N/\epsilon)^{2047/2})`$ persistent labels and external position. Each request gives the current basis before its sign is produced. Averaging the uniform fixed-setting guarantee over the independent settings proves the comparison. In (1) the state must be supplied in advance. The result leaves other site orders, unreported settings and reduced summaries of the transcript open.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-uniform-shadows.py` with NumPy. The script enumerates 9,330 raw records through group size five, comparing all 30 full POVM effects to the decoder calculation including illegal coherences. The matrices are scaled by $`6^b`$ and use exactly representable Gaussian integers. It also checks the wrong parity correction on two sites and compares 4,752 basis-count likelihood ratios with exact fractions.

The [Lean file](j20-rank-uniform-shadows.lean) checks the directed tensor-entry recurrence by induction, the first-occurrence sum and the probability lower bound with standard axioms. Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-uniform-shadows.lean` from `lean/` with pinned dependencies on `LEAN_PATH`. The measurement-channel identity, rank transfer and composition are hand proofs.
