# CHECK · From a middle-third advantage to exact positive bands

**Confirmed for the assigned forward implication.** I checked [the band bound (8)](https://github.com/amcnamara/research-complexity/blob/4b8c94fe1a20272c0f9f31ad64899180ee2e0e98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/bands.md) and [the forward step](https://github.com/amcnamara/research-complexity/blob/4b8c94fe1a20272c0f9f31ad64899180ee2e0e98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md) at `4b8c94fe1a20272c0f9f31ad64899180ee2e0e98`, including [the read estimates](https://github.com/amcnamara/research-complexity/blob/4b8c94fe1a20272c0f9f31ad64899180ee2e0e98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/reads.md) and [the comparison with two fixed vertices](https://github.com/amcnamara/research-complexity/blob/4b8c94fe1a20272c0f9f31ad64899180ee2e0e98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md). I verified all 13 manifest entries against `git show` at that revision. This verdict covers structural nonuniform size. It excludes the converse, scattered weights, other applications and later revisions.

## Claim and test

At each sufficiently large labelled order $V$, let $`N=\binom V2`$, $`q=\lfloor\log_2 N\rfloor`$ and use HALF-CLIQUE with threshold $`\lceil V/2\rceil`$. Assume one finite law per order independent of the input. Charge binary AND and OR and every unary NOT once in a single-output DAG, with constants, wires and fan-out free. Each draw has at most $q$ NOTs including input negations. In a topological order, the input to each NOT with any prefix of earlier outputs fixed admits a positive unbounded fan-in AND/OR description of depth at most two. Both mean actual size and mean total description size across all prefixes, even unreachable ones, have common polynomial bounds. The final positive computation can have arbitrary depth.

On each word in the middle third assume success at least $`(1+\gamma_N)/2`$ with $`N\gamma_N\ge c(\log_2 N)^2`$ for fixed $`c\gt0`$. Then for some fixed $`a\gt0`$ and $B$, at every sufficiently large order $v$ with $`n=\binom v2`$, each band of $`\lfloor a\sqrt{\log_2 n}\rfloor`$ consecutive weights in $`[0,n]`$ admits one positive binary circuit of size at most $`n^B`$, exact throughout that band. The start and order may determine the circuit. There is no off-band obligation or additional ordinary-size hypothesis.

**Exposure.** The immutable freeze records earlier reviews through `sim-check-three`. I knew the program, related embeddings, shallow restrictions, [the earlier adaptive review](https://github.com/amcnamara/research-complexity/blob/ab2e3669ff430a94d00790269422dea19d09aafc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-adaptive/review.md), influence estimates and parts of earlier reports and searches. I may have seen hints. I had not deliberately checked this precise statement. The exposure predates this verdict and concerns more material than I verify here.

**Adverse test.** I first tried to exhaust the margin by targeting rare wide terms adaptively, allowing overlapping tribes, opposite gate directions and skewed prefixes. Paying a logarithmic sensitivity cost at each test would leave no growing band. The saving comes from the variance of a single sequence of reads and an estimate on the continuation at a read edge. I give a one-stage alternative for those reads and a separate coupling for the latter estimate. I also tested truncation, both parities, extreme weights, small fixed $c$ and the common cost of exact recovery.

## Keep the data independent until the last step

Pad the list of NOT inputs by constants to length $q$. Choose an integer $A$ so the combined mean cost, including the descriptions, is at most $`V^{A-10}`$. Padding contributes only polynomial cost. Replace over-budget draws above $`V^A`$ by zero, losing at most $`V^{-10}`$ in acceptance on any word by Markov's inequality. Use the parent's parameters with the sunflower exponent renamed $`\rho`$.

```math
\ell=4(A+8),\quad \rho=\frac1{16\ell},\quad
\lambda=\frac{\rho}{4(\ell+2)^2},\quad \beta=\lambda/16,\quad
\delta=V^{-\lambda}.
```

For every target $v$ take $`V=v^H`$ where $`H=1/\beta=1024\ell(\ell+2)^2`$ is integral. Use a pool of $`b=\lfloor V/4\rfloor`$ vertices with $`L=\binom b2`$ edges. Join a forced clique of $`h=\lceil V/2\rceil-\lceil v/2\rceil`$ vertices to the entire pool and isolate the rest. The endpoint weights $`\binom h2+hb`$ and $`\binom{h+b}2`$ divided by $N$ tend to $`1/2`$ and $`9/16`$. Hence all fillings satisfy both integer cutoffs eventually.

Sample $p$ uniformly in $`I=[5/32,7/32]`$ and a pool word $X$ with independent bits at bias $p$. Independently select a uniform $v$-set $S$ of pool vertices. The internal bits of $X$ on $`E(S)`$ are only an auxiliary completion. Keep the exterior fixed. Except with probability at most

```math
b\exp(-v/72)+b^j 4^{-\binom j2},\qquad j=\lfloor v/8\rfloor+1,
```

each exterior pool vertex has at most $`v/3`$ neighbors in $S$ and the exterior pool clique number is at most $`v/8`$. Use Hoeffding with $`p\le1/4`$ and a union bound over $j$-sets. This failure probability beats every inverse power of $V$. Any pool clique touching the exterior then has size at most $`v/3+v/8\lt\lceil v/2\rceil`$. Adding the forced clique gives exactly the desired reduction for either parity on the whole cube. Call this event good. Defer conditioning on it.

Write $T$ for the actual list of inputs to the NOTs on the pool. Complement each recorded bit when freezing the corresponding output. Thus the draw's answer is $`y(x)=C_{T(x)}(x)`$ with each $`C_t`$ positive of size at most $`V^A`$. No computation of the transcript will be charged as a free operation inside a final circuit.

## Signed changes despite adaptive tests

Use an auxiliary product mask independent of $S$ and $X$, with live probability $`\theta=1/(4096^2w)`$ and $`w=\lceil64(A+30)\ln V\rceil`$. Only queries to live bits count toward the read set $Q$. All fixed bits are known. Compute the entire transcript exactly, retaining previous answers.

I checked the parent's [two-stage restriction](https://github.com/amcnamara/research-complexity/blob/28671e5f1665534ec0cc6654c357d9a27845a4c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-advantage/bias.md) and [path encoding (14)](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md). A separate way to get the same bounds here is to flatten each depth-two test as a DNF or the complement of a DNF, simplifying constants and repeated literals. Temporarily remove all terms of width above $w$ before sampling. If any removed term anywhere survives falsification by the fixed bits, read all live bits. On $`p\in[1/8,1/4]`$ the probability of this fallback is at most a polynomial count times $`(15/16)^w`$, hence $`O(N^{-6})`$. Each distinct literal fails with probability at least $`(1-\theta)/8`$ from the fixed bits alone. There are at most polynomially many explicit bottom gates and singleton terms under the truncated description bound.

For the deterministic truncated family apply the following count **unconditionally**. Query all remaining variables of the first viable term as a block, stopping each test when resolved. A path of depth at least $t$ has a first whole block crossing $t$ and then $`t\le r\lt t+w`$ distinct queries. Choose one such path deterministically and fix those variables to satisfy their literals at first read. Record a padded transcript, block counts per test in unary with stops, then positions within terms, end flags and actual answers. This costs at most $`2^q2^{q+r}(4w)^r`$ records for fixed $r$. The transcript specifies the test sequence. At each block the first satisfied term in the image is the intended one, since each earlier term was falsified by a fixed or already restored answer. Restore that block's path answers and finally unset all recorded positions. This inverse also handles skipped tests, overlapping blocks from different tests and complemented CNFs. Each fixed position increases probability mass by at least $`1/(16\theta)`$. The depth tail is bounded by

```math
4^q\sum_{r=t}^{t+w-1}(128\theta w)^r .
```

This count applies also in the parent's first stage to a single width-one test with retention $`1/4096`$. Union bound over bottom gates and express the resulting shallow trees by paths. Conditional on that first restriction the remaining inputs are still product bits, and the second stage uses retention $`1/(4096w)`$. In both proofs, summing the tail with the trivial bound one, and charging at most $L$ reads on fallback, gives $`\mathbb E_p|Q|=O(q)`$ and $`\Pr_p(|Q|\gt C\log N)=O(N^{-6})`$ for suitable $C$. Neither proof conditions on a rare transcript. The procedures may read different sets. Use one procedure consistently to define the weights and the replacement coins below.

For fixed draw, $p$ and $X$, let $`r_e=\Pr(e\in Q\mid X,p,\text{draw})/\theta`$. It lies in $`[0,1]`$. For given masks, flipping the value of $e$ leaves membership in $Q$ unchanged. Either $e$ is fixed or both paths agree up to querying it or stopping. This includes fallback. If flipping it changes $T$, every mask retaining it must query it, so $`r_e=1`$.

Set $`\Delta_e y=y(X^{e=1})-y(X^{e=0})`$, with the superscript fixing just $e$. Condition on the masks and other bits at each edge, then sum. For $`W=\sum_{e\in Q}(X_e-p)`$,

```math
\theta p(1-p)\mathbb E_p\sum_e r_e\Delta_e y
=\mathbb E_p[y(X)W],\qquad
\mathbb E_p W^2=p(1-p)\mathbb E_p|Q|.
```

Indeed the next distinct live bit is fresh given the history. Pad by zero increments after stopping. Cross terms vanish even though $y$ may inspect every unread bit. Cauchy–Schwarz and independent edge incidence in $S$ give

```math
P=\sum_{e\in E(S)} r_e\Delta_e y,\qquad
|\mathbb E P|=O\left(\frac{n\sqrt q}{L\theta}\right)
=O\left(\frac nN(\log_2 N)^{3/2}\right).
```

This resolves the first sensitivity test only for a signed sum. The next steps justify using it for actual positive circuits.

## Why two fixed endpoints do not invalidate the comparison

Fix a marked edge $e$, condition $S$ to contain its endpoints and remove its coordinate. Put $`K_e=E(S)\setminus\{e\}`$. For any remaining positive circuit $G$ of size at most $`V^A`$, background $x$ and independent product sprinkle $Z$ at rate $`\delta`$ on the remaining edges, I get

```math
\begin{aligned}
\mathbb E_S G(x\cup K_e)&\le \mathbb E_Z G(x\cup Z)+V^{-1/2},\\[0pt]
\mathbb E_S G(x\setminus K_e)&\ge \mathbb E_Z G(x\setminus Z)-V^{-1/2}.
\end{aligned}
```

For addition, hardwire all background ones first. For removal use addition on the complemented background with the positive dual, swapping gates and complementing constants. Both operations preserve the size bound.

For a set $D$ of nonanchors use a term requiring all its internal edges and all edges from it to both anchors. On $`K_e`$ it evaluates to $`[D\subseteq S]`$, even for a singleton. The empty term is true. Represent an input edge by its nonanchor endpoints. This is exact on the planted graph and can only decrease the answer on other graphs. Concatenate term families for OR. For AND take all pairwise unions of their vertex sets. Again, this is exact on the planted graph and can only decrease the answer elsewhere, since it adds cross-edge requirements.

Drop unions larger than $`\ell`$. Eliminate duplicates and compress $`r=\lceil V^\rho\rceil`$ distinct sets of one size with identical pairwise intersection to their common core. Each compression can only increase the answer and reduces the count. Without such a sunflower, the number of sets of size $i$ is bounded by $`i!(r-1)^i`$. Indeed a maximal disjoint family has at most $`r-1`$ members for positive $i$. Its union meets every set. For each vertex of the union delete it from the sets containing it and induct, starting with at most one empty set. The final count per gate is bounded by $`B_0=\sum_{i=0}^\ell i!(r-1)^i\le V^{1/10}`$ eventually since $`\rho\ell=1/16`$.

* On the planted graph a loss requires a dropped set. Sampling without replacement gives total probability at most $`V^A B_0^2((v-2)/(b-2))^{\ell+1}\le V^{-2}`$ eventually.
* On product noise an excess requires a compression. Condition on the core edges alone. The remaining edge requirements of distinct petals are disjoint even at the anchors. Each succeeds with probability at least $`\delta^{(\ell+2)^2}`$. Thus the local error is at most $`\exp(-V^{3\rho/4})`$. The families are determined before seeing noise. Union bounding over at most $`2V^A(B_0+1)^2`$ compressions costs at most $`V^{-2}`$ eventually.
* In each orientation, off the union of the local errors, monotonicity propagates the comparison in topological order. [Gates.lean](Gates.lean) proves this step including the weighted union bound. Sharing costs no extra factor.

An empty term at the output forces acceptance on noise except for the latter error. Without one, planted acceptance is at most $`V^{-2}+B_0(v-2)/(b-2)\le V^{-1/2}`$. This proves the comparison uniformly over choices made before sampling the anchored set and noise.

## Freeze before filling, remove the read weights before coupling

Let $`A_e`$ indicate that, for at least one $`i\in\{0,1\}`$, the continuation indexed by $`T(X^{e=i})`$ with $e$ pinned at $i$ varies on $`K_e`$ with exterior fixed. Positivity makes this an extreme-filling test. Write

```math
J=\mathbb E\sum_{e\in E(S)}r_e A_e,\qquad
D(x,Z)= C_{T(x)}(x\cup Z)-C_{T(x)}(x\setminus Z),\qquad
g(x)=\mathbb E_Z D(x,Z),
```

now using product noise $Z$ on the whole pool independent of the original reads. Fix draw, bias, $X$ and masks. Conditioning on $`e\in E(S)`$ costs the incidence factor $`n/L`$ and leaves precisely the anchored distribution. At each setting freeze the transcript **before** filling the other internal edges. Summing the two extreme comparisons at both settings, then allowing the noise also at $e$ by monotonicity, gives

```math
\mathbb E_S[A_e\mid e\in E(S)]\le
4V^{-1/2}+g(X)+g(X^{\oplus e})
```

where $`X^{\oplus e}`$ flips $e$. Multiply by the read indicator. The flip preserves this indicator and changes input mass by a ratio at most seven. Summing over edges and changing variables in each flipped summand gives

```math
\begin{aligned}
J &\le \frac n{L\theta}\left(4V^{-1/2}\mathbb E|Q|+8\mathbb E[|Q|g(X)]\right),\\[0pt]
\mathbb E[|Q|g(X)]&\le C\log N\cdot\mathbb E g(X)+O(LN^{-6}).
\end{aligned}
```

The second line uses the tail and $`0\le g\le1`$. Factoring the expectation would require unjustified independence. [Marked.lean](Marked.lean) checks both operations given the local comparison, read invariance and mass bound.

**Independent check of the remaining mean.** Only now choose a fresh mask $M$ of rate $`\theta`$, compute its read set $`Q'`$ on $X$ and thin $M$ independently at rate $`\delta/\theta\le1`$ eventually. This gives precisely the required product law for $Z$ conditional on $X$, draw and bias. It may depend on $`Q'`$. Put $`X^+=X\cup Z`$ and $`X^-=X\setminus Z`$. Changing either transcript requires changing a bit queried on the original path for $M$. The two endpoints change disjoint sets of bits. Hence

```math
D(X,Z)\le y(X^+)-y(X^-)+|Q'\cap Z|,\qquad
\mathbb E[|Q'\cap Z|\mid X,M,\text{draw},p]=|Q'|\delta/\theta .
```

[Sprinkle.lean](Sprinkle.lean) proves the deterministic inequality and its averaged upper bound from path certification and the per-bit hit probabilities. In the parent argument (7), the alternative count along uniform arrival times also works. Each ordered endpoint pair with $X$ has the required product coupling. Conditional on an edge's arrival at $u$, all other bits have bias $u$ independently. Summing the pivotal probabilities at that bias costs at most $`\mathbb E_u|Q|/\theta`$ by forced reads. Each integration interval has length at most $`\delta`$ inside $`[1/8,1/4]`$ eventually. Joint independence between the two endpoint paths is unnecessary.

For both arguments, $`F(p)=\mathbb E_p y(X)`$ uses the same law and fixed pool substitutions across biases. The endpoint biases are $`(1-\delta)p+\delta`$ and $`(1-\delta)p`$. Substitution cancels the overlapping intervals. Since $`0\le F\le1`$, the mean **signed** difference is at most $`\delta/((1-\delta)|I|)`$. This gives

```math
\mathbb E g(X)=O(\delta q/\theta),\qquad
J=O\left(\frac nL\delta(\log N)^4\right),\qquad nJ=o(1/N)
```

using $`4\beta\lt\lambda`$. The fresh thinning proves the required mean without estimating the number of changes along a chain. Coupling the sprinkle to the first mask while it still carries a read weight would invalidate the product comparison.

## From the signed estimate to one positive circuit

**Small support for the transcript.** Each actual input to a NOT is an OR over prefixes, each summand the conjunction of the signed tests specifying that prefix and the current frozen test. These shallow tests use the appropriate earlier frozen outputs. De Morgan's laws push complements to leaves. There are at most $`2^q\le N`$ prefixes per level, so the analysis circuit has fixed depth at most four and polynomial size. This argument does not apply to the continuation.

I checked [the vertex restriction (5)–(6)](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md) and [the intermediate thinning](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/reached.md) for these parameters. Thin the pool in four uniform stages down to $`U=\lfloor bV^{-1/8}\rfloor`$ with successive ratios $`O(V^{-1/32})`$. Expose only newly fixed edges at bias $p$. For fixed vertex width $s$ the probability per gate of exceeding vertex depth $s$ is at most $`2^{16s^2}O(V^{-1/32})^s`$. In the encoding for (5) the first complete block reaching $s$ vertices leaves at most $`2s`$ recorded endpoints and fewer than $`2s^2`$ forced edge values. Restoring prior answers identifies the next block even if it adds no endpoint. The other newly exposed bits sum to unit mass. This accounts for the bias cost and leaves the ratio of the two binomial coefficients for the smaller live set. At the next level use accepting paths as a DNF or rejecting paths to form a CNF. Each stage applies conditional on previous restrictions. Choose $s$ large enough for the polynomial gate count, then take $V$ large. Counting the nodes of an entire tree gives at most $`2^{\binom s2}\le V^{1/100}`$ relevant edges per bit except on total mass at most $`2V^{-6}`$.

Now choose $S$ uniformly inside the intermediate set and expose the remaining exterior. The composite law agrees with the original. Two surviving distinct edges require at least three vertices, so the probability $`\eta`$ of a transcript depending on at least two live edges satisfies

```math
\eta\le 2V^{-6}+(qV^{1/100})^2(v/U)^3,\qquad n\eta=o(1/N).
```

Indeed the second exponent after multiplication by $n$ is $`2/100+5\beta-21/8\lt-2`$ apart from logs.

**Correct both signs.** Work on the whole restricted cube before labelling. Discard to zero if the transcript depends on two or more edges, or depends on one edge $e$ and the answer depends on at least two. In the second case $`r_e=1`$ at every completion. At some fixed value of $e$ the answer still varies, and the transcript is then fixed, so $`A_e=1`$. Thus the discard event $`B_*`$ has probability at most $`\eta+J`$.

On remaining draws replace a rising literal $`x_e`$ by zero with probability $`r_e`$, including when the transcript is constant. Replace a falling literal $`1-x_e`$ by one. A fall forces a transcript change by positivity and hence $`r_e=1`$. Keep constants. All other outputs have fixed transcripts and are positive at cost at most $`V^A`$. Every selection is independent of the eventual data. Write $z$ for the coefficient $`r_e`$ on a rise, $`-1`$ on a fall and zero otherwise. The conditional change in mean at a literal is $`-z x_e`$.

On a retained literal or constant $`P=z`$. On a discard $`|P|\le n`$. In every remaining case the output depends on at least two positions with constant transcript. For **each** edge it varies at one of that edge's two settings, so the corresponding $`A_e=1`$. Therefore

```math
|P-z|\le n[B_*]+\sum_{e\in E(S)}r_e A_e,\qquad
\mathbb E|P-z|\le n\eta+(n+1)J=o(1/N).
```

The signed estimate transfers to $`\mathbb E z`$. Now condition on good embeddings. Since $`|z|\le1`$, the change in its mean is negligible, and discards still cost $`o(1/N)`$. A uniform vertex bijection chosen last sends a distinguished edge to a uniform data edge. Denote the original acceptance mean on good embeddings with that labelling by $`Y(x)`$. The positive law now has mean

```math
Y(x)-\frac{\mathbb E[z\mid\mathrm{good}]}{n}|x|-e(x),\qquad
0\le e(x)\le V^{-10}+\Pr(B_*\mid\mathrm{good})=o(1/N).
```

The original draw law is independent of the embedding. Thus $Y$ separates every yes and no by at least $`\gamma_N`$. For a band of $d$ weights, the maximum adverse drift difference is at most $`C_1(d-1)(\log_2 N)^{3/2}/N`$ for fixed $`C_1\ge1`$. Whenever $`\gamma_N\ge1/N`$, condition (8) with $`c_0=1/(4C_1)`$ leaves separation at least $`\gamma_N/2`$ eventually. In particular take $`a=\min(1,cc_0)`$ and $`d=\lfloor a\sqrt{\log_2 n}\rfloor`$. The stated margin eventually gives $`\gamma_N\ge 1/N`$. This width eventually lies in $`[1,n+1]`$ and meets (8) since $`\log_2 n\le\log_2 N`$. No lower bound on the fixed positive $c$ is needed.

Take $`m=\lceil1024(n+1)/\gamma_N^2\rceil`$ independent positive draws. By Hoeffding and a union bound, the probability that any empirical mean deviates by more than $`\gamma_N/8`$ on the band is at most $`2^{n+1}\exp(-m\gamma_N^2/32)\lt1`$. Fix a successful list. Use an integer threshold between the two count classes, or a constant for a one-label band. A positive table for reaching each count after each prefix of draws uses one AND and one OR per interior entry. At fixed order the gate bound leaves only finitely many circuit types. Real biases and replacement coins disappear after fixing the list.

As $`N=\Theta_H(n^H)`$ and $`m=O((n+1)N^2)`$, total binary cost $`O(m(V^A+1)+m^2)`$ is at most $`n^B`$ eventually, for example with $`B=4H+AH+6`$. This degree works at every start and every sufficiently large target order. Ordinary polynomial size alone supplying such a growing band remains open.

## Comparison and scope of verification

[Rossman, Theorem 1.4](https://www.math.toronto.edu/rossman/monokclq.pdf#page=3) transfers high acceptance from pure fixed-size cliques to random graphs. [Cavalar, Kumar and Rossman, Section 3 and Lemma 3.2, v2](https://arxiv.org/pdf/2012.03883v2#page=14) develop the clique-sunflower method. Here the needed estimate is additive for arbitrary backgrounds with two specified vertices and also for deletion. The elementary argument above suffices. [Chen and Flum, Lemmas 4.4–4.5, v1](https://arxiv.org/pdf/1606.08014v1#page=14) give the clique switching lemma and its iteration. [Rossman, Lemma 4.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) gives ordinary switching. The biased adaptive count above accounts separately for the reached path.

I compared local program and historical results by lexical and semantic search and inspected the linked proofs. Some vectors were stale. The offline comparison used S2AG CS v2 (2026-11-10, citing years from 2020), arXiv 316 with metadata updates through 2026-12-25 and Crossref to arXiv through 2026-07. I checked citation and reference records for DOI `10.1137/110839059`, arXiv `2012.03883` and DOI `10.1007/s00453-022-01000-3`, arXiv `1606.08014` and DOI `10.48550/arXiv.1606.08014`. Earlier citations, several reference lists and edition links are incomplete. Priority remains open.

**Reproduction.** I replayed the pinned `anchor.py`, `reads.py` and `raw.py`, and checked all 16 axiom reports from `Anchor.lean`, `Read.lean` and `Raw.lean` extracted with `git show`. The three Python checks passed, including 108 petal probabilities, 6,144 coupled terms and 10,624 edge marginals respectively. The independent [finite test](stress.py) exhausts auxiliary completions and triangle choices on four pool vertices for four examples. These include overlapping adaptive tests, a repeated guard, opposite literal signs and a redundant term. It checks 12 exact product laws, 186,624 fresh submask cases, 98,304 enlargements and 6,144 frozen endpoint tests. Among 1,024 restrictions there are 312 discards for multiple transcript edges and 80 for one transcript edge and multiple output edges. The 168 rises include eight fractional corrections. A matched pair cancels exactly, whereas correcting only the falls leaves a nonzero coefficient. These finite tests exercise the identities at small size.

From the checkout root with a built Mathlib project at `../math`, run

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-raw
python3 -B "$dir/stress.py"
sh "$dir/check-lean.sh" ../math
```

All eight additional axiom reports from [the Lean replay](check-lean.sh) and the 16 parent reports use only `propext`, `Classical.choice` and `Quot.sound`. I used Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The formal checks cover individual implications under their displayed premises. The switching encodings, local sunflower probabilities, distributional hypotheses, limit estimates, embedding and final nonuniform selection are hand arguments. This is a conditional necessity result. The assumed law and a construction of growing positive bands from ordinary size remain unproved here.
