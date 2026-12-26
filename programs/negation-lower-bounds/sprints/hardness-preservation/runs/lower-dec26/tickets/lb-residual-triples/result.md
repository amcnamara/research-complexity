# Shared pairs do not enable a fixed exact K3 subtree at constant losing score

**RESIDUAL · candidate exclusion.** The answer is **no**. For every fixed subtree and polynomial size bound, at every sufficiently large length, if high words use constants and thresholds on induced triple counts, exact computation of the seed on the full cube forces the root score to vary on losers. This permits a different simple three-uniform hypergraph and integer quota at every position, arbitrary overlap and unrestricted positive outputs on low words.

The obstruction gives **one minimal winner and one maximal loser** at base score with all actual high answers ordered, assuming constant losing score. The intermediate result also permits simple hypergraphs of arbitrary fixed maximum edge size with all edges of size at least two. This excludes a class of local copies in the [residual investigation](https://github.com/amcnamara/research-complexity/blob/82b470f13ff888e15c822ac121649225d9c97688/programs/negation-lower-bounds/OBLIGATIONS.md). The lower bound on the negation budget is unchanged.

## The physical model

Keep [the assigned graph model](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/result.md#the-physical-model) with the high slots changed to triples. Use the seed from [Kardeş v1, §3 before (3)](https://arxiv.org/pdf/2612.00464v1#page=6) at the scale in [Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$. Write $m$ for the least prime at least $`(\log n)^2(\log\log n)^3`$ with binary logs. Keep the prescribed constants and rounding for $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$, $`s=\lceil k/2\rceil`$. For $`x\subseteq\mathbb F_m`$, $`h(x)=1`$ exactly when some polynomial of degree below $c$ has its image on $`1,\ldots,k`$ contained in $x$ and this image has at least $s$ distinct elements.

A fixed full subtree has $`B=2^\ell`$ bottom words and $`B-1`$ fresh words, each of length $m$. A single nonuniform positive DAG on $x$ supplies all of them. Charge each physical binary AND or OR once, at most $`n^A`$ altogether for fixed $A$, with unlimited depth, sharing, redesign and free fan-out, constants and wires. A leaf on word $y$ returns $`h(y)`$ and scores $`[|y|\ge s]`$. At a parent take majority of the two child answers and the fresh leaf answer. For the three corresponding scores the parent score is $`\max(0,s_1+s_2+s_3-1)`$. Denote the root answer and score by $`T,S`$.

Call a leaf high if its score is one on the empty input. Besides constants its positions have the form

```math
\left[\sum_{e\in H}\prod_{v\in e}[v\in x]\ge b\right],
\qquad H\subseteq\binom{\mathbb F_m}{3},\quad b\in\mathbb Z .
\qquad (23)
```

The model charges the binary gates implementing these functions. Even computing every high position separately needs only $`O_B(m^7)`$ binary positive gates by two ANDs per triple and unary counts up to the quota, treating trivial quotas as constants. The same accounting for maximum edge size $r$ is $`O_{B,r}(m^{2r+1})`$. The proof uses the **actual joint** size bound, regardless of implementation.

## How to compare answers when triples share a pair

Retaining one vertex of many triples through a common pair can leave every trial blocked by the same missing second vertex. Retaining the center of a link of disjoint pairs leaves independent trials. The proof makes the distinction locally at each stage.

1. [Choose the largest common set with many incident edges](links.md#choosing-the-common-vertices). For triples, take a qualifying pair before any singleton. The edges left after removing the core from its incident edges have small maximum degree. This restores concentration for the count completed by the background. A separate [incidence bound](links.md#few-induced-edges-on-the-witness) controls the count on the sparse witness.
2. [Handle a deleted point in the core](deletions.md). A lost pair costs two witness hits and one hit by an independently sampled list of possible holes. Only singleton steps require a rank charge. A slot protects at most one singleton, even when many pairs were taken first. Its necessity is tested in the **original** hypergraph. [The finite control](checks.md#testing-the-core-rules) shows why using the residual alone would fail.
3. [Assign different witnesses of one answer vector](comparison.md#one-losing-word-for-all-answers) to the observers. For each observer, its own witness has all its supplied bits dominated by one common loser. Since their answer vectors agree, any one of those witnesses suffices for every **answer**. Requiring the same witness for every supplied bit would be too strong, even for [two high words of triple tests](checks.md#actual-high-words-on-the-full-cube).

[Comparison (15)](comparison.md) permits each of a fixed number of observers an arbitrary increasing Boolean readout of at most $`m-\sigma k`$ slots, for any fixed $`\sigma\gt0`$. It imposes a polynomial size bound on a separate positive control $`g\le h`$. That control sets the score in the application below.

## The physical contradiction

Assume $`S(x)=d=S(\varnothing)`$ wherever $`h(x)=0`$. Then $`g=[S\gt d]`$ satisfies $`g\le h`$ on the entire cube. It has a polynomial positive DAG. In addition to the supplied gates, compute each leaf score by a unary counter in $`O(ms)`$ gates. Each internal score is bounded by the number of physical leaves below it. To test for score at least $`a\ge1`$, take an OR of conjunctions of three input score thresholds whose levels sum to at least $`a+1`$, allowing level zero. This costs $`O_B(1)`$ more gates in total. No evaluation of the seed is needed to compute $g$.

Every high leaf has at least $s$ ones fixed by monotonicity. Its actual answer is increasing in at most $`m-s`$ remaining slots. Use (15) with $`t=2B-1`$, $`\sigma=1/2`$, padding with zero answers at low leaves, and increase the exponent to cover the control. Minimize the resulting winner among its winning subsets and maximize the resulting loser among its losing supersets. The order of answers is preserved. Monotonicity keeps the smaller winner at base score, and all losers have that score by assumption. Thus

```math
h(P_*)=1,\quad h(N_*)=0,\quad S(P_*)=S(N_*)=d,\quad
F_j(P_*)\le F_j(N_*)\quad(1\le j\le t). \qquad (24)
```

At base score [one may erase all low answers](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). Indeed every passing node has positive score, inductively. In a proof selecting two passing inputs at each passing majority, using a low leaf strictly raises its score from zero. At a parent where the sum of base scores was positive, a strict increase persists. Where it was zero, the other passing input has positive score too, so a strict increase persists after subtraction. No score can decrease. Thus any acceptance at base score has a proof using only high leaves.

The same increasing expression on high answers therefore computes the root at both words. By (24), $`T(P_*)\le T(N_*)`$, contradicting $`T=h`$. This includes the case $`B=1`$.

## Two controls on the same seed leaves

**One prescribed image is easy.** Let $`I=\{1,\ldots,k\}`$ and $`f(x)=[I\subseteq x]`$. The identity polynomial shows $`f\le h`$. Choose a set $Z$ of size $s$ with $`h(Z)=0`$. Such a set exists for large lengths since a uniform set of size $s$ contains any fixed qualifying support with probability at most $`(s/m)^s`$ and $`m^c(s/m)^s=o(1)`$.

In every word put ones on $Z$ and repeat $f$ everywhere else. This is a permitted high word. The bit $f$ tests the induced count on all triples of $I$ at quota $`\binom{k}{3}`$, and one circuit with $`k-1`$ binary AND gates supplies every occurrence. Every actual leaf answers $f$ since it sees either $Z$ or the whole field. Consequently the root computes $f$ exactly with constant score $B$. Yet the translated image $`I+k`$ is a winner for $h$ where $f$ vanishes. The obstruction needs the full target. In particular the analogue of (15) for $f$ would already fail with control $`g=f`$.

**Ordering all supplied words can be impossible.** Take two child words with disjoint sets of $s$ fixed ones, possible eventually since $`2s\le m`$. At every unpinned position $i$ use quota one on all triples containing $i$. On every winner this gives exactly the raw bit at $i$ since $`s\ge3`$ eventually. On every word it gives at most that bit. Every coordinate is unpinned in at least one child. Joint domination of both supplied words would therefore force a loser to contain a winner. The children cost polynomial size under the same gate count as (23). The [finite trees](checks.md#actual-high-words-on-the-full-cube) test this distinction with the actual leaf answers.

## Boundary of the exclusion

The proof uses the fixed number of observers, one raw source and the lower bound of two on edge sizes in [the two-hit estimate (20)](comparison.md#two-hits-and-an-independent-list). It gives no recurrence for unrestricted positive positions or growing subtrees.

A specific obstacle to extending the argument to arbitrary nonnegative weights on triples is [estimate (2)](links.md#few-induced-edges-on-the-witness). Replacing the edge count there by total weight fails even for one heavy triple. Give $`\{0,1,2\}`$ weight $m$ and $m$ other distinct triples unit weight. Take $`W=\{1,\ldots,k\}`$, a qualifying image at large lengths. For every $`1\le a\le\lfloor k/4\rfloor`$ and $`1\le b\le\lfloor k/2\rfloor`$, the inverse map $`z\mapsto az+b`$ puts all three points into $W$. Thus at least half of the weight lies in the relabelled witness with probability $`\Omega(k^2/m^2)=\Omega(1/m)`$. The proposed substitution in (2) would give $`O(m^{-4/3})`$. This tests only that estimate. The next question is whether one can treat large individual weights separately while keeping the cost per observer in (20).

[Checks and attribution](checks.md) give the replay, the separate scopes of earlier reviews and the remaining hand arguments. Independent review of this candidate and priority remain open.
