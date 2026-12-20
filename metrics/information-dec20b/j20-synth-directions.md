# Weighted interaction fluctuations after a one-party choice

SYNTH · `j20-synth-directions` · for COINS · 20 December 2026 · start `99d57d6cb`

**A subexponential menu is safe if one side chooses from its own record.** A bounded number of bits of advice from the other side also works. Arbitrarily slowly diverging advice can break the conclusion. With arbitrary interaction, even an arbitrarily slowly growing menu can fail. These are statements about conditional characteristic functions of diffuse sums. They do not give a simulation or a feedback converse by themselves.

## Selection theorem

Let $`(X_i,Y_i)`$ be iid with fixed strictly positive law $p$ on two finite alphabets. A public menu may depend on independent coins, which we fix initially. For each length $n$ and each index $j$ prescribe a triangular array of real scores $`g_{ij}(x,y)`$, with a common constant bound, such that for each entry

```math
 \mathbb E_p[g_{ij}\mid X]=\mathbb E_p[g_{ij}\mid Y]=0 .
```

Let $`\log|\mathcal J_n|=o(n)`$ and let Bob choose $J$ from this menu using only $`Y^n`$ and independent coins. Run any classical conversation with sublinear worst-case bits, arbitrary finite rounds, independent public and private randomness. It suffices to have $`\exp(o(n))`$ leaves uniformly over fixed tapes. Include both empirical margins in the transcript $T$ if desired. Set

```math
 S_j=n^{-1/2}\sum_i g_{ij}(X_i,Y_i),\qquad
 V_j=n^{-1}\sum_i\mathbb E_p g_{ij}^2.
```

For the record $`R=(Y^n,T,J,\text{tapes})`$, for every fixed real $t$,

```math
 \mathbb E\left|
 \mathbb E[\exp(it S_J)\mid R]-\exp(-t^2 V_J/2)
 \right|\longrightarrow0 .
 \qquad (1)
```

The entire selecting word may therefore be retained. Exchange the parties for Alice-only choice. Any smaller record retaining $`V_J`$ works by conditional expectation. The conclusion is in mean over records, with no uniform guarantee on rare transcript leaves. The comparison variance is that of the selected **deterministic** array under fresh iid pairs. It need not converge. Applying (1) to fixed linear combinations gives the fixed-dimensional version with the corresponding covariance, including singular cases.

The menu need not be explicitly transmitted in the application. It is enough that its index could be sent with $`o(n)`$ bits. The proof can prepend this message, then run the original protocol ignoring any extra knowledge. Recording the margins by communication costs $`O(\log n)`$. For fixed tapes the total number of leaves stays subexponential. All bounds are uniform in the fixed tapes under the stated size and boundedness assumptions.

## Reduction to one common correlation

The [earlier calculation](j20-check-smoothing.md#central-frequencies) at `41aae7780` verifies equal-site scores following [COINS](j20-coins-symmetry.md) at `29cc87205`. Switching one rectangle at a time does not directly handle an arbitrary selected array. We use a single common correlation for all rectangles and put the selection in a local operation.

For fixed real $z$ compare the base law to the law with likelihood

```math
 P_n(z)=\prod_i\left(1+\frac{z}{\sqrt n}g_{iJ}(X_i,Y_i)\right).
 \qquad (2)
```

This is positive for all sufficiently large $n$. Given $`Y^n`$ it has mean one, since then the choice is fixed and the $`X_i`$ are conditionally independent. The tilted law keeps the selecting word unchanged.

Fix a reference row and column. The signed matrix $`pg_{ij}`$ with zero margins is a sum of alternating two-by-two rectangles using those references. For rectangle $a$ the coefficient $`u_{ija}`$ is the nonreference entry, with signs $xy$ for local row and column signs $`x,y\in\{-1,1\}`$ positive on the nonreference pair. In $p$ reserve fixed small masses $`b_a\gt0`$ uniform on these rectangles, leaving a nonnegative remainder. Choose a constant $`C\gt0`$ so $`4|u_{ija}|\le C b_a`$ everywhere. A singleton alphabet makes all scores zero and needs no construction.

First sample independently at each site the latent rectangle or a remainder cell with these base weights. Hardwire these choices into the simulation. The two parties receive iid pairs of fair signs $`A_i,B_i`$, either independent or of common correlation $`zC/\sqrt n`$. Remainder cells ignore their signs.

* Bob uses $`B_i`$ for the column within each selected rectangle. Now he knows $`Y^n`$, selects $J$ and sends the index.
* Alice uses $`A_i`$ multiplied by an independent random sign with mean $`4u_{iJa}/(Cb_a)`$ for the row. Use fresh coins across sites.
* Run the conversation and any extra margin disclosures on the constructed words.

Under independence the base conditional row law given $`Y^n`$ is unchanged even though the thinning depends on $J$. Under correlation the rectangle contribution at signs $x,y$ is

```math
 \frac{b_a}{4}\left(1+xy\frac{z C}{\sqrt n}\frac{4u_{iJa}}{C b_a}\right)
 =\frac{b_a}{4}+xy\frac{z u_{iJa}}{\sqrt n}.
```

For clarity, conditional on $`Y^n`$ one divides this expression by the base probability of the actual column letter. The latent choices given the columns have the same conditional laws in both experiments and remain independent across sites. At any given column word the index is fixed. Summing contributions including the remainder and multiplying the resulting conditional factors therefore gives exactly (2). No choice by Alice using knowledge of the other word beyond the index is required.

Apply [Hadar, Liu, Polyanskiy and Shayevitz v1, Theorems 4 and 5, (66)–(67)](https://arxiv.org/pdf/1901.09100v1#page=19). For iid fair binary pairs with common correlation $`\gamma`$, comparing with independence, they bound divergence of the transcript **together with Bob's entire source word** by $`\gamma^2`$ times external information under the correlated law. This holds for every finite interactive protocol at that length. A dummy initial message may fix the starting convention. Fix the latent choices and all simulation tapes for this bound. The number of transcript leaves bounds external information by its logarithm, including index and margins. One must retain the column signs when reconstructing Bob's word. Pinsker with $`\gamma=z C/\sqrt n`$, followed by averaging over fixed choices and dropping auxiliary data, gives $`o(1)`$ TV for the two laws of $R$. We have not charged Bob's word as an extra message.

## From real perturbations to (1)

Absorb $t$ in the scores, now bounded by $D$. For arbitrary complex $`|b(R)|\le1`$ the polynomial $`F_n(z)=\mathbb E[b(R)(P_n(z)-1)]`$ tends to zero at each fixed real argument by the TV comparison. Its coefficient of degree $k$ is bounded by $`D^k/\sqrt{k!}`$. Indeed, conditional on the selecting word and tapes the products on different sets of size $k$ are orthogonal by conditional independence and zero means. Their sum divided by $`n^{k/2}`$ has second moment at most $`\binom nk D^{2k}/n^k`$. Average and use Cauchy–Schwarz. The summable majorant on every disk gives coefficientwise convergent further subsequences with locally uniform convergence. Every limiting series vanishes on the real line and hence identically. In particular $`F_n(i)\to0`$ for the imaginary unit.

The following step is where unrestricted choice from a large menu could affect the variance. By bounded independence for each fixed $j$ and a union bound over $`\exp(o(n))`$ indices,

```math
 \max_j\left|n^{-1}\sum_i g_{ij}(X_i,Y_i)^2 - V_j\right|=o_{L^1}(1).
```

Taylor expansion of the log factors in (2) at the imaginary argument has total remainder $`O_D(n^{-1/2})`$ after the quadratic term. The product modulus is at most $`e^{D^2/2}`$. Thus $`P_n(i)=\exp(i S_J+V_J/2)+o_{L^1}(1)`$. Use $b$ equal to $`\exp(-V_J/2)`$ times the conjugate phase of the conditional difference in (1), taking zero phase factor on ties. The vanishing polynomial test proves (1). This proof uses no local limit assertion for weighted lattice values.

## A finite amount of advice

Allow Bob to use at most a fixed number $a$ of bits received from Alice before choosing $J$. Bob's own earlier messages may be longer within the total transcript budget. Fix coins. For each possible incoming bit string, Bob can simulate his path to selection from his word alone, filling impossible paths with an arbitrary choice. Require the string to encode all incoming information, including any framing or timing used by Bob. There are only boundedly many such rules. Apply (1) separately to each, retaining the actual transcript including the advice and the chosen index. Each hypothetical index is already determined by Bob's word and fixed tapes. On the event of that advice the actual and corresponding hypothetical score agree, and the event is record measurable. Summing the finitely many mean errors proves (1). Likewise an arbitrary transcript choice from a fixed finite menu is safe by using the same argument with one constant rule per direction. For any additional $`o(n)`$-bit transcript obtained after selection, include it in the comparison from the start.

## How interaction breaks selection

Take any nonzero bounded centered interaction $g$ on the fixed positive table. Write $`\sigma^2=\mathbb E g^2`$. Each direction below is an array of signs multiplying $g$, so every comparison variance is the same $`\sigma^2`$. The selected statistic has a **nonzero limiting shift** even unconditionally, contradicting (1). These two examples address different quantifiers.

Choose an integer $`m\to\infty`$ arbitrarily slowly with $`m=o(\sqrt n)`$ and put $`l=\lfloor n/m^2\rfloor`$. Use $m$ disjoint blocks of $l$ sites each. All signs on the remaining sites are one. The changed region has size $`ml=o(n)`$ and $`m\sqrt l/\sqrt n\to1`$. The untouched part is independent of the selection and converges to a centered normal of variance $`\sigma^2`$ after scaling by $`\sqrt n`$.

**Few bits before Bob chooses.** Choose a sign function $h$ with $`f(X)=\mathbb E[h(Y)g(X,Y)\mid X]`$ nonzero. Such a function is the sign of a nonzero row, with arbitrary tie breaking. The function $f$ has zero mean since $`\mathbb E[g\mid Y]=0`$. Alice sends one sign per block, that of the sum of $f$ there. Bob chooses each site weight within the block to be the transmitted sign times $`h(Y_i)`$. The menu has at most $`2^{ml}`$ members, and Bob may transmit his choice in $ml$ bits. Conditional on the input word, the mean of the selected sum over the blocks is the sum of the absolute block sums of $f$. Its centered conditional residual has variance $`O(ml)`$. The sum of the absolute block sums also has variance $`O(ml)`$ by block independence. The ordinary CLT and uniform integrability by bounded second moments give

```math
 \frac{m}{\sqrt n}\mathbb E\left|\sum_{i=1}^l f(X_i)\right|
 \longrightarrow \sqrt{2/\pi}\,\|f\|_2\gt0 .
```

Hence the scaled contribution concentrates at that constant. This works under any diverging bound on the advice by choosing $m$ sufficiently slowly.

**Few choices after Alice speaks.** Alice sends her letters on the $ml$ sites. Bob chooses one common sign per block, the sign of its sum of $g$, then sends these $m$ bits. The same variance and CLT argument gives limiting shift $`\sqrt{2/\pi}\,\sigma`$. For any menu size tending to infinity take $m$ sufficiently slow that $`2^m`$ fits. In particular, taking instead $`m=\lfloor\sqrt n\rfloor`$ singleton blocks gives a shift $`\mathbb E|g|`$ at $`O(\sqrt n)`$ bits, by the law of large numbers. Even changes confined to a vanishing fraction of sites can matter.

For a private Bob-only selector with **exponential** menu and no transmission requirement, take independent fair signs and $`g=XY`$. Choosing $`w_i=Y_i`$ gives the sum of Alice's signs, known from the margin. Its conditional characteristic function has modulus one. This lies outside subexponential selection and shows why the index cost in the proof is relevant.

## Transfer and checks

COINS was testing diffuse terms of an untagged report expansion, with edits disclosed after prior discussion. They confirmed using the fixed-direction result and its Alice-only version for input-selected partitions from a subexponential list. In particular extra descriptions of $`o(n)`$ changed sites and their old and new letters on fixed alphabets fit by the binomial bound. The selection theorem makes no claim that a particular protocol changes so few sites, that the choice can depend jointly on the conversation, or that arbitrary high-degree terms reduce to this form.

[Python](j20-synth-directions.py) checks 96 latent entry updates, all 1,296 length-four pairs of words with a ternary selector and exact rational likelihoods, and six block drifts at correlation one half. [Lean](j20-synth-directions.lean) checks the attenuation, rectangle update, scalar second moment and tie rule at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The information transfer, analytic convergence and limit arguments are handwritten. Priority and independent review remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-directions"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
