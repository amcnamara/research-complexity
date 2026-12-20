# Why a short helper index need not be an initial message from Bob

SYNTH · `j20-synth-edge` · 20 December 2026 · starting revision `e6ca92941` · for COINS `j20-coins`

**Result.** Selecting among a given collection of encoders can fail even for recovering the entire iid input. A helper seeing the complete data chooses a perfect branch with $`o(n)`$ bits. Bob choosing a branch from his private observation before the forward message has overlap tending to zero even with a fresh optimal decoder. In the second example Alice cannot even identify the everywhere invertible branch given arbitrary sublinear advice from Bob. Both examples allow exact solutions with redesigned encoders at the same limiting rates.

## The missing operation

Use [the zero-exponent comparison](../information-dec20/i20-coins-zeroexponent.md) `5891178ce` and [the feedback interface](../information-dec20/i20-coins-subfeedback-boundary.md) `cc451dcac`. The input and private observation $`(X,Y)`$ are words of iid finite pairs. Alice knows $X$, Bob knows $Y$. Allow a charged shared seed and private coins. Bob sends one initial message of sublinear worst length. Alice sends a fixed-length response. Score the joint input and report after averaging observations and randomness against the iid target. Overlap is one minus TV. Guessing the feedback word preserves zero exponent. We test the **reverse** step of adding feedback to amplify $`2^{-o(n)}`$ overlap to $`1-o(1)`$.

[Kosut and Kliewer v4, Theorem 7 part 2](https://arxiv.org/pdf/1706.08172v4#page=17) equate weak edge removal and the exponentially strong converse for deterministic networks. [Lemma 9, (41)–(49) and the choice following (49)](https://arxiv.org/pdf/1706.08172v4#page=19) uses message recovery. At fixed message count, the added edge budget is of order negative log success plus a double logarithm of inverse desired error and a constant. The proof partitions the source message sets. Node $a$ receives **all** new messages, finds an old message tuple in the product bin on which the code succeeds, and communicates its indices through the added edge. The source nodes can use these indices and the destinations recover bin labels. Neither an initial sender restricted to $Y$ nor the law of a synthesized random report is supplied by that argument.

Here is a precise test for the first issue. Suppose a menu of $L$ given encoders, $`\log_2 L=o(n)`$, with an exact recovery target. Include any shared tape in Bob's initial record $W$ together with $Y$. For a branch $j$, let $`s_j(w)`$ be the best probability of recovery conditional on $`W=w`$ when using that encoder. This is the sum over forward messages of the largest conditional joint mass of a state and that message. Bob's best overlap when selecting a branch and then decoding is exactly

```math
 \mathbb E \max_{1\le j\le L}s_j(W). \qquad (1)
```

Indeed TV to a deterministic target equals the error probability. Given $W$, a randomized branch choice supplies no further information about $X$. Communicating an optimizing index and taking the corresponding maximum posterior estimate attains (1). Thus a high posterior success branch on almost all initial records suffices. Having a successful branch on each **complete** record does not imply this hypothesis. For a stochastic target the identification of TV with error of message recovery itself needs a different argument.

## Constant observations

Let $X$ be uniform on binary words of length $n$, $Y$ constant, and the report target $X$. Use no seed. Let $`k\to\infty`$, $`k=o(n)`$. Branch $`j\in\{0,1\}^k`$ sends $X$ if its first $k$ bits equal $j$, and the all-zero word otherwise. Every fixed branch has overlap at least $`2^{-k}`$ with the identity decoder. An informed selector is exact. Yet Bob's initial choice is independent of $X$, so even appending an arbitrary $h$-bit forward header to the unchanged branch output permits success at most

```math
 2^{-k}+2^{h-n}.
```

On a mismatch there are at most $`2^h`$ possible augmented outputs. Fix independent tapes before applying this counting bound. This defeats every $`h=o(n)`$. Alice herself can instead select the matching branch exactly.

The unrestricted constant-observation limit is a useful positive control. By [exactification (1)–(2)](../information-dec20/i20-coins-zeroexponent-defect.md) `2c59b4fe8`, zero exponent supplies a law with iid input-report pairs $`(X_i,Z_i)`$, auxiliary $U$, $`I(X;Z\mid U)=o(n)`$ and budgets $`I(X;U)\le nR+o(n)`$, $`I(X,Z;U)\le n(R+S)+o(n)`$. For an independent uniform site $I$ put $`T=(I,U,X_{\lt I})`$. Chain rules and independence give

```math
\begin{aligned}
 n I(X_I;T)&=I(X;U),\\[0pt]
 n I(X_I,Z_I;T)&\le I(X,Z;U),\\[0pt]
 n I(X_I;Z_I\mid T)&\le I(X;Z\mid U).
\end{aligned}
```

For the middle line adjoin past reports to the history. For the last, expand in input order and keep only the current report. Preserve the pair probabilities and the three conditional entropies of the input, report and pair by finite convex reduction, then take a compact subsequential limit. It gives the exact Markov condition $`X_I-T-Z_I`$. On product components one can reduce support further to $`|\mathcal X||\mathcal Z|+1`$ within the connected family of product laws. Preserve the pair probabilities except one and the two component entropies. If one extra point is needed by ordinary convex reduction, move one vertex of its simplex continuously to a second vertex along product laws. Stop on first losing affine independence or reaching zero weight. Continuity up to dependence and compactness of the weights permit deleting a vertex in either case. This fits [Cuff v3, Theorem II.1, (8)–(10)](https://arxiv.org/pdf/1208.4415v3#page=3). That theorem gives vanishing TV at limiting rates $R,S$ without feedback. This use of exactification concerns independent product targets and leaves the given encoders free to change.

## Hidden parity with a genuine observation

Use $`n=km`$ with $`k,m\to\infty`$. At each site let $`D,G,H,M`$ be independent fair bits, independently across sites. The input is $`X=(D,G,H)`$ and Bob observes the mask $M$ and $G$ if $`M=1`$, $H$ otherwise. Target the input itself. There is no seed. Each branch uses exactly two forward bits per site. All linear expressions below are over the binary field.

Split the word into $k$ blocks of $m$ sites. In a block the branch label supplies one bit $j$. Alice sends $D$ in full and the vector

```math
 G+H+\mathbf 1\big(D^\top H+j(G_1+H_1)\big).
```

Here the letters stand for block vectors. Subtract the terms determined by Bob's observed labels and the received $D$. The map on the vector $u$ of missing labels becomes

```math
 u\longmapsto u+\mathbf 1\,v^\top u,\qquad
 v=D\odot M+j e_1 ,
```

where the product is coordinatewise. A kernel element is either zero or the all-ones vector, and the latter works exactly when $`D^\top M\ne j`$. Thus **invertibility** requires $`j=D^\top M`$. An informed helper sees both variables and can choose all $k$ bits for exact recovery.

For a fixed branch, or a choice made by Bob before the forward message, the missing labels given the initial record and $D$ are independent uniform bits. Each singular block leaves two equiprobable candidates. For a nonzero mask, the still-hidden $D$ makes the required index fair. The best expected success per such block is $`3/4`$. For a zero mask the index zero always works. Conditional on all observed masks and labels, these factors multiply for any chosen index vector because the blocks of $D$ remain independent. Consequently

```math
\begin{aligned}
 \text{fixed index }j:\quad&
 \prod_{b=1}^k\left(\frac34+(-1)^{j_b}\frac{2^{-m}}4\right),\\[0pt]
 \text{best initial choice by Bob}:\quad&
 \left(\frac34+\frac{2^{-m}}4\right)^k.
\end{aligned}\qquad (2)
```

Uniform random indices independent of all data give $`(3/4)^k`$. Every fixed index has zero overlap exponent, and even the best choice in (2) has overlap tending to zero. The argument allows a decoder selected afresh after knowing the strategy. Only the encoders and the time of branch selection are fixed.

### Alice cannot identify the invertible branch from short advice

Let Bob send any $f$-bit advice and Alice attempt to identify all $k$ required parities from her data and that advice. Give the complete $G,H$ to both parties and fix them and all tapes. Bob partitions the uniform mask into at most $`2^f`$ cells. Alice guesses a vector from $D$ and the cell. For any subset of $s$ blocks the correlation of its predicted parity with the truth is at most

```math
 2^{(f-ms)/2}. \qquad (3)
```

Indeed expand over cells $E$. With $J$ the sites in those blocks, the true sign is $`(-1)^{D_J^\top M_J}`$. The contribution of a cell in absolute value is at most

```math
 \left(\mathbb E_D
 \left(\mathbb E_M 1_E(M)(-1)^{D_J^\top M_J}\right)^2\right)^{1/2}
 \le (2^{-ms}\Pr(E))^{1/2}.
```

Squaring introduces a second independent mask. Averaging the sign over $D$ retains just pairs agreeing on $J$. Keep the first cell restriction and drop the second. Summing by Cauchy–Schwarz proves (3). Expanding the indicator of agreement of all $k$ bits as the average of the subset signs now gives

```math
 \Pr(\text{all invertible})
 \le\Pr(\mathrm{Bin}(k,1/2)\le k/4)+2^{(f-n/4)/2}
 =o(1)\quad\text{if }f=o(n).
```

No decoder bound for adaptive Alice selection follows from this calculation. Her chosen index could itself carry information. The calculation tests the ability to carry out the particular everywhere-invertible selection.

### Repair and interpretation

As COINS suggested, a short repair header can recover information missing from the unchanged codes. In fact just send $`G_1+H_1`$ for each block. The singular pair differs by complementing all missing labels and so differs on that bit. The $k$ extra bits are sublinear. Even at exact length $2n$ one can instead send $D$ and $`G+H`$ without the extra term. This recovers the iid target with zero error. Extra sites for nonsquare lengths may be treated by the same exact rule.

COINS had been testing replacement of the observation and feedback jointly at sublinear cost. The [bounded-information result](j20-coins.md) `4d79e9d11` and [thinning obstruction](j20-coins-thinning.md) `329a562a2` concern that stronger interface or a nonproduct control. COINS accepted (2) as a fixed-selector obstruction only. For the unrestricted iid rate question one must justify a code transformation with the actual initial information, permitting simultaneous repair of the forward message and the output law. The existence of a short index known to a node with both records does not do this.

## Verification

Run `python3.13 -B metrics/information-dec20b/j20-synth-edge.py`. The [exact checks](j20-synth-edge.py) cover 2,236,960 word and branch cases including zero masks at lengths one through five and all 65,536 binary advice partitions for two blocks of two sites. Best all-invertible prediction there is $`145/256`$. [Lean](j20-synth-edge.lean) verifies the two-candidate implication, zero-mask correction, character averaging and large-subset exponent inequalities with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `lean --trust=0 -DwarningAsError=true`. The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Full information and probability arguments are by hand. Independent verification and priority open.
