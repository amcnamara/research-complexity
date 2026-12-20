# Separate cuts versus a single generator on the same signs

CHECK · `j20-check-stream` · 20 December 2026. **Confirmed** [MIX (1) and (4)](j20-mix-stream.md) at `1ee405e17` and `8f88d329a`. Prior exposure comprised the titles, ticket and [whole-group review](j20-check-consistent.md) at `592a06f9f` with `6b15f2dd6`. The theorem check is retrospective. After reading the parent I registered a current-state reader with a random map of ancestors, a conditional normal approximation on the surviving segments and a deterministic split-fragment construction before testing.

Keep $m$ pairs of groups of $r$ signs with sums $`A_i,B_i`$, $`T=\sum A_iB_i`$, $`S=r\sqrt m`$, $`D=\{|T|\le w\}`$, $`s=\min(\sqrt r,S/w)`$, and $`P=U(\cdot\mid D)`$ for the uniform law $U$. Take $`m,r\to\infty`$ and $`1\le w=o(S)`$. Fix the known order of contiguous groups. At each step a $W$-state classical generator jointly emits one sign and updates the state, with random initialization, fresh coins and arbitrary time-dependent kernels. Allow time for free. All other persistent information is paid, and previous outputs are inaccessible. Its law $Q$ satisfies

```math
r\ge \exp(\exp(CW^2))\quad\Longrightarrow\quad\mathrm{TV}(P,Q)\to1
```

for a sufficiently large absolute constant $C$. Yet when the peak unfinished count $`K=\Theta(m)`$, each individual sign cut separately admits a classical state of at most $`(1+o(1))K\log_2 s`$ bits at any fixed positive whole-word TV tolerance below one. Here both sides can process their entire words, and the prefix can have its prescribed law. The peak requires the same leading cost even allowing an arbitrary prefix law.

## Reading nearly uniform output while retaining both endpoints

For a segment of length $`b\ge2`$, put $`d=W^2`$ and $`\tau=2^{-b}(4d)^{-b}b^{-4}/d`$. Suppose the emitted word is within TV $`\tau`$ of uniform for some start distribution. The following reader consumes iid fair signs. It approximates the joint law of the word and both segment endpoints to TV $`b^{-3}`$ with at most $`3W+W\log_2 W`$ log-width in bits.

Use only **current** states for the geometric part. After $t$ signs define a column $`c_u`$ for each suffix $u$ by its conditional probabilities from the individual states, scaled by $`2^{b-t}`$ and decreased by one. Use the parent's maximum-volume basis of this span. In orthonormal span coordinates every coefficient in that basis has absolute value at most one by determinant replacement. Zero rank uses no columns. This comparison is exact even for small nonzero determinants.

Intersect the simplex of row distributions with discrepancy bounds $`|v c_u|\le\eta_t=(4d)^t2^b\tau`$ on the selected columns. All discrepancies are then at most $`W\eta_t\le b^{-4}`$. The polytope has at most $`2^{3W}`$ vertices by the subsets of active constraints. The initial distribution belongs by singleton TV and the terminal simplex has only point vertices. Given a vertex $v$ and sign matrix $M_x$, put $`p=v M_x\mathbf1`$. Averaging suffixes gives $`|2p-1|\le W\eta_t`$. The next posterior $`vM_x/p`$ has all discrepancies at most $`2W\eta_t/(1-W\eta_t)\le\eta_{t+1}`$. Thus it has a finite decomposition over next vertices.

Carry a map $g$ from each current state to a starting label. Initially use the identity and choose a vertex with mean the specified start distribution. From $`(v,g)`$ upon sign $x$ perform two independent draws.

* Choose a next vertex $`v'`$ with mean $`vM_x/p`$.
* For each successor $j$ choose a predecessor $`i_j`$ with probabilities $`v_iM_x(i,j)/(vM_x)_j`$, arbitrary at zero denominator, and put $`g'(j)=g(i_j)`$.

The number of maps is $`W^W`$. For each originating label $a$ one has

```math
p\,\mathbb E[v'_j\mathbf1_{g'(j)=a}\mid v,g,x]=\sum_{i:g(i)=a}v_iM_x(i,j).
```

This includes null successors. If signs are drawn using the vertex probabilities, multiplying by prefix masses and iterating gives the exact joint law of the word and the start and current labels, interpreting the current label as a draw from the vertex. At termination it is a point, so the two outputs are determined by memory. Now feed independent fair signs and couple until first discrepancy. Each step costs at most $`b^{-4}`$ and common updates use the same coins. This proves the reader claim. Tables can be arbitrarily large. A small endpoint alphabet without a small online simulation would not justify applying a streaming theorem.

Take $`b=\lceil\exp(C_0d)\rceil`$. I checked [Braverman, Garg and Woodruff, The Coin Problem with Applications to Data Streams, Theorem 13, (13)–(15), Princeton PDF p. 21](https://www.cs.princeton.edu/~hy2/teaching/fall21-cos597J/files/cos597J-papers/coin-problem.pdf#page=21). Fix the reader's independent tape. At every step its message is a deterministic function of the fair input prefix and has entropy at most $`3W+W\log_2 W`$ bits. Summing this bounds the information in (13) by $`O(db)`$, below the theorem threshold for tolerance $`1/32`$ and sufficiently large $`C_0`$. This tolerance also exceeds the theorem's decreasing lower cutoff. Equation (15) gives expected conditional variance of the sign sum $Z$ at least $`7b/8`$ by scaling the bit count. Keeping only the reported pair and forgetting the tape can only increase the residual risk.

Apply this to the optimal squared-error predictor from the generator's endpoints, bounded by $b$ even on null pairs. The joint TV transfer costs at most $`4/b`$ in risk. Under the generator, conditional variance $V$ given the endpoints therefore has mean at least $`3b/4`$. Its second moment is at most $`\mathbb E Z^4\le3b^2+\tau b^4\le4b^2`$ by the output comparison. Thus $`\Pr(V\ge b/4)\ge1/16`$ by Cauchy–Schwarz. At any possible endpoint pair the conditional distribution of the interior depends only on the segment kernels and those two states.

## Selecting the segments under overlap

Suppose the common mass $`\alpha`$ stays bounded away from zero. Normalize the pointwise minimum on outputs and attach the generator's conditional hidden path given the output, calling the result $`\nu`$. On paths $`\nu\le Q/\alpha`$, and on words $`\nu_{\rm out}\le P/\alpha\le U/(\alpha p)`$, $`p=U(D)`$. Cover each $A$ group with $`\lfloor r/b\rfloor`$ consecutive disjoint segments, giving $`N=m\lfloor r/b\rfloor`$ in total.

At a segment let $H$ be the preceding signs, $I$ the initial state, $J$ the final state, $X$ its word. Use the reference conditional law with $`I\sim\nu(\cdot\mid H)`$ followed by the original kernels. Let $e$ denote TV between this law of $`(I,X,J)`$ and the retained conditional law given $H$. Write $f$ for TV between the retained word given $H$ and uniform. With sums over segments,

```math
2\sum\mathbb E_\nu e^2\le\log(1/\alpha),\qquad 2\sum\mathbb E_\nu f^2\le\log(1/(\alpha p)).
```

Indeed, in the path divergence chain condition on the entire preceding path including $I$. Project the next batch onto $`(X,J)`$. Averaging away the old states except $I$ decreases conditional divergence by exactly the discarded conditional mutual information, since the comparison kernel depends only on $I$. Integrate with the retained distribution of $`(H,I)`$ and use Pinsker. The second bound is the output chain against $U$. Uncovered batches have nonnegative costs. This avoids repeatedly charging the initial state.

By [the local mass check](j20-check-physical.md) at `0e532f4bd`, $`p\asymp w/S`$ and either half of the pairs has maximum score atom $`O(1/S)`$. Choosing $`C\ge4C_0`$ ensures $`b\le2(\log r)^{1/4}`$, $`\log(1/\tau)=o(\log r)`$ and $`\log(mr)/(N\tau^2)=o(1)`$ uniformly in $m$. Hence almost all segments in retained expectation satisfy $`e+f\le\tau`$. For such histories the reader applies to the reference with the retained random start. The probability under retention of an endpoint pair with original variance at least $`b/4`$ is then at least $`1/16-e`$. Impossible endpoint pairs have zero retained probability.

Choose constants $`0\lt a\lt A`$ so that $`a\sqrt r\le |B_i|\le A\sqrt r`$ fails with fair probability less than $`1/500`$, using the maximum binomial mass and Chebyshev. On either half of the pairs, the retained probability of any event is bounded by a constant times its fair probability. Given that half, the other independent half puts mass at most $`C(w+1)/S`$ in the required shifted band, cancelling the small denominator $p$. Hence with high retained probability fewer than one percent of mates violate the bounds. No independence from endpoint quality is needed. With retained probability bounded below, at least $`N/50`$ segments simultaneously have high variance and a qualifying mate, by the expected fraction and boundedness. Call this event $G$.

Return to **the original generator**. Reveal all segment endpoints and the exterior signs, including all mates. This determines $G$. Products of kernels factor over interiors with fixed endpoints, including adjacent segments sharing a state. The remaining exterior factor cancels in normalization. Reveal also the nonqualifying interiors selected by those data. On $G$ the residual score is a shifted sum of independent weighted segment sums, total variance $`\sigma^2\ge (N/50)a^2rb/4\gtrsim S^2`$. The centered summands have magnitude at most $`2Ab\sqrt r`$. Their absolute third moments sum to at most $`2Ab\sqrt r\,\sigma^2`$. Thus [Berry–Esseen, Vershynin v1 Theorem 0.1](https://arxiv.org/pdf/2602.06234v1#page=1) gives uniformly in the shift, by taking a left limit at the lower endpoint,

```math
Q(D\cap G)\le C'\left(\frac wS+\frac b{\sqrt{mr}}\right)=o(1).
```

This contradicts $`Q(D\cap G)\ge\alpha\nu(G)`$. Applying conditional independence directly under the retained law would be unjustified.

## Separate cuts inside a group

For each cut use the deterministic rounding of `592a06f9f` separately on **each fragment** of the single split group and on every intact group. Replace the split sum by the sum of its two rounded parts. For step $`h\asymp\delta\sqrt r/s`$ in the wide regime $`w\gt\sqrt{mr}`$ the error in that sum is at most $h$. Oddness still centers its pair product error and the second moment remains $`O(h^2r)`$ since the mate is independent. In the narrow regime keep exact integers. The opposite-half estimate of that review applies unchanged, with uniform constants even for one-sign fragments. It bounds the probability of membership change by $`O(\delta p)+o(p)`$.

Use separate prefix and suffix budgets $`B=C_\delta m s^2\log s`$ on the sum of squared integer indices. The extra fragment costs just one more exponential square moment under the fair law, so failure costs $`o(p)`$. For the split pair write the rounded indices as $`l,r'`$ with mate $j$. If the mate is already in the prefix, include $`jl`$ in the prefix scalar score and pass $j$ for multiplication by $`r'`$. Otherwise pass $l$ and include $`jr'`$ in the suffix scalar. The crossing vector length is bounded by the group peak $K$ in both orientations. The prefix scalar has magnitude at most $B$, and its vector norm is at most $`\sqrt B`$. Unit-cube counting gives at most $`(2B+1)[C(1+\sqrt{B/K})]^K`$ tuples up to integer rounding of the budget.

On the conditioned trial law a tuple determines the entire suffix law because all residual acceptance tests are suffix-local given that tuple. Replace the prefix marginal by the prescribed one, using any productive decoder for lost rows. This at most doubles TV by contraction. Choosing $`\delta`$ once gives the requested tolerance uniformly for separate cuts. It requires no simultaneous error allocation. A different rounding and posterior can be used at each cut.

For $`K=m`$, $`r=\lceil\exp(\exp(\exp(m^2)))\rceil`$, $`w=\lfloor S/m\rfloor`$, the maximum separate cost is asymptotic to $`m\log_2 m`$ bits but sign generation requires $`\Omega(m^2)`$ bits. Projecting a fixed interleaving of independent tasks onto this one preserves the generator lower bound since skipped steps act as stochastic state updates. Independent parallel upper costs add in bits and in TV allowances. No matching general sign cost or quantum claim follows.

## Checks

[Python](j20-check-stream.py) uses three-state matrices with suffix discrepancy $`x_1u/4+x_2\delta z`$, $`u=(1,-1,0)`$, $`z=(1,1,-2)`$. The ancestor reader reproduces 324 exact joint cells at lengths two and three with $`\delta=0,1/32,2^{-128}`$, exercising rank collapse and near dependence. [Lean](j20-check-stream.lean) checks the split coordinate, fraction loss and cumulative coupling bound at trust zero with standard axioms. Parent replay covered 30 readers and 288 cuts plus three Lean lemmas. Archive comparison included endpoint variance, coin problem and nearly iid laws. Probability transfers, source theorem and asymptotic conclusions remain handwritten. Priority unassessed.

```sh
python3.13 -B metrics/information-dec20b/j20-check-stream.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-stream.lean)
```
