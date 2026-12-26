# Adaptive NOT inputs on the square HALF-CLIQUE schedule

**Confirmed under the stated law.** For $`V=v^2`$ the sum $B$ in the question suffices. For each admissible interval there is one positive circuit of size $`O(m(S+1)+m^2)`$ that works throughout it. The pointwise premise at the larger length and the common depth and polynomial bounds are essential inputs to this verification. Producing such laws from ordinary polynomial size remains open.

**Source and scope.** I checked [the statement](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/result.md), [the per-level estimate](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/levels.md), [its depth reduction](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md) and [the restriction and score argument](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/reached.md) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. The default pin for `sim-limit-adaptive` includes 15 ticket files and the [parent result](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/results/sim-limit-adaptive.json). I read the revision with `git show` and verified all 16 hashes. The verdict is limited to the square implication with $B$. It excludes sharpness, converses, alternative schedules, an advantage ceiling and any claim about finding circuits.

**Independence.** The [frozen test and exposure](../../results/sim-check-adaptive.json) preceded disclosure. I had already reviewed the single-guard pool at the square schedule and six other tickets in this run. I knew the embedding, restrictions, transcript and score techniques. I challenged the selection of a rare sensitive test by prior answers and the possibility of an extra cost per prefix. The check below uses a single density, a list built from certificates of completed words and one positive score bit per sample. It avoids estimating which transcript changes can cause an output drop.

## Quantifiers

Use unrestricted-depth, nonuniform, single-output DAGs. Every binary AND or OR and every unary NOT including an input negation costs one. Constants, wires and fan-out are free. Positive means no NOT. HALF-CLIQUE at order $t$ has one variable per unordered labelled edge and threshold $`\lceil t/2\rceil`$.

For each sufficiently large $v$ take $`V=v^2`$, $`N=\binom V2`$ and $`n=\binom v2`$. At this $V$ use a finite law independent of the input with polynomial mean binary size $S$, at most $`q\ge1`$ NOTs per draw and polynomial $`2^q`$. On **each** word of weight from $`\lceil N/3\rceil`$ to $`\lfloor 2N/3\rfloor`$ require success at least $`(1+\gamma)/2`$, with $`\gamma\ge1/N`$. Only the larger length supplies these parameters.

Fix a topological NOT order for each draw. Write $`\tau(x)`$ for its NOT input bits, padded by zeros to length $q$. For every prefix $a$ of length $`i-1`$, fix the earlier NOT outputs to its complement. The next input $`g_{i,a}`$ has a positive unbounded-fan-in AND/OR description of depth at most the common fixed $`h\ge1`$. Include unreachable prefixes. The expected total description size is polynomial. Increase a fixed $`A\ge1`$ so that the mean number of gates including roots and padding is at most $`V^A`$. These descriptions serve only in the analysis. The actual binary continuation with fixed NOT outputs may have arbitrary depth.

For any requested integer interval of $`1\le d\le n+1`$ consecutive weights in $`[0,n]`$ put

```math
B=\sum_{i=1}^q\min\{2^{i-1},(\log_2 N)^{h-1}\},\qquad
m=\left\lceil 2^{16}(n+1)/\gamma^2\right\rceil .
```

I will obtain an admissible constant $c$ for $`(d-1)B\le cN\gamma`$. All choices of gates and the final list are nonuniform and fixed before the data word is given.

## A labelled pool

Take $`b=\lfloor V/4\rfloor`$ pool vertices and a disjoint clique of size $`H=\lceil V/2\rceil-\lceil v/2\rceil`$. Join every clique vertex to the pool and isolate the rest. Write $`L=\binom b2`$. The minimum and maximum possible numbers of large edges are $`\binom H2+Hb`$ and $`\binom{H+b}2`$. Divided by $N$ these tend to $`1/2`$ and $`9/16`$, both strictly inside the promise.

Choose a uniform set of $v$ pool vertices. Its $n$ internal positions are live. Fix every other pool edge independently at one density $`p\in[1/8,1/4]`$ chosen below. Accept only if each exterior pool vertex has at most $`v/3`$ live-set neighbours and the exterior pool graph has no clique larger than $`v/8`$. The rejection probability is at most

```math
b\exp(-v/72)+b^j4^{-\binom j2}=o(1),\qquad j=\lfloor v/8\rfloor+1 .
```

This follows from [Hoeffding's inequality](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf) at distance $`v/12`$ and a union bound. A pool clique meeting the exterior has size at most $`v/3+v/8\lt\lceil v/2\rceil`$. Every accepted embedding therefore preserves the answer simultaneously on the whole small cube. Apply a uniform vertex bijection to label the live set last.

The circuit draw remains independent of this conditioning. For each fixed data word every accepted image still receives the original pointwise success guarantee. In estimates of nonnegative costs or probabilities we work before conditioning and apply a factor of at most two afterwards.

## First differences and adaptive selection

Work on the $L$ pool bits after the deterministic substitutions. Let $`I_i(p)`$ sum over positions $e$ the probability that setting $e$ to zero and one gives transcripts **first differing** at $i$. Average over the original law and independent other bits of bias $p$. Put $`J_i=\int_{1/8}^{1/4} I_i(p)\,dp`$.

**The adverse case.** Read $r$ literals into NOTs, then query $`y\lor\bigvee_{j=1}^r(x_j\land\neg x_j)`$ at another NOT. With the earlier outputs fixed, the last test is the OR of $y$ and all previously observed zero positions. At the all-zero prefix its expected number of sensitive positions on that conditional input is $`1+r(1-p)`$. Yet only $y$ can give a first change here. The conditional sensitivity of a selected test can therefore exceed the contribution that needs to be counted. This example already has depth-one frozen descriptions.

**Bound from the prefixes.** Give the pool edges independent uniform arrival times in $`[0,1]`$. Conditional on the arrival time of $e$, the earlier positions have exactly the required product law. Thus $`J_i`$ is the mean number of first changes at level $i$ in the indicated time interval. Each such step changes the same frozen test across its endpoints from zero to one. Two steps with the same prefix would require the same increasing test to do that twice along one chain. Hence $`J_i\le 2^{i-1}`$.

**Bound from depth.** Independently retain each edge variable with probability $`\lambda`$, fixing nonretained variables at bias $p$. Denote the residual first-change sum, using bias $p$ again, by $`I_i^\rho(p)`$. Completing the free bits gives

```math
\mathbb E I_i^\rho(p)=\lambda I_i(p).
```

For each edge this follows by conditioning only on its survival. The other completed bits still have product law, and the event compares the same two transcripts. This identity is unconditional, including restrictions on which simplification fails.

For $`h=1`$ use $`\lambda=1`$ and width $`w=1`$. For $`h\ge2`$ put $`w=\lceil(A+20)\log_2 V\rceil`$. I used [Håstad's switching bound in Rossman, Lemma 4.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) for a single DNF or CNF of width $t$. Under a fair restriction of retention $z$, failure to get decision depth below $w$ has probability at most $`(5zt)^w`$.

To use this at bias $p$, set $`\theta=1/(1000t)`$. Independently mark each variable eligible with probability $`u=\theta+2p(1-\theta)`$, fixing the others to zero. On eligible variables use a fair restriction of retention $`z=\theta/u`$. A variable is free with probability $`\theta`$ and fixed high with probability $`p(1-\theta)`$. Since $`u\ge1/4`$, failure costs at most $`50^{-w}`$. Conditioning on eligibility can only reduce the original width.

Apply this with $`t=1`$ at the first gate level and $`t=w`$ at each further level through $`h-1`$. Each resulting decision tree supplies both a DNF from accepting paths and a CNF from rejecting paths. Use the former under OR and the latter under AND. Shorter paths can keep their descriptions. Use one common restriction at each stage and sample all stages even on failure. On draws of total description size at most $`V^{A+6}`$, union over the gates after each previous success. The larger draws cost at most $`V^{-6}`$ by Markov. Thus except with probability at most $`2V^{-6}`$ eventually, all final tests are simultaneously DNFs or CNFs of width at most $w$. The total retention for $`h\ge2`$ is

```math
\lambda=1000^{1-h}w^{2-h}.
```

This derivation uses no switching bound for a whole adaptive path. The parent's single-test use of [the encoding in (14)](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md#switching-along-the-path) gives the same scale. In that use the recorded positions suffice to recover each queried block, since earlier terms stay falsified by fixed or already restored values.

Fix a successful restriction. Choose a DNF or CNF description for each final test before examining the endpoints. A first difference at $i$ has a common prefix, so it uses the same test at both endpoints. Charge the endpoint satisfying the DNF or falsifying the CNF. At a given word every charge at this level hits **one and the same** satisfied term or falsified clause chosen there. Indeed changing a bit outside this certificate would preserve its value. This works even with signed literals in the residual descriptions. The number of charges at the word is at most $w$.

For each pair the product mass on the other bits is the sum of the endpoint masses. This is at most eight times the mass of the chosen endpoint, since $`\min(p,1-p)\ge1/8`$. Thus $`I_i^\rho(p)\le8w`$ on success, and the trivial bound is $L$ on failure. Consequently

```math
\lambda I_i(p)\le 8w+2LV^{-6},\qquad
J_i\le\min\{2^{i-1},C(\log_2 N)^{h-1}\}.
```

Take a common $`C\ge1`$ depending only on the fixed bounds. This includes the depth-one case without any simplification. Summing gives $`\sum_i J_i\le CB`$. The finite law gives continuous polynomials in $p$, so choose one density in the interval with $`\sum_i I_i(p)\le8CB`$. Fix it for the whole law before drawing any circuit. This step uses the pointwise premise uniformly over the admissible images.

## From the pool to a small transcript support

The independent edge restrictions above were used only to estimate the first differences. In the actual embedding the live edges share vertices. First thin the $b$ pool vertices to a uniform set of size $`U=\lfloor bV^{-1/8}\rfloor`$. Expose edges leaving this set at bias $p$. Later take the $v$-set uniformly inside it. The nested choices and independent fixed bits give exactly the desired pool experiment.

**First thinning.** Use [the clique estimate](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md#iteration-and-the-support-bound) as in [the earlier square review](https://github.com/amcnamara/research-complexity/blob/d0748d37d2458c2cdd48a54521a6183d91b69628/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-pool/review.md). For completeness, the fixed-depth specialization here applies to **all frozen tests** together. Pick a fixed integer $`s\ge 32(A+16)h`$. Thin in $h$ stages to sizes $`\lfloor bV^{-i/(8h)}\rfloor`$ for $`1\le i\le h`$. Each ratio is $`O(V^{-1/(8h)})`$. A tree querying at most $s$ distinct endpoints per path gives a DNF and a CNF of vertex width at most $s$.

At level $i$ concatenate the appropriate child descriptions. [Chen and Flum, Lemma 4.4](https://arxiv.org/pdf/1606.08014v1#page=14) gives failure $`O_s(V^{-s/(8h)})`$ per gate for vertex depth $s$, also for CNFs by complementing the formula. The clause width and depth parameters are fixed, $`p\ge1/8`$, and the live ratio tends to zero, meeting the small-ratio proviso. The cited earlier check also supplies an independent path proof for fixed parameters. Sum over at most $`V^{A+6}`$ gates after each earlier success and charge the remaining probability by Markov. Except with probability at most $`2V^{-6}`$, each frozen test has at most $`K=2^{\binom s2}`$ relevant edges by counting tree nodes after eliminating repeated queries. Here $K$ is a constant. No independence between test failures is used.

**A second way to handle adaptivity.** Fix a successful first thinning and a draw. On the remaining pool write $F$ for the full transcript. At every word $x$ take the union $`P(x)`$ of the supports of the tests actually visited. Agreement there forces the same entire transcript by induction from the first test. Thus $`|P(x)|\le qK`$ is a certificate bound even if the union over all prefixes is large.

Complete the remaining pool first with an independent word $z$ of bias $p$, then erase the edges $D$ of the final $v$-set. This order has the same distribution. Let $T$ be the support of the transcript on that restricted cube, meaning the coordinates whose flip changes it somewhere. Write $`X=|T|`$.

Form a list without knowing $D$. Start at the empty set. From a set $A'$ of $l$ positions, inspect $`P(x)`$ for all $`2^l`$ words equal to $z$ outside $A'$. Extend by any one coordinate in these certificates. Duplicates can be ignored.

If $`A'\subseteq D`$ and $`l\lt X`$, some extension adds a fresh coordinate in $D$. Otherwise every restricted input agrees on a certificate with the word equal to it on $A'$ and equal to $z$ elsewhere. Indeed every tested certificate would avoid $`D\setminus A'`$. This would make the transcript depend only on $A'$, a contradiction. The extension can itself be irrelevant. What matters is that the process can find $j$ distinct live positions whenever $`X\ge j`$.

At step $j$ there are at most $`2^{j(j-1)/2}(qK)^j`$ candidate sets. Each fixed set involving $r$ endpoints has probability at most $`(v/U)^r`$ of surviving. Two distinct edges need three vertices, and eleven need six. With $`q=O(\log V)`$ and $`v/U=O(V^{-3/8})`$, before conditioning we get

```math
\begin{aligned}
\Pr(X\ge2)&\le 2V^{-6}+O((qK)^2V^{-9/8})=o(n/N),\\[0pt]
\Pr(X\gt10)&\le 2V^{-6}+O((qK)^{11}V^{-9/4})=o(1/N).
\end{aligned}
```

**Singletons.** If $`X=1`$, the unique coordinate changes the transcript on every completion. The full pool completion has product law independent of the final vertex set, since all exposed and erased bits used the same density. Each position is live with probability $`n/L`$. Thus, still before conditioning,

```math
\Pr(X=1)\le\mathbb E[\text{live positions changing the transcript at the completion}]
=\frac nL\sum_i I_i(p)\le 8CB\,\frac nL .
```

Now condition the embedding on acceptance. Discard a draw with $`X\gt10`$ by returning zero and setting its charged set to empty. For all others charge $T$ itself. Call the resulting set $T'$ and the discard probability $`\delta`$. The support and discard decision precede the final vertex labelling. Since $`L/N\to1/16`$, $`n/N=\Theta(V^{-1})`$ and $`B\ge1`$, eventually

```math
\delta=o(1/N)\le\gamma/4,\qquad
M=\mathbb E|T'|\le 2\big(8CBn/L+10\Pr_{\rm before}(X\ge2)\big)
\le 1024CB\,n/N .
```

This bound uses all first changes. In particular the assigned implication does not need the sharper notion of possible drops in the parent.

## One binary circuit copy per sampled bit

On a retained draw let $`u=|x\cap T'|`$ and let $y$ be the answer of the draw after embedding. Use $`u=y=0`$ on discarded draws. Sample $j$ uniformly from zero through ten and build one bit

```math
Z_j=[u+y\ge j+1]=[u\ge j+1]\lor([u\ge j]\land D_j).
```

Only at $`u=j`$ must $`D_j`$ give the true answer. For every subset $a$ of $T'$ of size $j$, precompute the entire NOT output word when precisely $a$ is high in $T'$. Other positions do not affect this word. Build the positive monomial for $`a\subseteq x`$. Each NOT output is replaced by the OR of those monomials for which its precomputed value is one. At $`u=j`$ exactly one monomial holds. All replacements are therefore correct at once. Keeping just the original binary gates with these controls gives $`D_j`$. Outside the slice the two weight thresholds enforce the identity. Empty AND and OR are constants. No complement of the data is supplied.

For binary size $`s'`$ there are at most $`2s'+1`$ uses of former NOT outputs that need controls, counting the final output. Even if NOTs feed other NOTs, the precomputed controls replace them directly. The monomials and the thresholds on at most ten variables have constant cost and each used control requires at most $`2^{10}`$ OR gates. The positive bit costs $`O(s'+1)`$ with one copy of the binary body. No auxiliary guard description is purchased. The mean cost is $`O(S+1)`$ even if circuit size and the support event are correlated.

Let $`P_x`$ be the original acceptance probability averaged over accepted embeddings and the draw at data word $x$. Returning zero on discarded draws subtracts $`e_x\in[0,\delta]`$. The label permutation sends each fixed live edge to a uniform data edge, sufficient by linearity even for intersecting edges. Since precisely $`u+y`$ of the eleven choices of $j$ return one,

```math
11\mathbb E Z_j(x)=P_x-e_x+M|x|/n .
```

Take $`c=1/(4096C)`$. For any yes word $x$ and no word $z$ in the same interval the pointwise assumption gives $`P_x-P_z\ge\gamma`$. Thus

```math
11(\mathbb E Z_j(x)-\mathbb E Z_j(z))
\ge\gamma-\delta-M(d-1)/n\ge\gamma/2 .
```

The width charge vanishes for $`d=1`$ and uses exactly the span $`d-1`$ even at the endpoints zero and $n$. For $m$ independent sampled bits, Hoeffding and a union bound give failure probability at most

```math
2^{n+1}\exp\left(-2m(\gamma/88)^2\right)
\le\exp\left((n+1)(\ln 2-2^{17}/88^2)\right)\lt1/4
```

for simultaneous accuracy $`\gamma/88`$ on the whole interval. Markov gives probability at most $`1/4`$ of exceeding four times the mean total gate cost. Fix a list meeting both conditions. The empirical gap is at least $`\gamma/44`$. Choose an integer threshold strictly above the maximum no count and at most the minimum yes count. If one label is absent, use its opposite constant. A prefix count table tests the threshold in $`O(m^2)`$ binary gates by the recurrence $`A_{i,k}=A_{i-1,k}\lor(Z_i\land A_{i-1,k-1})`$ with constant boundaries, where $`Z_i`$ now denotes sample $i$.

The resulting positive circuit has size $`O(m(S+1)+m^2)`$. Neither the density nor the acceptance probabilities are arithmetic inputs to that circuit. The lower endpoint $`\gamma=1/N`$ still allows the tail estimate and keeps $m$ polynomial.

## Cross-check against the pinned route

The [parent's second thinning and correction](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/reached.md#reached-transitions-only) also suffice for this implication. Expanding one actual transcript bit as a union over prefixes adds at most two gate levels beyond the signed frozen descriptions. Dualizing a shared gate needs at most one more version of that gate. The polynomial number of prefixes therefore preserves the polynomial mean bound. On success the intermediate support is at most $`qV^{1/100}`$. Its eleven-edge tail has exponent $`11/100-18/8=-2.14`$ apart from logarithms, strictly sufficient at $`\gamma=1/N`$.

In the parent's charge for a possible drop, fixing the other at most nine relevant bits of its witness has probability at least $`8^{-9}`$. This reproduces the ordered transcript pair, which is all the charge needs. It need not reproduce the output drop. At equal charged weight the included patterns agree on the charged set, so increasing other positions preserves the required output implication. This validates the upper-bound use of the charge. The scope here requires only the bound by total first changes.

## Checks and attribution

Run from the repository root. The second command takes a Lean 4.19.0 project with built dependencies including Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-adaptive
python3 -B "$dir/stress.py"
sh "$dir/check-lean.sh" ../math
```

* [Boundary.lean](Boundary.lean) injects first changes on a chain into distinct prefix names. It bounds the weighted mass of incident first changes under arbitrary node selection, mixed certificate sides and a neighbour mass ratio at most seven.
* [Exposure.lean](Exposure.lean) proves the extension step, the list size recurrence and the existence of a listed live set of the requested size from word-dependent certificates.
* [Slice.lean](Slice.lean) proves exact controls on the selected slice, monotonicity, the number of successful thresholds among eleven and the final strict separation given the error bounds.

All ten axiom reports passed with [the replay script](check-lean.sh) at trust zero and use only `propext`, `Quot.sound` and where needed `Classical.choice`. I also reran the relevant parent [Level.lean](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/Level.lean) and [Reached.lean](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/Reached.lean) at that toolchain. Formal coverage is local. The distribution identities, switching, graph embedding, asymptotic estimates, physical wiring and probabilistic existence of the final circuit are hand arguments.

[Independent stress tests](stress.py) optimize the final-level first-change mass over all adaptive choices from a finite menu on four variables. The recursion splits a prefix region into both answer sets. Only pairs internal to a region can first change there. For each menu it finds the following exact numerator triples for levels one through three. Every entry in a row has the same denominator.

| Width bound | Tests per node | Bias | Numerators | Denominator |
|---|---:|---:|---|---:|
| 1 | 28 | 1/4 | 108, 114, 120 | 64 |
| 1 | 28 | 1/8 | 1372, 1386, 1400 | 512 |
| 2 | 164 | 1/4 | 108, 144, 144 | 64 |
| 2 | 164 | 1/8 | 1372, 1456, 1456 | 512 |

The menus contain all distinct truth tables of positive DNFs or CNFs of at most the indicated width. The optimization uses the mass of each pair on its other three coordinates. These tests allow arbitrary selection at the nodes, a relaxation of the actual circuit model. A second replay uses six concrete circuits on six edges. It compares integrated first differences to 4,320 chain orders by exact rational arithmetic. It checks 1,734 restrictions, 1,220,736 individual score rows and 4,412 list extension steps including 40 choices of irrelevant live coordinates. All 4,096 support and input pairs on four vertices passed the labelling average. The pinned [level](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/level.py), [reached](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/reached.py) and [switching](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/switching.py) scripts also passed, including 1,536 chain checks, 1,313,856 cuts and 62,192 successful decodes respectively.

**Priority remains open.** [Amireddy, Jayasurya and Sarma, v1, Theorems 1.1 and 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) give the connection to alternation and the monotone decision tree for a circuit with negations. [Boppana](https://doi.org/10.1016/S0020-0190(97)00131-2) gives the sensitivity scale for an individual bounded-depth circuit. The distinction here is the first change of a selected test, integrated over the density range and transferred to one exact circuit under the stated law.

On 26 December 2026 I used the shared index, lexical and semantic search, Lean matches and academic metadata on monotone queries, bounded-depth sensitivity and clique restrictions. Coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 with updates through 25 December, and Crossref to arXiv through July 2026. Some local vectors were stale. Two broad text queries hit the local spill limit. I used title search, direct primary texts and identifier checks. Citation and reference searches included the preprints and [conference](https://doi.org/10.1007/978-3-030-58150-3_23) or [journal](https://doi.org/10.1016/j.ic.2019.03.008) identifiers where available. Reference coverage was sparse and the latter DOI did not resolve locally. The theorem locators above refer to the cited versions.

For [the obstruction question](../../../../../../OBLIGATIONS.md) the missing step is to supply laws whose advantage pays the displayed charge at the desired width, or to bypass this representation. The verified implication alone puts no necessity condition on a redesigned circuit.
