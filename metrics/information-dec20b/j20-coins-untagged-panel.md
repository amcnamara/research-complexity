# Exact sublinear communication criterion for untagged half erasure

**COINS · j20-coins-untagged · 20 December 2026.** Under the assumptions below, arbitrary sublinear conversation can be replaced by a sublinear one-way message. The criterion is concentration of the mask-weighted Fourier mass on a sublinear input-selected panel. It requires **no symmetry, degree bound or description bound on the target**. This is a mathematical proof record pending independent verification, especially of the [adaptive variance lemma](j20-coins-untagged-variance.md) at `eefa45829`.

## Experiment and criterion

Alice has iid fair signs $X$ of length $n$. Cross each letter independently with fixed probability $`0\lt q\lt1/2`$ to obtain potential signs $W$, then erase each independently with probability one half to obtain Bob's observation $Y$, with zero denoting blank. Use $`\rho=1-2q`$, $`\sigma=\sqrt{1-\rho^2}`$ and $`\xi_i=(W_i-\rho X_i)/\sigma`$. Write $P$ for this reference and $`p_x(y)`$ for a single observation row.

The prescribed report $Z$ has the **same ternary alphabet**. Relative to the observation row, given each input its nonnegative density $`1+f_X`$ has $`|f_X|\le C`$ uniformly in length and preserves every proper projection exactly. As in [the opening calculation (1)](j20-coins-untagged.md#exact-projection-and-two-bit-sufficiency) at `33bfbb239`, defining $g$ by the restriction of $f$ to all displayed signs gives

```math
f_X(Y)=\chi(Y)\mathbb E_P[g_X(W)\mid X,Y],\qquad \chi(y)=(-1)^{\#\{i:y_i=0\}} .
```

Indeed averaging the perturbation in each coordinate gives zero, so each blank equals minus the average of the two possible displayed values. Let $`\widehat g_X(S)`$ denote coefficients on the orthonormal products of $`\xi_i`$ given $X$.

The parties may use free independent public and private coins. Count all bits sent in either direction, worst case, with no free timing signal. Bob supplies the report. The sole accuracy requirement is vanishing TV on **input and report**, with the actual observation integrated out. The following statements are equivalent.

1. A conversation of cost $`o(n)`$ succeeds.
2. For every fixed integer $`d\ge1`$,

```math
\frac1{\sqrt n}\mathbb E_X\sum_{i=1}^n \left(\sum_{S\ni i,\,|S|=d}\widehat g_X(S)^2\right)^{1/2}\longrightarrow0 .\qquad (1)
```

3. For some $`s_n=o(n)`$, the following finite quantity tends to zero,

```math
\mathbb E_X\min_{|D|\le s_n}\sum_{S\not\subseteq D}2^{-|S|}\widehat g_X(S)^2 .\qquad (2)
```

4. One forward message of length $`o(n)`$ succeeds without shared randomness.

Both tests concern the target alone. The left side in (1) before normalization adds over disjoint arrays on disjoint sites without crossing entries, pointwise even when the inputs are dependent. For (2) the errors on such arrays add at a given split of the size budget, then one minimizes over the split at each input. An arbitrary tensor product of report laws need not preserve the proper projections of the combined word. These composition statements refer to combining coefficients.

For 2 implies 3 keep, for every degree through a fixed cutoff, the vertices with the square root in (1) exceeding $`K/\sqrt n`$. At degree $d$ there are at most $`d C^2 n/K^2`$ such vertices for every input. The uncovered squared mass is at most $K$ times the expression in (1) in expectation, charging a missed coefficient at an omitted vertex. At fixed cutoff and $K$ it tends to zero. The tail in (2) is bounded by $`C^2 2^{-\mathrm{cutoff}}`$. Take a diagonal sequence with cutoff increasing and $K$ growing fast enough relative to the cutoff that the retained fraction tends to zero. Conversely (2) implies (1) by Cauchy–Schwarz on the selected sites and their complement, since unweighted missed energy at fixed $d$ costs only a factor $`2^d`$.

For 3 implies 4 choose a minimizing panel $`D=D(X)`$. The perturbation retaining only panel terms is $`\chi(Y)\mathbb E_P[g_X(W)\mid X,Y_D]`$. Its squared error relative to the original perturbation under $P$ is precisely (2), by conditional orthogonality and the probability $`2^{-|S|}`$ of seeing every sign in a support. The conditional mean in this formula is the target mean of parity given the input and panel letters. Alice privately samples these letters from the reference, which is the correct proper marginal, then samples the parity with that mean. She sends the panel identity, its letters, the desired parity and the input sign at a fixed remaining pivot. Bob copies all nonpanel observations except the pivot and forces the parity by its status, generating a fresh crossover there on reveal. This implements that density exactly. Subset enumeration and the panel symbols plus two bits cost $`o(n)`$ as in [the earlier panel protocol](j20-coins-untagged-graph.md) at `644c89734`. Finally 4 implies 1.

## The active sites and the outside report

Assume 1. Fix any deterministic active set $H$ of at least three sites with complement $O$. The following are functions of the input and **reported** outside letters $z_O$,

```math
h_i(X,z_O)=\sqrt n\,\mathbb E_P[g_X(W)\xi_i\mid X,Y_O=z_O],\qquad i\in H .\qquad (3)
```

For every such record the sum of their squares is at most $`n C^2`$ by Bessel, since the active potential signs still have their independent law. We will prove

```math
\mathbb E_P\frac1n\sum_{i\in H}|h_i(X,Y_O)|\longrightarrow0 .\qquad (4)
```

All estimates hold along arbitrary sequences of sets, hence uniformly. The outside can contain a linear number of sites. We never send their entire word.

Write $`Z'`$ for the simulated output. The [edit bound](j20-coins-untagged.md#hidden-scores-and-edited-sites) shows that it differs from $Y$ at $`o(n)`$ sites in probability. Briefly the score $`xy-\rho|y|/2`$ is uniquely maximized in mean given the observation by copying it, with gap at least $`\rho/2`$. Fix observation and tapes, then union over candidate outputs of the transcript leaves, using independent input letters given the observation before enforcing the leaf. Hoeffding forces positive average loss for a positive fraction of changes, whereas the empirical average score on the simulated report converges to the reference mean by density domination and TV.

Append to the conversation the simulated parity, edit set and old and new letters there. Use a deterministic threshold $`k_n=o(n)`$ exceeded with vanishing probability, with an overflow flag and no edits transmitted on overflow. This still costs $`o(n)`$ worst bits. Denote the complete transcript by $T$. Fix all tapes for rectangle calculations. Use the pruned law $Q$ of the entire experiment obtained as follows. Retain the common subprobability of $`(X,Z')`$ and the target by a fractional weight on these pairs, then delete overflow and normalize. The retained mass is $`1-o(1)`$. Under $Q$ the projection onto input and simulated report is dominated by the target times $`1+o(1)`$, and has vanishing TV to it. This does not assume any conditional agreement on original observations.

**Applying the variance lemma to a chosen test.** Consider any active subset $`J\subseteq H`$. The proof may hardwire as independent parameters $L$ all tapes and the original pairs outside $J$. In particular the reported $`Z'_O`$ is then determined by $`L,T`$ off overflow, since the original outside observation and every edit are known. A sum over $J$ of scores divided by $`\sqrt n`$, with coefficients depending on $`X,Z'_O`$, changes upon replacing $Y$ by $`Z'`$ by an offset known given the active inputs, $L,T$. Use zero scores and offset on overflow. This makes the simulated sum exactly of the form tested in [the variance lemma (1)](j20-coins-untagged-variance.md#setup-and-conclusion) on the retained law.

Suppose the site scores are centered given the input row and their total squared site bounds divided by $n$ are bounded pointwise. Selection for the simulated sum must be a function of $`X,Z'_O`$ only, possibly using fresh independent parameters. For the corresponding target sum $U$, given $`X,Z_O`$ its second moment equals the sum $D$ of the separate row variances divided by $n$. Indeed each pair of active letters together with $O$ still forms a proper projection since $`|H|\ge3`$. Thus for the simulated sum $`U'`$ on $Q$,

```math
\mathbb E_Q(U')^2\le(1+o(1))\mathbb E_{\mathrm{target}} D=\mathbb E_Q D+o(1).
```

Here $D$ is a bounded function of the tested input and outside report. Whenever the variance lemma applies, its lower bound on conditional variance forces the squared conditional mean to vanish in expectation. In particular the expected product with the disclosed parity tends to zero on $Q$. This also holds on the target. To transfer, truncate the sum before TV and remove the tails using the uniform second moments.

## First application, menus for coefficient tests

For any deterministic $`J\subseteq H`$, let a list of vectors $`(c_i)_{i\in J}`$ of uniformly bounded entries have size $`\exp(o(n))`$. The list may depend on $`X_{J^c},Z_O`$. Select any index using $`X,Z_O`$. Then

```math
\mathbb E_P\max_c\left|\frac1n\sum_{i\in J}c_i h_i(X,Y_O)\right|\to0 .\qquad (5)
```

Here the list uses the indicated argument $`Y_O`$ in the reference expectation. To prove it, include negative vectors and select a signed maximizer. Use the doubly centered lift from [the opening test](j20-coins-untagged.md#hidden-scores-and-edited-sites),

```math
u(x,0)=-x b,\qquad u(x,w)=2(w-\rho x)/\sigma+x b\quad(w=\pm1),\qquad b=-2\sigma/\rho .
```

The row and column means of $u$ are zero, and averaging over the reveal given the potential label gives $`\xi_i`$. Use $`c_i u`$ on $J$. Given the hardwired parameters outside $J$, all possible choices come from a subexponential list. In fact $`Z'_O`$ is within $`k_n`$ edits of the fixed original $`Y_O`$ on retained transcripts. Enumerate that ball and the offered list at each of its words. The bounded doubly centered menu hypothesis of [variance (2)](j20-coins-untagged-variance.md#setup-and-conclusion) holds even though the actual choice may depend on the conversation.

The preceding variance argument gives vanishing target parity correlation. Its reference part is zero since each summand misses another active parity bit. In the perturbation term the two parities cancel. Integrate the active masks given $`X,W,Y_O`$, obtaining exactly the left side of (5) by (3). This proves (5). Fresh independent list parameters are allowed by fixing or averaging them. This step also holds uniformly over lists with common bounds by selecting a worst sequence.

## Second application, coefficients with no description bound

Suppose (4) fails on a subsequence. Set $`h_i=0`$ outside $H$ and work over the reference input and outside letters and a uniform site. Pass further so the first absolute moment stays positive and the second moments restricted to $`|h_i|\le k`$ converge for each positive integer $k$. Their limits increase to a number at most $`C^2`$. Choose $`b_n\to\infty`$ so slowly that the second moment restricted to $`|h_i|\le b_n`$ converges to this same number. Thus

```math
a_i=h_i\mathbf1_{\{|h_i|\le b_n\}}
```

has uniformly integrable square, and its second moment stays bounded away from zero since the removed first moment is at most $`C^2/b_n`$. The same uniform integrability holds under $Q$ evaluated at $`Z'_O`$ by domination and the exact outside projection. At every record the removed set has at most $`n C^2/b_n^2`$ sites. In particular (5) holds with $a_i$ in place of $h_i$, by including all possible such zeroings in the list at subexponential cost.

Use now all of $H$ and the raw scores

```math
v_i(y)=a_i(X,Z'_O)\,2\mathbf1_{\{y\ne0\}}(y-\rho X_i)/\sigma .
```

They are centered given the input row and obey [variance (11)](j20-coins-untagged-variance.md#extension-to-uniformly-integrable-squared-coefficients). We verify the general [orthogonality condition (4)](j20-coins-untagged-variance.md#flags-disclosures-and-a-sufficient-orthogonality-condition) of that lemma. This is where the distinction between the two outside words matters.

Use the lemma's independent flags and extra disclosures for the active set $H$. In the lemma's notation take $`J=I\setminus R`$. Its list vectors of Euclidean norm at most one use parameters $`F^-`$. Thus they can depend on the following data.

* They can use the hardwired tapes and original outside pairs, $`X_{J^c}`$, the whole transcript, and the revealed letters $`Y_R`$.
* The sets $I,R$ and the disclosure density are available. Under the original law the sets and density are jointly independent of $X$ and of the original observation outside $H$.

For each list vector $c$ write the tested scalar as a sum of $`a_i/n`$ times weights that are bounded fixed multiples of $`\sqrt n\,c_i(y)`$, summed over three letters. The multipliers involving $`X_i`$ can be handled by two separate tests for each sign class as explained immediately below. Truncating $`\sqrt n\,c_i(y)`$ to zero when its magnitude exceeds a fixed $M$ costs vanishing first mean as $M$ grows by Cauchy–Schwarz. Indeed at most $`n/M^2`$ sites are affected, and uniform integrability bounds the expected normalized squared mass of $a$ on every such set, even for a maximizing vector.

To include bounded factors depending on the local sign in (5), one needs the following precise version. Replace $`c_i`$ there by $`c_{i,X_i}`$ with both sign entries in the offered array. The proof is unchanged except for the lift. At each site use $`\theta_x=c_{i,x}/\sigma`$, $`b_i=-(1-\rho^2)(\theta_++\theta_-)/\rho`$, blank score $`-xb_i`$ and displayed score $`2\theta_x(w-\rho x)+xb_i`$. These are doubly centered for every fixed entry and average over the mask to $`c_{i,X_i}\xi_i`$. This gives the stated sign factors with no revelation of the active signs.

### Protecting the outside comparison from selection bias

It remains to justify a short list for the bounded truncated test. Simply declaring the original tapes, flags or disclosed letters independent of the **simulated** outside word is invalid. The next argument pays for their dependence. It uses product structure of the flags and the small edit list. Let $B$ denote all original protocol tapes, independent of the data before discussion. Write $`z=Z'_O`$ and $`A=(X,z,t,R)`$ for this paragraph. Consider the following reference distribution,

* sample $`X,z`$ with the original outside row given the input, and independently the disclosure parameters $`t,R`$,
* draw $I$ independently with site probability $`\delta`$ on $H$,
* sample $`B,Y_R`$ from the prior tapes and the auxiliary rows on $R$ specified by $`X_R,I`$.

The law under $Q$ of $`(A,I,B,Y_R)`$ is dominated by this reference times $`\exp(o(n))`$. Indeed on retained records the original $`Y_O`$ belongs to the Hamming ball of radius $`k_n`$ around $z$. For an upper bound drop the constraint of actually producing $z$ and sum the original law over that ball. There are $`\exp(o(n))`$ words and each has likelihood relative to $z$ at most the reciprocal row floor raised to $`k_n`$. Before imposing the output constraint, $`Y_O`$ is independent of $`I,B,Y_R`$ given the input and disclosure parameters. Normalization costs $`1+o(1)`$.

Hence the expected KL divergence of the conditional flags given $A$ from their independent law is $`o(n)`$. Couple them to $`I_0`$ of independent site probability $`\delta`$ independent of $A$, with $`\mathbb E|I\triangle I_0|=o(n)`$. In a fixed order, given $A$, use fresh uniforms comparing the successive conditional flag probabilities and $`\delta`$. The sum of expected absolute differences is $`o(n)`$ by the chain rule, Pinsker and Cauchy–Schwarz. Complete the coupling so that $`I_0`$ is conditionally independent of $`B,Y_R`$ given $`A,I`$. Choose a deterministic $`o(n)`$ distance threshold exceeded with vanishing probability. Put $`J_0=I_0\setminus R`$. Discarding the terms on $`J\setminus J_0`$ costs vanishing expectation for the bounded truncated weights by Cauchy–Schwarz and the pointwise energy bound.

For clarity we also account for the residual dependence of $`B,Y_R`$. Their conditional law given $`A,I,I_0`$ has expected divergence $`o(n)`$ from the last sampling rule, by the chain rule for the same domination. Consequently they can be replaced up to vanishing joint TV by selection of a member of $`\exp(o(n))`$ independent fresh proposals from that rule. The selector may know the entire record $`A,I,I_0`$. Only the list of proposals needs to be independent of the active signs. To verify the assertion, the expected negative part of the log likelihood ratio is bounded by a constant by integrating $`-u\log u`$ below one. Its positive part thus has mean $`o(n)`$. Cut the ratio at a deterministic $`K_n=\exp(o(n))`$ exceeded with vanishing probability and reject all overflows. Below the cap accept a proposal with probability ratio divided by $`K_n`$. Among $`\lceil n K_n\rceil`$ trials the failure probability is negligible except on conditional laws losing over half their mass, which themselves have vanishing probability. This is the elementary proposal argument of [the derivative lemma](j20-coins-untagged-derivative.md#a-response-vector-on-independent-observations). We use it to upper bound a maximum, with no change to the actual protocol.

Now fix $`t,R,I_0`$ and the proposal coins. Given $`X_{J_0^c},z`$, enumerate

* each possible $I$ within the distance threshold and the missing letters of $`X_{J^c}`$ on $`J_0\setminus J`$,
* the proposals for $`B,Y_R`$ at that $I$, which need only $`X_R`$ since $`R\cap J_0=\varnothing`$,
* the original outside words within distance $`k_n`$ of $z$, every transcript and each of the offered list vectors.

Use the bounded truncated weights on $`J\cap J_0`$, padding by zero on $`J_0\setminus J`$. This is an allowed list of uniformly subexponential cardinality in (5) for $`J_0`$, including both sign entries. Impossible parameters can use a default vector. Except for negligible cost it bounds the original maximum, since all the tested values are bounded by the pointwise energy bound and the truncation. In this comparison the only remaining random inputs of the maximum are $`X,z`$ and the fixed list parameters. The added pattern $`I_0`$ is independent of $A$, and $`t,R`$ are independent of the pruned simulation. The law of $`X,z`$ is within vanishing TV of the reference by the proper outside projection. Apply (5), average the independent parameters and finally let $M$ grow. This proves the maximum version of variance (4) for the raw scores.

### Returning to the coefficients

The variance lemma now applies to the simulated sum on $H$ with these raw scores. The second-moment comparison again forces vanishing target parity correlation. As before each summand in the reference misses another active parity bit. In the perturbation the mask average of the local raw factor is $`\xi_i`$. Therefore the correlation is

```math
\mathbb E_P\frac1n\sum_{i\in H} a_i(X,Y_O) h_i(X,Y_O)= \mathbb E_P\frac1n\sum_{i\in H} a_i(X,Y_O)^2 ,
```

contradicting the positive second moment. This proves (4).

## Recovering all fixed levels

For fixed $H,X$ and $`i\in H`$, expand (3) in the outside variables. At each outside site write $`B_j=\mathbf1_{\{Y_j\ne0\}}\xi_j`$, using zero for a blank. These are independent, centered and bounded given the input, with variance one half. Then

```math
h_i=\sqrt n\sum_{S\ni i,\,S\setminus\{i\}\subseteq O} \widehat g_X(S)\prod_{j\in S\setminus\{i\}}B_j .
```

For $`i\notin H`$ use zero. For each fixed $d$ let $`h_{i,d}`$ be the part with $`|S|=d`$. In norms over the outside observation given $X$, this polynomial has fourth norm at most $`C_d`$ times its second norm. For a short proof independently color the outside sites with $`d-1`$ colors for $`d\ge2`$ and keep terms meeting all colors. The original polynomial is the average of retained ones divided by their fixed positive retention probability. Each retained sum has no larger second norm by orthogonality. For disjoint groups the fourth norm bound follows by conditioning on all but one group, expanding the fourth moment of a sum of independent centered variables, and applying the triangle inequality in second norm to the sum of squared random coefficients. Iterate through the groups as in [the tensor calculation](j20-coins-untagged-tensor.md#hidden-score-and-moment-controls). The constant level is immediate.

When the projected norm is nonzero put $`U=h_{i,d}/\|h_{i,d}\|_2`$. Orthogonality and the fourth moment give for any $`M\gt0`$

```math
\|h_{i,d}\|_2=\mathbb E_P[h_i U\mid X]\le M\|h_i\|_1+C_d^2\|h_i\|_2/M.
```

Split at $`|U|=M`$ and apply Cauchy–Schwarz above the split. Average over $X$ and the uniform site. By (4) and the pointwise bound on the sum of squares, taking $n$ large and then $M$ large gives vanishing average of $`\|h_{i,d}\|_2`$.

Finally put each site in $H$ independently with probability one half. The cases $`|H|\lt3`$ cost vanishing expectation by the energy bound and their vanishing probability. For fixed input and site set $`L_i=\sum_{S\ni i,\,|S|=d}\widehat g_X(S)^2`$ and $`F_i=\sum_{S\ni i,\,|S|=d,\,S\cap H=\{i\}}\widehat g_X(S)^2`$. We have

```math
\|h_{i,d}\|_2^2=n\,2^{1-d} F_i,\qquad 0\le F_i\le L_i,\qquad \mathbb E_H F_i=2^{-d}L_i,\qquad \mathbb E_H\sqrt{F_i}\ge 2^{-d}\sqrt{L_i}.
```

The last inequality follows from $`F_i\le\sqrt{F_i}\sqrt{L_i}`$, including the zero case. This proves (1) and the claimed equivalence.

## Range of the result

The criterion decides the zero-rate regime of this specific simulation problem. No computation or learning bound follows for the coefficients, the panel or the sampled parity. For contrast, a perturbation from $`g_X(W)=W_1/2`$ needs only a single panel site, while the [moving permutation test](j20-coins-untagged-packing.md#controls-and-scope) forces a nonvanishing second-degree quantity in (1). The [two-site star](j20-coins-untagged-matching.md#a-failure-beyond-the-approximation-class) passes every disjoint matching test but fails the new slice condition. Its pair coefficients between either hub and the paired outside sites have magnitude of order $`1/\sqrt n`$, by exchanging the opposite signs and taking the absolute first moment of the outside sum. Thus the vertex sum in (1) remains positive.

The [independently tagged construction](j20-coins-single.md) at `fc0d51695` has an extra response component beyond the observed alphabet. The empirical edit argument does not control that component. This proof neither removes feedback for arbitrary iid targets nor treats drifting reveal probabilities, zero observation entries, unbounded densities, or approximate proper projections. For those transfers the first tests are the edit estimate, the parity extension with uniform bounds and the conditional second-moment budget.

The full criterion was predicted after the degree, graph, matrix and moving matching tests and the adaptive variance proposal. Those examples are retrospective inputs. The original [Hadar, Liu, Polyanskiy and Shayevitz v1, Theorems 4 and 5](https://arxiv.org/pdf/1901.09100v1#page=19) control specified fair correlation tests before interaction. The new proof uses the independent [variance argument](j20-coins-untagged-variance.md), including its primary quadratic concentration comparison, to treat choices made after interaction. No priority claim follows.

## Verification

[Python](j20-coins-untagged-panel.py) checks the dependence transfer on 2304 joint cells. In every one of 48 input and outside-report cases the conditional flag law differs from the independent prior despite the exact outside marginal. The sequential coupling restores the independent pattern. The same script checks 1296 conditional parity cells and 67560 active projections. [Lean](j20-coins-untagged-panel.lean) verifies the variance slack implication, displayed-column lift identity, mismatch sum, tail inequality and random active-set recovery with `propext`, `Classical.choice` and `Quot.sound`. The probability transfers, program of two variance applications and limiting criterion are handwritten. The finite transfer example tests the claimed dependence only. It is not an asymptotic lower bound.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged-panel.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged-panel.lean)
```
