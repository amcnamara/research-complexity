# Shallow guards on the square HALF-CLIQUE schedule

**Confirmed under the stated law.** A single positive circuit of size $`O(J(S+1)+J^2)`$ works throughout each requested interval. The argument includes $`\gamma=1/N`$. The main issue at this endpoint is to keep the probability of an uncorrected guard below the advantage, even on the worst labelled input.

This checks [the pool proof](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/pool.md), its [switching estimate](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md) and the corresponding part of [the handback](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/result.md) for `sim-limit-shallow` at `9a99866c5e800af2857eca8ea9f3e911494447ee`. All 19 hashes, including the [result record](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/results/sim-limit-shallow.json), matched the default pin. The verdict excludes the other schedules, growing depth, converse, barriers and advantage ceiling.

The [first test and exposure](../../results/sim-check-pool.json) were frozen before disclosure. I had reviewed related intervals, layers, transfer, masks and splice arguments, including padding and positive thresholds. I tried a labelled sensitive edge, a guard reacting to the background, and a law with the entire advantage on rare costly draws. My independent proof counts paths in the full query tree, chooses one density for the whole law and uses only the two frozen continuations for each retained draw.

## Exact scope

A graph of order $t$ has $`\binom t2`$ labelled edge bits and threshold $`\lceil t/2\rceil`$. In a nonuniform DAG of unrestricted depth, each binary AND or OR and each unary NOT, even on an input, costs one. Constants, wires and fan-out are free. Positive means zero NOTs.

For every sufficiently large $v$ put $`V=v^2`$, $`N=\binom V2`$ and $`n=\binom v2`$. Assume at $V$ a finite input-independent law with polynomial mean binary size $S$ and at most one NOT per draw. The input of that NOT, called the guard, is increasing and has a positive unbounded-fan-in description of fixed depth and polynomial size, with common bounds over lengths and draws. On each word of weight from $`\lceil N/3\rceil`$ through $`\lfloor 2N/3\rfloor`$ the law succeeds with probability at least $`(1+\gamma)/2`$, where $`\gamma\ge1/N`$.

Fix any interval $`[a,a+d-1]\subseteq[0,n]`$ of integer weights with

```math
1\le d\le n+1,\qquad d-1\le N\gamma/2048,\qquad
J=\left\lceil 2^{16}(n+1)/\gamma^2\right\rceil .
```

We seek one exact circuit on all smaller words in this interval. Its behavior elsewhere is free.

## A restriction that works simultaneously

Use $`B=\lfloor V/4\rfloor`$ pool vertices and a disjoint clique of $`H=\lceil V/2\rceil-\lceil v/2\rceil`$ vertices joined completely to the pool. Isolate everyone else. For both parities, already at $`v\ge16`$ we have $`v\le B`$, $`H+B\le V`$ and

```math
N/3\le\binom H2+HB\le |x_{\rm large}|\le\binom{H+B}2\le2N/3 .
```

Choose a uniform $v$-subset $D$ of the pool to carry the data. Leave its internal edges live. Assign all other pool edges independently at a common density $`p\in[1/8,1/4]`$ specified below. Do this independently of the circuit draw.

Keep only backgrounds where every outside pool vertex has at most $`v/3`$ neighbours in $D$ and the outside pool graph has no clique larger than $`v/8`$. Uniformly in $p$ the rejection probability is at most

```math
B\exp(-v/72)+B^j4^{-\binom j2}=o(1),\qquad j=\lfloor v/8\rfloor+1 .
```

The first term uses [Hoeffding, Theorem 2](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf) with gap $`1/12`$. The second is a union bound. A pool clique meeting an outside vertex has at most $`v/3+v/8\lt\lceil v/2\rceil`$ vertices. Adding the fixed clique therefore preserves exactly the smaller answer for **all** live assignments. Label $D$ by an independent uniform vertex bijection last.

The success guarantee survives because for any one accepted embedding and data word the circuit still has the original law. For support estimates below, first use the product experiment and only then condition on acceptance, multiplying nonnegative bounds by at most two. Conditioning on a favorable circuit outcome would invalidate this reasoning.

## Why the guard simplifies

After fixing the join, clique and isolates, consider an individual guard on $`L=\binom B2`$ pool edges. A positive draw uses guard zero. A relevant edge is one whose flip changes the residual guard on some completion of the live bits. Write $X$ for their number inside $D$.

### Independent path bound for fixed depth

In a pool of $b$ vertices choose $`\ell`$ live vertices uniformly. For a signed DNF of constant literal width $`w\ge1`$ and any fixed integer $`s\ge2`$, the chance that its restriction needs a decision tree of vertex depth at least $s$ is $`O_{w,s}((\ell/b)^s)`$. Vertex depth counts distinct endpoints queried on a path. The constant is uniform over the number of terms and the density interval.

Build a tree **before** restricting. At each step take the first term still possible and query all its as yet unseen variables. Remove contradictions and repeated literals first. Stop on a true term or when none remain. Every nonempty block has conditional success probability at least $`8^{-w}`$ under independent bits. If $M$ is the number of queries on the random full input, then

```math
\Pr(M\ge m)\le (1-8^{-w})^{\lfloor(m-1)/w\rfloor}.
\qquad (1)
```

Now prune the tree by following the fixed answers. If a surviving path reaches $s$ live endpoints, take the prefix of the **original** path just through the first such crossing. Suppose the prefix has $m$ queries, with full product probability $q$ for those particular answers.

* Before the last query fewer than $s$ vertices occurred in live queries. Including that query, at most $`(s-1)^2+1\le s^2`$ answers are free. All other answers must match the restriction. For any such live set the conditional probability of compatibility is at most $`8^{s^2}q`$.
* Some $s$ of at most $`2m`$ touched vertices must be live. Each fixed set has inclusion probability at most $`(\ell/b)^s`$ by sampling without replacement. This counts endpoint sets, allowing incident edges to survive together.

At a given length the full prefix masses add to $`\Pr(M\ge m)`$. Hence the crossing probability is bounded by

```math
8^{s^2}(\ell/b)^s
\sum_{m\ge1}(2m)^s(1-8^{-w})^{\lfloor(m-1)/w\rfloor}.
\qquad (2)
```

The series converges by grouping into blocks of length $w$. A CNF follows by complementing the tree. The fixed widths make the constant finite. Summing over prefixes allows the surviving path to depend on the exposed bits.

Take common depth $`h\ge1`$ and gate bound $`V^A`$ with fixed $`A\ge1`$ for the auxiliary descriptions, increasing the fixed exponent if necessary. Choose a fixed integer $`s\ge8h(A+8)`$. Use successive uniform vertex sets of sizes $`B_i=\lfloor B V^{-i/(8h)}\rfloor`$ for $`0\le i\le h`$, assigning fresh exposed edges at density $p$. At stage $i$ each earlier child has a tree of vertex depth at most $s$ on success. Its accepting paths yield a DNF and its rejecting paths a CNF, each of literal width at most $`\binom s2`$. For an OR concatenate the DNFs, and for an AND concatenate the CNFs. Leaves already meet this bound. No tree grows under later fixings.

The ratio of successive sizes is $`O(V^{-1/(8h)})`$. Applying (2) conditionally and summing over gates costs failure probability $`O(V^{-8})`$. At $`U=B_h=\Theta(V^{7/8})`$ the output therefore has at most $`K=2^{\binom s2}`$ relevant edges on success, by counting all internal nodes of the resulting tree. Here $K$ is a constant. These trees only certify support and never enter the purchased circuit.

**Check against the pin.** The parent's block encoding also works for these fixed parameters. Earlier terms stay falsified by an original fixed edge or a restored answer. The first satisfied term identifies the next block, whose queries are precisely its unasked edges internal to the accumulated recorded vertices. Thus the extraneous completions can be summed without collisions for a fixed code. For $r$ removed vertices the live-set ratio is $`\binom b{\ell-r}/\binom b\ell\le(2\ell/b)^r`$. At most $`2s^2`$ forced answers cost a factor $`8^{2s^2}`$. With at most $`2^{9s^2}`$ codes and $`s\le r\le2s`$, this gives the pinned estimate (5) for the stated range.

### One common density and the last restriction

Finish the experiment by choosing $D$ uniformly inside the $U$ vertices and assigning the newly exposed edges at $p$. Nested uniform sampling is uniform. Given the nested sets, every nonlive edge received one independent bit of the same bias. Thus the final law is exactly the original single restriction to $D$.

Further assignments can only remove relevance. Two distinct relevant edges need at least three endpoints. Eleven need at least six. Among at most $`2K`$ candidate endpoints each specified $j$-set survives with probability at most $`(v/U)^j`$. Uniformly in the draw and $p$, before conditioning,

```math
\begin{aligned}
\mathbb E[X\, [X\ge2]]
 &\le O(nV^{-8})+K\binom{2K}3(v/U)^3=o(n/N),\\[0pt]
\Pr(X\gt10)
 &\le O(V^{-8})+\binom{2K}6(v/U)^6=o(1/N).
\end{aligned}
\qquad (3)
```

Indeed $`v/U=O(V^{-3/8})`$. The two thinning terms have exponents $`-9/8`$ and $`-9/4`$, respectively. Using only the parent’s weaker bound $`K\le V^{1/100}`$ also leaves both exponents strictly sufficient.

For the singleton case choose **one** density for the entire law. Let $`F(p)`$ be the expectation of the guard over both the independent draw and a fully sampled pool at density $p$. Its derivative is the expected number of pivotal pool edges. Indeed, give each edge its own probability. The expectation is multilinear and differentiating in one variable subtracts the expectation with that edge zero from the expectation with it one. Increasingness makes the difference exactly a pivotal probability. On the diagonal, sum over edges. This is [Russo's formula, Grimmett, Theorem 4.79](https://www.statslab.cam.ac.uk/~grg1000/books/pgs-rev3.pdf#page=85).

As $`0\le F\le1`$, the mean value theorem gives a common $`p\in(1/8,1/4)`$ with $`F'(p)\le8`$. This choice may depend on the law. It precedes the realized draw. Complete all live edges independently at that density just for the analysis. The completed graph and the draw are independent of $D$. If $`X=1`$, its sole relevant edge is pivotal on every completion. Thus

```math
\Pr(X=1)
\le\mathbb E[\text{number of live pivotal edges}]
=\frac nL F'(p)\le\frac{8n}{L}.
\qquad (4)
```

The pinned uniform density mixture gets the same bound by integrating the derivative. There is no appeal to low influence at an arbitrary prescribed density or to randomness in the smaller word.

Now condition on the good background. Since $`L/N\to1/16`$, (3)–(4) and the factor two give, eventually,

```math
M_0=\mathbb E[X\, [X\le10]]\le512n/N,\qquad
\delta=\Pr(X\gt10)=o(1/N)\le\gamma/4 .
\qquad (5)
```

These estimates hold for the joint experiment before the independent final labelling. The success guarantee holds separately at every image.

## Positive score and exact selection

Here is a direct alternative to buying a guard correction. Drop a sample with $`X\gt10`$ by giving it score zero. Otherwise let $T$ be its relevant set after labelling, $x$ the set of present data edges, $`u=|T\cap x|`$, and $y$ the original output. For the guard value $`g(Z)`$ at a subset $`Z\subseteq T`$ we can fix all inessential bits to zero. Let $`C_b(x)`$ denote the output with the NOT output fixed to $b$. Both continuations are positive. With no NOT use empty support and the original circuit for both.

For $`0\le k\le10`$ build the bit

```math
[u\ge k+1]\lor
\bigvee_{\substack{Z\subseteq T\\[0pt]|Z|=k}}
\left(\bigwedge_{i\in Z}x_i\ \land\ C_{1-g(Z)}(x)\right).
\qquad (6)
```

All support choices and guard table values depend only on the draw and embedding. The subscript chooses a fixed wire during construction. Below $k$ every conjunction fails. At $`u=k`$ the unique enabled subset is $`Z=T\cap x`$, so its continuation returns $y$. Above $k$ the first term suffices. The eleven bits therefore sum to $`u+y`$. All subset conjunctions can be shared, adding one input at a time. OR each into its cardinality threshold and gate it with its selected continuation for the other term. This takes at most $`4\cdot2^{10}`$ extra binary gates beyond two source copies. The shallow description never has to be implemented, even if it is much larger than the original draw.

The final bijection acts transitively on edges. Every labelled edge has inclusion probability $`M_0/n`$ in the retained support, with dropped supports treated as empty. No higher symmetry is needed. With $`t=|x|`$, the mean of (6) summed over $k$ is

```math
\Pr(y=1\mid x)-\Pr(y=1,\ X\gt10\mid x)+\lambda t,\qquad
\lambda=M_0/n .
```

The loss is between zero and $`\gamma/4`$ because the support is fixed before seeing $x$, regardless of any correlation with correctness. Also $`\lambda(d-1)\le512(d-1)/N\le\gamma/4`$. Thus every yes mean is at least $`\theta+\gamma/4`$ and every no mean at most $`\theta-\gamma/4`$ for $`\theta=1/2+\lambda a`$.

**Pinned score.** I also checked [the two raw cuts](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/tribes.md#what-the-raw-correction-pays-in-the-third-row). For guard $g$ they sum to $`(C_1\lor g)+(C_0\land g)=y+g`$. The added $`1+u-g`$ is increasing on the small support and has constant-size positive cuts. If the support is nonempty, $g$ is one at its top, so this helper is at most ten. For empty support or the large-support constant correction it is at most one. Twelve unary bits suffice. The extra mean on the tail now has a plus sign and range at most $`\delta`$. Its oscillation together with the linear term is at most $`\gamma/2`$, leaving the required gap.

### Fixing a list including its cost

Draw $J$ independent samples including independent embeddings. For either score use range $`[0,12]`$. By the same bounded-variable inequality, the probability that **some** word in the band has deviation above $`\gamma/8`$ is at most

```math
2^{n+1}\exp(-J\gamma^2/4608)\lt1/4 .
```

The bound covers both endpoints, all words on each layer, and $`d=1`$. The aggregate expected binary cost before the final threshold is $`O(J(S+1))`$. The chance of exceeding four times this expectation is at most $`1/4`$ by Markov, even when almost all advantage is carried by expensive circuits. No draw is filtered on its cost. Both requirements therefore hold for one fixed list.

For (6), test its integer sum against $`\lceil J\theta\rceil`$. The deviation still leaves strict slack on both sides. In the pinned version choose a threshold between the two empirical classes, or a constant if only one occurs. Counting at most $`12J`$ bits using the recurrence for at least $k$ among a prefix costs at most two positive gates per prefix and threshold, hence $`O(J^2)`$. The total charge follows. Since $`V=\Theta(n)`$, $`N=\Theta(n^2)`$ and $`J=O((n+1)N^2)`$, one polynomial degree suffices independently of the interval and length. The fixed nonuniform circuit has no remaining coins or real-valued gates.

## Verification and attribution

The following commands use Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-pool
python3 -B "$p/stress.py"
node graph/github_math.cjs "$p/review.md"
dir="$PWD/$p"
(cd ../math && for name in Prefix Density Score; do
  ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$dir/$name.lean" || exit 1
done)
```

* [Prefix.lean](Prefix.lean) checks the first crossing, the change in path probability and the finite prefix bound given the specified-set inclusion bound. [Density.lean](Density.lean) proves that one relevant edge is pivotal on every completion, charges it using edge marginals and obtains a common density under the derivative identity. [Score.lean](Score.lean) checks the exact padding inequalities, the alternative cuts, both raw bits together, mean load under equal marginals and the empirical threshold. The eleven reports use at most `propext`, `Classical.choice` and `Quot.sound`. The tree construction and its geometric tail, full restriction law, derivative identity, asymptotic estimates, gate accounting and concentration argument remain hand proofs.
* [stress.py](stress.py) checked 17,760 prefix instances with 7,698 first crossings and compared restricted paths against all outside assignments on five vertices. It tested 12,568 score rows and 252 rounding and margin cases. An initial submask loop skipped subsets in my test. It was fixed and checked against direct enumeration for all ten-bit masks.
* A separate finite control uses $`v=5`$, $`V=25`$. Give the exact positive clique DNF probability $`1/N`$ and split the remaining mass equally between a labelled guard and its complement. The pair cancels on every graph. The DNF alone costs more than four times the mean. For this small example use the safe condition of at most one neighbour at the sole outside pool vertex, since the asymptotic clique cutoff would reject it. All 1,024 data words on 36 backgrounds and the support weights of all 120 relabellings were checked. The exact mean meets the predicted margin on each word relative to its weight threshold. This is a finite control only.
* I replayed [pool.py](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/pool.py) and [switching.py](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.py) from the pin, including 7,581 monotone guards, 38,864 singleton cases, 119 exhaustive and 2,944 seeded bad paths. The six pinned reports in [Pool.lean](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/Pool.lean) and [Switching.lean](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/Switching.lean) also passed with the same axiom limits.

**Prior work.** [Beame's 1994 primer, Sections 3 and 4](https://users.cs.duke.edu/~reif/courses/complectures/Beame/SwitchingLemmaPrimer.pdf#page=8) and [Chen and Flum v1, Lemmas 4.4–4.5](https://arxiv.org/pdf/1606.08014v1#page=14) supply clique switching and its use in depth reduction. For fixed parameters their switching bound also suffices here. [Bodnár v2, Lemmas 4–5](https://arxiv.org/pdf/2401.12094v2#page=4) includes a one-sided approximation step. This proof uses exact restricted trees on success. The [earlier guard restriction](https://github.com/amcnamara/research-complexity/blob/f2f7757e934c7be460b6883a14b0e3aac6ca46a2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-guards/restriction.md) used a bounded certificate width on one side. The reviewed implication replaces that condition by fixed depth and polynomial description size with the specified larger graph and middle-third guarantee.

On 26 December 2026 I searched the shared programs, historical, semantic and academic indexes for shallow guard conversion, clique switching and vertex restrictions. Local historical vectors were stale. The S2AG CS v2 snapshot was dated 10 November 2026 with citing years from 2020, arXiv updates through 25 December and Crossref to arXiv through July. Reference and citation queries covered the preprint and DOI forms for Chen–Flum and Bodnár, the [conference](https://doi.org/10.4230/LIPIcs.MFCS.2016.27) and [journal](https://doi.org/10.1016/j.ic.2019.03.008) identifiers for Chen–Flum and [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830). The journal and Hoeffding identifiers lacked local matches. Citation coverage varied by identifier. Priority remains open.

**Decision for `obstruction`.** The square schedule and given pointwise law suffice for the asserted exact positive intervals. Ordinary polynomial HALF-CLIQUE size alone has yet to supply such laws with growing $`N\gamma`$. No assertion about the other parts of the parent result follows from this check.
