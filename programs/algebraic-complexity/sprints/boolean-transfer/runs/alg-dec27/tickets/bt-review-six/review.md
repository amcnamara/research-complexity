# Independent check of the addressed parity certificate at arbitrary depth

**Confirmed for the assigned statement.** For the exact formal polynomial on paired variables and each $`2^{-hn/12}\le\epsilon\le1`$, write $`s_0`$ for either the operation count or the wire count. For all sufficiently large members the bounds are

```math
\begin{aligned}
\log_2 s_0 & = \Omega(m) &&\text{with redundant words},\\[0pt]
\log_2 s_0 & \ge m\exp(-120\sqrt{\ln m}) &&\text{with binary words}.
\end{aligned}
```

This checks only `bt-dense` at `a9d72b53e57aee7d5900ce9d4f34eee2c1955c91`. I read [proof.md](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/proof.md), [dag.md](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/dag.md), [charge.md](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/charge.md) and [dag.py](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/dag.py) from that commit and verified the four hashes in the [frozen record](../../results/bt-review-six.json). My earlier checks included bounded-depth parity certificates and their cut functional. I froze the shared-gate, address-cut and small-shift tests before disclosure. No later version is assessed here.

## What the common restriction must do

The graph is simple and three-edge-connected with fixed maximum degree bound $`\Delta`$ and edge expansion at least $h$ up to half the vertices. Give one vertex charge one. Use the shared pool of $`N=\Theta(m^2)\ge2m^2`$ bits and private edge words from the assignment. Binary words index the least such power of two directly. Redundant words have length $`8\log_2 N`$ with the specified linear decoder. Each unordered colliding pair contributes once. Each vertex contributes at most once, and on distinct addresses it contributes exactly its parity violation. Thus $`1\le C\le M=\binom m2+n`$. In the nonnegative real DAG model with weighted sums, products and nonnegative constants the required output is

```math
\sum_{a\in\{0,1\}^K}(C(a)-\epsilon)\prod_{i=1}^K x_{i,a_i},\qquad K=N+mr .
```

The two variables for each bit are independent. At shift one the target is still nonzero, for instance on identical zero words.

Draw independent fair raw words. Condition on injection $I$ and average all unused data bits. This linear map gives **the same** edge table on every injection after renaming by edge. A random slice need not be individually good for every split of the circuit. It suffices to bound the expected cost of each summand under this one law, then add. This avoids a union bound over splits.

Here cost means a sum of maxima of nonnegative products of one-bit functions giving the table exactly. To check the lower bound, put $`d=\lceil hn/2\rceil-1`$, eventually at least $`\Delta`$. Sum the uniform Fourier coefficients on cuts $`\partial U`$ with $`|U|\lt n/2`$ and $`|\partial U|\le d`$, reversing sign when the charged vertex belongs to $U$. Connectedness identifies equal cuts only up to complement. The constant contributes $`n/2-\epsilon`$ and each vertex star contributes $`-1/2`$, leaving $`-\epsilon`$.

For a face fixing $k$ edges, only unions of components after deletion of these edges can contribute, with magnitude $`2^{-k}`$ per cut. If $`k\le d`$, expansion forces a component larger than half, since otherwise $`hn\le2k`$. Every subset of the remaining components is allowed. The sign from the charge and fixed edges is multiplicative on these choices by symmetric difference, so their sum is zero or positive. For $`k\gt d`$, the number $p$ of components satisfies $`p-1\le2k/3`$ by edge connectivity. Complementation leaves at most $`2^{p-1}`$ cuts. The negative part is at most $`2^{-k/3}\le2^{-hn/6}`$. A unary factor normalized to maximum one is a mixture of the constant one and a point indicator. Multiplying such mixtures proves that **every** exact list costs at least $`\epsilon 2^{hn/6}`$. This rechecks the needed part of [Lee, Theorem 1.1, proof on pp. 6–7](https://zenodo.org/records/24668142/files/Main.pdf#page=6).

## Reuse and the two counts

Prune zeros, zero-weight branches and unused operations. In an expanded parse, hold the context of one gate occurrence fixed and vary its monomial. Nonnegativity makes each completion occur in the output. The complement forces the same bit scope at that gate for every choice. Sums preserve scope and products partition it. In particular, two simultaneous copies of a gate of positive scope in one parse would repeat a bit. Multiple **alternative** occurrences still matter.

Collapse scalar inputs to a single scalar per operation and combine duplicate summands by their weights. A product cannot repeat a nonscalar child. With $g$ operations, fan-in is now at most $`g+2K+1`$. Binarization gives $`s=O((g+K+1)^2)`$ nodes, or $`s=O(1+s_0+K)`$ directly from wires. Scalar-only subgraphs can be evaluated first. The argument allows unary copies, either root and arbitrary depth.

Within a parse of data width $`b\ge2`$, mark the unique first node of width at most $`2b/3`$ along the chosen sum input and the larger data child of each product, breaking ties deterministically. It has width greater than $`b/3`$. The path rule depends only on gates and choices above the mark. Thus each group with the same mark factors into the marked polynomial and the sum of all its outside contexts. Every path has the same complementary scope including raw bits. One reverse accumulation on at most $`2s`$ wires computes all outside sums from forward sibling values, with a multiply or weighted copy and at most one addition per wire. The bound $`16s`$ covers both computations. A selector-only sibling causes no width decrease on that step, but the traversal is acyclic.

Recurse on both sides. Along a branch the size multiplier is at most $`16^{\lceil\log_{3/2}N\rceil}\le16N^8`$. For threshold $`z\ge1`$ each final piece from a split exceeds $`z/3`$. Starting at $`b\gt z`$ there are fewer than $`3b/z`$ leaves. Reading marks in preorder determines where to split, so $`P=2+16sN^8`$ choices per slot, including padding, suffice. Consequently the coarse count is at most $`P^{3/\alpha}`$ for threshold $`\alpha N`$. For a fixed coarse product with factor widths $`b_j`$, split further at $`1\le w\lt\alpha N/3`$. The fine mixture counts satisfy

```math
R_j\le P^{3b_j/w},\qquad B=\sum_j\log_2(R_j+1)\le4(N/w)\log_2P .
```

The two recursions are consecutive portions of one branch. The fine choices are local to each factor. We pay their logarithms below.

## Where conditioning could break the estimate

For each nonzero coarse product, the product of the factor maxima over **all** their raw and data bits is attained jointly by disjointness. It is at most $M$ even if those maxima force collisions. Divide out these maxima. At each local word, sample a fine term of the normalized factor with probability its data mean $p$, skipping zero means. Fill missing probability with a constant dummy and singleton blocks. The actual expansion excludes dummies. Including them in an upper estimate is safe.

The conditional density of a label is its term divided by $p$. It factors into normalized tables. With $`L_j`$ the base-two log maximum of the chosen density, $`p2^{L_j}\le1`$. Draw labels independently given all words, including on collisions. For $`D=\sum_j L_j`$ this gives $`\mathbb E[2^D\mid\text{words}]\le2^B`$. On $I$ the marginal of a product of chosen densities has mean one. Point indicators therefore cover the whole $`D\gt T`$ tail at expected cost at most $`2^{m+B-T}`$. There is only one tail.

**Independent bias check.** For any retained factors $J$, tilt the uniform data law by their product density. Its relative entropy to uniform is at most $`(\ln2)D_J`$ where $`D_J=\sum_{j\in J} L_j`$. Subtracting the sum of one-bit relative entropies leaves the relative entropy to the product of marginals, which is nonnegative by the log inequality. For sign bias $`\beta`$, one-bit entropy relative to uniform is at least $`\beta^2/2`$ by its second derivative $`1/(1-\beta^2)`$ and continuity. Thus the one-bit log maxima $`b_x=\log_2(1+|\beta_x|)`$ obey

```math
\sum_x b_x\le\frac{\sqrt{N\sum_x\beta_x^2}}{\ln2}\le\sqrt{2ND_J/\ln2}.
```

Count a hit as heavy when its coarse factor owns more than $`\theta r`$ bits of its role. There are at most $`1/\theta`$ such factors per role. Given earlier addresses on $I$, the chance is at most $`2\alpha/\theta`$ by sampling without replacement. Hence for their count $H$, $`\mathbb E[2^{4H}\mid I]\le e^{30\alpha m/\theta}`$.

For light hits let $X$ sum the corresponding $`b_x`$, and count each light hit after the first in its fine block as a repeat, total $`C'`$ across blocks. A single light hit alone uses its one-bit marginal. All other occupied blocks can use points. Indeed for $a$ heavy and $l$ light hits in such a block, $`a+l\le2a+2\max(0,l-1)`$. Thus $`2^{2H+Z}`$ suffices for the chosen density, where $`Z=X+2C'`$.

Retain factors independently with probability $`\theta/4`$. Count only retained light hits of roles with at most $`2\theta r`$ exposed bits, recomputing repeats to get $`Z_J`$. Anchor every original repeat at its first light hit. Given retention of their common factor, each endpoint sees at most $`\theta r`$ bits there and an expected extra load of at most $`\theta r/4`$. If the pair fails, at least one extra load exceeds $`\theta r`$. Charging failures to these loads proves survival probability at least $`\theta/8`$ including retention. Later endpoints stay distinct even when anchors coincide. The same estimate holds for singles. Therefore for fixed labels and words $`(\theta/8)Z\le\mathbb E_J Z_J`$. Jensen gives

```math
\mathbb E[1_{D\le T}2^{2Z}\mid I]\le 2\mathbb E[1_{D_J\le T}2^{16Z_J/\theta}].
```

This drops the injection indicator using $`\Pr(I)\ge1-\binom m2/N\ge1/2`$ and enlarges the cutoff event since $`D_J\le D`$. Repeats on the right count even identical locations. Now expose only retained raw bits and their labels. All omitted label probabilities sum to one. The remaining bits are independent fair bits because each revealed label used only retained raw bits. No conditioning on a hidden label budget remains.

**Adverse binary split.** Give the first raw coordinate to a factor whose data lie in the first half of the pool. Knowing that bit can exclude the entire opposite half. Varying the unseen bits need not switch halves. In [controls.py](controls.py), $`r=16`$, $`\theta=1/16`$ and two retained factors each see one leading bit per role. With prefix zero the point bound is $`1/16384`$. Keeping injection after one earlier choice with this prefix raises it to $`1/16383`$. Separately take four roles and four one-term factors with $`B=4`$, $`T=12`$. One omitted factor is constant one unless the next bit of the first role is set, in which case it requires thirteen zero data bits. Its actual label then has probability $`2^{-13}`$ and $`L_j=13`$, with the rest dummy. Keeping the full cutoff removes mass $`2^{-14}`$ from the experiment and raises a point with that next bit zero to the same $`1/16383`$. Both errors are avoided in the displayed comparison. These are finite tests of the probability step alone.

For each free role the surviving binary address has at most $`\rho=N^{-1+2\theta}`$ mass at any point. For redundant words set $`\theta=1/16`$. Removing at most $`r/8`$ columns cannot annihilate any nonzero row combination by the weight hypothesis. Every remaining map is onto with equal fibers, giving $`\rho=1/N`$. Private bits make these draws independent. With $`D_J\le T`$, each increment $V$ of $`Z_J`$ lies in $`[0,3]`$ and has conditional mean at most $`\rho(\sqrt{2NT/\ln2}+2mw)`$. This uses the bias bound and at most $m$ earlier blocks of width $w$. A chord bounds $`2^{16V/\theta}`$ by $`1+2^{48/\theta}V`$. Iteration, followed by Cauchy–Schwarz with the heavy moment, bounds expected cost per normalized coarse product by

```math
2^{m+B-T}+\sqrt2\exp\!\left(\frac m2(30\alpha/\theta+\xi)\right),\qquad \xi=2^{48/\theta}\rho\left(\sqrt{2NT/\ln2}+2mw\right).
```

## Endpoint and logarithm audit

Use the parameters from the pinned proof.

```math
\eta=\frac{h\ln2}{4096\Delta},\quad \alpha=\eta\theta,\quad \tau=\frac{\eta\,2^{-48/\theta}}{8\rho N},\quad w=\frac{\tau N}{m},\quad T=4(N/w)\log_2P+2m .
```

For binary words put $`y=\sqrt{\ln m}`$ and $`\theta=1/y`$. Then $`\ln(\rho N)=2\ln N/y=4y+O(1/y)`$. For redundant words $`\tau`$ is a positive constant. In either case $`m\tau^2\to\infty`$, $`\tau\le\alpha/8`$, and both width thresholds are admissible eventually.

Assume $`\log_2P\le\tau^3m/8`$. Direct substitution gives $`T/N\le\tau^2/4+1/m\le\tau^2`$ eventually. Since $`\sqrt{2/\ln2}\lt2`$, this gives $`\xi\le4\tau 2^{48/\theta}\rho N=\eta/2`$. The tail costs at most $`2^{-m}`$. Restoring maxima, adding the coarse products and comparing with the common signed test at the smallest shift yields

```math
hn/12\le\log_2(3M)+(3/\alpha)\log_2P+16\eta m/\ln2 .
```

The last term is at most $`hn/512`$ because $`2m\le\Delta n`$. Absorbing the logarithmic term leaves $`\log_2P\ge\alpha hn/72\ge\alpha hm/(36\Delta)`$. This contradicts the assumption since $`\tau^3/8\le\alpha^3/4096\lt\alpha h/(36\Delta)`$, using $`0\lt\alpha\le h/\Delta\le1`$.

For either size measure $`\log_2P=O(\log(s_0+K+1))`$. As $`m\tau^3`$ dominates $`\log K`$, this forces $`\log_2s_0=\Omega(m\tau^3)`$. In the binary case $`\ln(\tau^3)=-(144\ln2+12)y+O(1)`$. The coefficient is below $120$, so all fixed multiplicative losses are absorbed even for the literal inequality requested.

## Verification boundary

* [Retained.lean](Retained.lean) proves the finite pair bound from the two load budgets, weighted aggregation given distinct billing, and the cutoff comparison given survival, event mass and budget monotonicity. For `relax` scale both hit costs by $`2\ln2`$. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound` for all three. The circuit construction, application of the probability hypotheses, cut functional and asymptotics are hand proofs.
* [controls.py](controls.py) checks every face of $`K_4`$ and $`K_{3,3}`$ (729 and 19,683), including the shift slope and intercept. It also checks the two conditional point masses and all 64 retention masks against all 15 partitions of four correlated hits. Recomputing repeats can exceed surviving anchored pairs. The pinned DAG replay passes 256 sum-root and 512 product-root assignments with a largest path count of $`3\cdot2^{100}`$.
* [Martens and Medabalimi, Theorem 38](https://arxiv.org/pdf/1411.7717v3#page=27) gives the balanced product comparison. This check prices both recursively represented sides with data-only balance. [Part, sections 2.1–2.2](https://arxiv.org/pdf/2611.01055v1#page=10) permits a proof to choose its shift. The missing step for that model is coverage below $`2^{-hn/12}`$. The formal certificate alone gives no unrestricted Boolean size bound. The local history index was stale. Public semantic and citation lookups had partial coverage (S2AG CS November 10, arXiv December 25 and Crossref July 2026). Priority is unassessed.

Replay from the checkout root with the indicated mathlib build and its dependencies on `LEAN_PATH`.

```sh
base=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
git show a9d72b53e57aee7d5900ce9d4f34eee2c1955c91:"$base/bt-dense/dag.py" | python3 -B -
python3 -B "$base/bt-review-six/controls.py"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$base/bt-review-six/Retained.lean"
```
