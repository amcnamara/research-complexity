# CHECK · Expected calls on subgraphs of a matching input

**Confirmed for the assigned implication.** The same choice $`H(y,z)=\mathrm{Maj}(P(y),g(y),z)`$ works for all the laws and all fixed errors in the question. On independent edge bits of an $`n\times n`$ board, let $P$ test perfect matching and let $`g(y)=[|y|\ge n^2-w]`$. For integer $`0\le w\lt n^2-n`$, put $`t=w/n\to\infty`$. With $A$ expected binary gates and $q$ expected calls, I obtain

```math
\ln(2+A+q)=o\big(\min(t,n^{1/16})\ln n\big)
\quad\Longrightarrow\quad q\ge\exp((1-o(1))t).
```

The law is finite, independent of the input and may know $H$. It computes $P$ with error at most a fixed $`\epsilon\lt1/2`$ at each input. Each draw is a nonuniform one-output DAG of binary AND and OR gates and calls, with free input nodes, constants and wires, arbitrary depth and sharing, and no NOTs. Each call sees any earlier wires as its $`n^2+1`$ arguments and returns just one bit. Only actual executions must satisfy $`y\subseteq x`$ for original input $x$. Count each binary gate and call once per draw.

I checked [sharp.md, (5)–(8)](https://github.com/amcnamara/research-complexity/blob/6d380690e222827e22bc510e9cd7ab659f780fb9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/sharp.md) and the needed [interface and lemmas](https://github.com/amcnamara/research-complexity/blob/6d380690e222827e22bc510e9cd7ab659f780fb9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md) from `neg-residual-subgraphs` at `6d380690e222827e22bc510e9cd7ab659f780fb9`. The [review record](../../results/neg-check-subgraphs.json) gives the default pin and the test frozen at 06:18:40 UTC on 26 December 2026. I had reviewed seven earlier claims in this run, including the fixed-template barrier and the one-shape Hall separator. I knew the related program and supervisor material and had no known exposure to this precise proof. After freezing I saw the supervisor's references to common completions and an optional oracle extension. This verdict concerns only the stated expected call bound.

## Which behavior is actually used?

Since $g$ and its complement cancel in a majority, $`H(y,\neg g(y))=P(y)`$ on every board. For an input permutation $\pi$, the threshold exceeds $n$, so the answer is $`z\land[y=\pi]`$. For a negative input $X$, the answer is $`z\land g(y)`$. These follow directly from the subgraph promise.

The two probes at $y=x$ with both choices of $z$ give the same pair `01` on a permutation and on a dense negative with $`g(X)=1`$. Also, freezing answers arbitrarily can break the subgraph promise. For a fixed permutation $\sigma$, the answer at $`(x\cap\sigma,1)`$ tests containment of $\sigma$. Copying that answer to every position of $\sigma$ and using zeros elsewhere gives a legal next board. Forcing the first answer to one can violate legality. I use no assumption about such hypothetical paths.

## A bound for one adaptive call

Here is my independent count for (6). Fix *any* assignment of cell sets $D(R)$ to partial permutations $R$ of size at most $k$, where $`k=o(t)`$ and $`k\ge1`$. Let $`s=(1-o(1))w`$. The event $E$ for a uniform permutation $\pi$ requires both conditions below.

1. Some $`R_0\subseteq\pi`$ of size at most $k$ satisfies $`|D(R_0)|\ge s`$.
2. Every $`R\subseteq\pi`$ of size at most $k$ satisfies $`\pi\cap D(R)=\varnothing`$.

### Fixed forbidden cells by random row order

Define $`H_m=\sum_{i=1}^m 1/i`$ and $`c_m=(m-H_m)/(m(m-1))`$ for $`m\ge2`$. A uniform permutation on any remaining square of side $`m\le n`$ avoids $v$ specified cells with probability at most $`\exp(-c_n v)`$.

To see this, fix an avoiding permutation and expose its rows in a uniformly random order. At the step with $j$ columns left let $b_j$ be the number forbidden in the current row among those columns. For a fixed order, the product $`\prod_j 1/(j-b_j)`$ is the probability of generating this permutation by choosing uniformly among still allowed columns and stopping on failure. These products sum to at most one over the avoiding permutations.

Each forbidden column of the current row is matched by a different row. Conditional on which row is current, it is still available with probability $`(j-1)/(m-1)`$. The current row is uniform. Consequently

```math
\mathbb E\ln\prod_j\frac{j}{j-b_j}
\ge \sum_j\frac{\mathbb E b_j}{j}
=\frac{v}{m(m-1)}\sum_{j=1}^m\frac{j-1}{j}
=c_m v .
```

Jensen and the sum bound give at most $`m!\exp(-c_m v)`$ avoiding permutations. Twice $c_m$ is the weighted average of $`1/j`$ with weights $`j-1`$ for $`2\le j\le m`$, so $`c_m\ge c_n`$. Sides zero and one are immediate. In particular $`n c_n\to1`$.

The pin instead uses [Brégman's theorem as stated by Radhakrishnan, p. 161](https://doi.org/10.1006/jcta.1996.2727). I checked the uniformity of its factorial increment bound. For $`2\le j\le\sqrt m`$, the numerator $`1-\ln(j)/(j-1)`$ is at least $`1-\ln 2`$. For larger $j$ it is $`1-o(1)`$ uniformly. Dividing by $j$ thus gives at least $`(1-o(1))/m`$ in either range.

### Reveal a random subset and weight by the remaining area

Reveal each row's pair independently with probability $`p=k/t`$ for large $n$. Write $J$ for the revealed matching. From $J$ alone, among $`R\subseteq J`$ of size at most $k$, select one maximizing the number of cells of $D(R)$ avoiding all endpoints of $J$. Break ties deterministically. Write $v(J)$ for the maximum and $B$ for avoidance of these selected residual cells. Conditional on $J$ alone the remaining bijection is uniform. The preceding estimate gives

```math
\mathbb E\left[{\bf1}_B\exp(c_n v(J))\right]\le1 .
```

Conversely, fix a permutation satisfying $E$ and one witness $R_0$. With probability at least $`p^k`$ the reveal includes this witness. At most $`2kn`$ cells are lost to its endpoints. Each other cell survives the remaining independent row decisions with probability at least $`(1-p)^2`$, since at most two pairs can remove it. Conditional on witness inclusion the expected maximum is therefore at least $`V_*=(1-p)^2(s-2kn)`$. Avoidance $B$ holds even if the selected subset differs from the witness, by condition 2. Jensen now gives

```math
\Pr(E)\,p^k\exp(c_n V_*)\le1,
\qquad
\Pr(E)\le\eta:=\exp\big(k\ln(t/k)-c_n V_*\big)
=\exp(-(1-o(1))t).
```

Indeed $`k\ln(t/k)=o(t)`$ and $`V_*/w\to1`$. The bound is uniform over assignments. In [Reveal.lean](Reveal.lean) the weight of a concrete partial matching $J$ is $`p^{|J|}(1-p)^{n-|J|}`$. Multiplying by its number of completions and summing over $J$ counts each full permutation with total weight one. The witness-dependent lower estimate is applied only after the upper estimate on unrestricted completions.

I also checked the pin's fixed sample size $`\ell=\lceil n\sqrt{k/t}\rceil`$. It has $`k=o(\ell)`$ and $`\ell=o(n)`$. Witness inclusion costs at most $`(k/2)\ln(t/k)+o(k)`$ in negative log probability. Conditional on inclusion, the expected further loss is at most $`2\ell|D(R_0)|/(n-k)`$. Markov's inequality doubles that loss with a factor two in the probability comparison. Both costs are negligible on the required scales.

**Why condition 2 matters.** If only the chosen witness had to be avoided, give each singleton edge its own independent uniform forbidden set of size $`s=\lfloor(n/2)\ln n\rfloor`$. Define larger labels by union. For fixed $\pi$, each of its $n$ singleton masks independently avoids $\pi$ with probability

```math
\frac{\binom{n^2-n}{s}}{\binom{n^2}{s}}
=\prod_{i=0}^{s-1}\left(1-\frac n{n^2-i}\right)
=n^{-1/2+o(1)} .
```

Thus some deterministic assignment satisfies the weakened event on a fraction tending to one. This tests the abstract counting lemma only. It does not realize these labels by a circuit.

## Passing from labels to actual evaluations

For a deterministic draw merge equal sources and let $G$ count nodes, including inputs and constants. Before sampling either test, attach an upward family $F$ of partial matchings of size at most $k$ to every node, representing zero on permutations. Write $[F]$ for the permutations containing a member. At each node close the initial family by repeatedly inserting an absent record and all legal supersets when a uniform permutation extending that record lies in $[F]$ with probability above $`1-n^{-10k}`$. Each insertion adds at most $`n^{-10k}`$ to the unconditional measure and there are at most $`n^{3k}`$ records.

For input $`x_{ij}`$, start with records pairing $i$ away from $j$. Constant zero gets every record and one gets none. AND takes union and OR takes intersection of the closed child families. At a call, take

```math
D(R)=\{e:R\in F_{y_e}\},\qquad
F_{\rm init}=F_z\cup\{R:|D(R)|\ge s\}.
```

This is upward, counting distinct argument positions even when they share a wire. Outside all closure errors and the events $E$ for individual calls, membership in a represented set implies actual value zero by induction. At a call, membership via $F_z$ forces zero on permutations. Otherwise there is a size witness. A one reply would force $`y=\pi`$. For **every** eligible $`R\subseteq\pi`$, the earlier labels force zeros on all of $D(R)$, hence condition 2 holds and we are in $E$. Reusing a reply never incurs a new exceptional event. With $q_C$ calls and output $C$,

```math
\Pr_\pi[\pi\in[F_{\rm out}]]
\le \Pr_\pi[C(\pi)=0]+G n^{-7k}+q_C\eta .
```

### The same completion across many wires

Draw independent uniform shores $U,V$ of sizes $k,k-1$ and let $X$ be complete except for $`U\times([n]\setminus V)`$. This is negative since the $k$ rows have only $`k-1`$ possible partners.

The [Hall closure lemma](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md#2-close-one-family-per-gate) bounds the number of minimal extensions of any fixed record by $`n^{3j/2}`$ at added size $j$. The file has the same SHA-256 digest as the [earlier reviewed source](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#closure-and-the-gate-count). This lemma applies to arbitrary closed labels, including the new calls. I checked the change of stopping rule in the [ordered sample argument](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#adaptive-paths-by-fixing-positions-first). For $`k\le n^{1/16}`$, take an integer cutoff $h$, $`d=2(h-1)`$, $`3d\lt k-1`$. Starting from an empty record inside $`U\times V`$, stop at membership or when no extension reaches the label. Otherwise propose a minimal extension and add its size to the running total. Fail upon reaching $h$. If still below $h$, query both endpoints of every proposed pair, skipping matched vertices and branching over unused partners. Every completed attempt leaves all named vertices paired.

For a fixed composition of total $j$, there are at most $`k^{4j}`$ schedules of positions in the two ordered samples for endpoints and answers. Order proposal edges canonically. Requiring only fresh positions, global minimality and legal replies avoids conditioning on the adaptive choice. At a stage of size $i$ the conditional probability of qualifying is at most $`n^{3i/2}(n-k+1)^{-2i}`$. Earlier values are already exposed and all new proposed positions are fresh. The first possible failure has total at least $h$, so summing over compositions costs at most $`\sum_{j\ge h}(8k^4/\sqrt n)^j\le2n^{-h/5}`$. Thus except with probability $`2G n^{-h/5}`$, all nodes have trees of depth at most $d$ on **the same** shores. No fixed ratio of $h$ to $k$ is needed.

Fix successful shores. Start with any legal record of size at most $d$ and complete uniformly to a matching $Q$ covering $V$. For any fixed tree with all leaves in its label, the chance $Q$ misses that label is at most

```math
\delta=\frac{d}{k-2d}.
```

Add a dummy column and pair it with the unmatched row. Conditional on the starting pairs and any reached path without a dummy reply, the unexposed bijection is uniform. At each of at most $d$ fresh questions there are at least $`k-2d`$ choices if the answer is unknown. Only a row question can hit the dummy. Otherwise the tree reaches a member contained in $Q$. This uses a separate marginal estimate for each tree under one distribution of completions.

By induction, every node zero on $X$ has only membership leaves. To disprove a purported no leaf, begin with its record. A missing input edge has row in $U$ and column outside $V$, so keep that row's partner or give it any free column. Constant zero is immediate. Steer one zero child for AND or both for OR using a common matching, reusing existing answers and adding fresh pairs when needed. Each path costs at most $d$ more pairs. At most $3d$ pairs suffice, so the smaller shore has room. The ending record extends the children's membership witnesses. The same reasoning handles a zero query bit.

At a zero call with $z=1$, more than $w$ data positions are zero on $X$. Their trees have only membership leaves. Averaging the preceding marginal estimate over these positions gives **one** completion $Q$ of the no leaf with $`|D(Q)|\ge(1-\delta)w`$. Set $`s=(1-\delta)w`$. The initial call label already admits $Q$, contradicting a no leaf. This reasoning tolerates perfectly correlated wires.

### Output and averaging

For every choice of shores, including failures, take a uniform completion from the empty record, then extend uniformly to a full permutation. The marginal permutation is uniform. Each permutation arises from $`k\binom nk`$ choices of the rows and omitted row, with $V$ and the partial matching then determined. This count uses no conditioning on the output. When the trees succeed and $C(X)=0$, the output label contains the partial matching with probability at least $`1-\delta`$. Hence

```math
\Pr_\pi[\pi\in[F_{\rm out}]]
\ge \Pr_X[C(X)=0]-2G n^{-h/5}-\delta .
```

Combine the two estimates and average over the input-independent law. Put $`G_*=n^2+2+A+q`$. Since pointwise error bounds the two mean error rates, we obtain

```math
1-2\epsilon\le \delta+2G_* n^{-h/5}+G_* n^{-7k}+q\eta .
```

All costs enter linearly. No simultaneous correctness of a draw or worst-case size bound was used.

Set $`M=\min(t,n^{1/16})`$, $`h=\lceil10+10\ln(G_*)/\ln n\rceil`$ and $`k=\lceil\sqrt{hM}\rceil`$. The premise gives $`h=o(M)`$ even including the input nodes. Then $`h=o(k)`$, $`k=o(M)`$ and $k$ diverges, so all size, depth and reveal conditions hold eventually. We have $`\delta=o(1)`$, $`G_* n^{-h/5}\le n^{-2}/G_*`$ and $`G_* n^{-7k}=o(1)`$. The fixed gap $`1-2\epsilon\gt0`$ now requires $`\ln q\ge (1-o(1))t`$.

This covers arbitrarily slow divergence of $t$ and the crossover at $`n^{1/16}`$. Along a subsequence with $`t=\Omega(n^{1/16}\ln n)`$, including $t$ near $n$, that conclusion contradicts the budget. The implication there rules out a qualifying law. I make no claim of attainability or of a lower bound after removing the total budget, the subgraph requirement or the one-bit interface.

## Verification limits and replay

* **Pinned formal coverage.** [Hole.lean](https://github.com/amcnamara/research-complexity/blob/6d380690e222827e22bc510e9cd7ab659f780fb9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/Hole.lean) proves the single-tree count `Hole.failure` and a half-fraction argument. [Avoid.lean](https://github.com/amcnamara/research-complexity/blob/6d380690e222827e22bc510e9cd7ab659f780fb9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/Avoid.lean) proves a discrete avoidance bound by transpositions. That estimate alone does not give the unit leading constant.
* **New formal coverage.** [SharpCompletion.lean](SharpCompletion.lean) imports exactly the pinned `Hole`. It proves the simultaneous fraction $`(k-3d)/(k-2d)`$ and the call step under the tree, label and threshold hypotheses. [Reveal.lean](Reveal.lean) proves the surviving-cell average, exponential comparison and double count under the witness inclusion, coverage and fixed-set bounds. All 16 printed axiom lists are subsets of `propext`, `Classical.choice` and `Quot.sound`. I ran Lean 4.19.0 with `--trust=0` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
* **By hand.** The fixed-set argument, realization of the weighted comparison, Hall estimates, construction of labels and trees, probability couplings, DAG induction and asymptotic conclusion remain mathematical deductions. The pinned proof uses the established Brégman inequality. The row-order calculation supplies the required bound directly. Neither proof uses a sparse-host hardness assumption.
* **Finite controls.** [controls.py](controls.py) checked 236,196 choices of threshold, input, subgraph and query bit at side three, 66,066 forbidden sets through side four and 133,920 completions at side six. For singleton masks based on transpositions at side five, 11 permutations had some avoided witness but only one avoided all relevant masks. The finite examples test identities outside the asymptotic range.

Run [replay.py](replay.py) from the repository root with a prepared Lake project using the indicated toolchain and dependency. It checks all four pinned digests, compiles the two pinned and two new Lean files and runs the finite controls.

```sh
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/replay.py /path/to/lake-project
```

## Comparison and priority

I checked the [fixed-mask estimate](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#how-often-can-a-sparse-mask-keep-a-permutation) as a comparison. The extra issue is selecting a residual forbidden set while retaining unconditional control of its unseen completion. [Radhakrishnan (1997)](https://doi.org/10.1006/jcta.1996.2727) gives the random-order entropy argument for the permanent. [Krajíček and Oliveira, v3, “Correctness and locality”](https://arxiv.org/pdf/1704.06241v3) quantify over separating oracle functions on specified rectangles. Here the same fixed function is queried adaptively on subgraphs. Their locality parameter is not an expected call count.

I searched shared program and historical records, the public index and web sources for monotone matching, local oracles, subgraph restrictions and permanent bounds. I checked reference and citation records for the permanent paper and both identifiers for the local-oracle and matching papers. The index includes S2AG CS from 10 November 2026, Crossref-to-arXiv links through July 2026 and arXiv metadata through 25 December 2026. Coverage is incomplete. Priority remains open.
