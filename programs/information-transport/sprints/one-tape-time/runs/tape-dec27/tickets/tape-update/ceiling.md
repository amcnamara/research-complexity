# Limits of predicting a block from a bounded view

The [motion proof](motion.md) first uses geometry to constrain fast runs. It then uses only the number of possible local views and the maximum length of a list attached to each view. How much time could this second step ever certify? For the precise relaxation below the answer is at most input length plus squared log catalogue size. A sharper bound has matching examples even with a single delayed decision.

## What the method retains

Let $Z$ be any nonempty subset of binary words of length $N\ge1$, and $`K=\lceil\log_2|Z|\rceil`$. Use fixed, pairwise disjoint intervals of input positions, in order. They need not cover the input. For interval $i$ fix integers

* $`r_i\ge1`$ for its length in bits,
* $`c_i\ge0`$ for the bits available to name a view,
* $`0\le w_i\le c_i`$ for the moves charged on a miss, and
* $`B_i`$ for the number of distinct words permitted in a list. Require $`B_i\ge\max_p |Z_p|`$ where $`Z_p`$ denotes all words of $Z$ with prefix $p$ just before interval $i$.

A predictor maps the entire past $p$ arbitrarily to one of $`2^{c_i}`$ names, each with a list of at most $`B_i`$ possible $`r_i`$-bit words. It misses when the actual next block is absent. Names and lists may be redesigned independently at every cut. Define the score of an input as the sum of the weights of its misses.

The proof method under test must force a score for **every** such predictor, possibly with a different hard input for each. This includes arguments proving a positive tail probability under a common distribution. It discards constraints on how a machine produces the view, relations between views, and any structure of the lists beyond their sizes. The upper bounds below construct predictors only. They supply no fast machine.

**Why the motion proof fits.** Restrict its support to good payloads, before testing the local views. Then $`|Z_p|\le 2^{R/32}`$ at every round. Use $`B_i=2^{R/8}`$, $`c_i=\lfloor D/16\rfloor`$ and $`w_i=W`$ at all $k$ cuts for sufficiently large parameters. This allows even more views than the machine has. The union bound and conditional prediction proof still work since $`D/16\lt (7/32)dR`$ with a linear margin. The real motion dominates the score. If $`T\ge kW`$ this is immediate. Otherwise every round with fewer than $W$ moves has a qualifying radius by averaging through halt and is a hit. Thus every miss in this case charges a separate interval.

In particular there is a whole tree of hard continuations. Choose one payload outside the bad sets and with distinct rows, possible since the duplicate probability is at most $`d^2 2^{-R}`$. At each node, more than $`3d/4`$ different next rows miss its list. Keep all those edges recursively. Every leaf is accepted and every such run costs at least $`kW`$ moves after the common prefix. The tree can depend on the machine. For example, take $`k=\lfloor\sqrt{L/H}\rfloor`$ at $`S=n^2`$ or any fixed exponential threshold exponent strictly between zero and one, using the notation of the motion proof. Here the entire suffix has $`o(S\log S)`$ bits but forces $`\omega(S\log S)`$ moves.

## A predictor that works on every word

There is a single choice of predictor with the following simultaneous upper bounds on **every** input in $Z$, writing $C$ for its score and using binary logarithms.

```math
\begin{aligned}
C &\le N+K^2 ,\\[0pt]
C &\le tN+K\min\left(\frac K{\log t},\sqrt{\frac{2N}{\log t}}\right)
\qquad(t\ge 2),\\[0pt]
C &= O\left(N+K\sqrt{\frac{N}{\log(2+K/\sqrt N)}}\right).
\end{aligned}
```

There is no need to evaluate these predictors efficiently. At each cut use these rules in order.

1. If $`c_i\ge K`$, assign a distinct name to each live prefix. Its list can contain all the possible next blocks by the hypothesis on $`B_i`$. If $`B_i\ge2^{r_i}`$, a single universal list suffices instead.
2. If $`c_i\lt r_i`$, use any list. The price is bounded by the input length of the interval.
3. Otherwise put $`q_i=\lfloor c_i/r_i\rfloor`$. Rank the next blocks by the number of compatible full words in $`Z_p`$, breaking ties lexicographically. Name the top $`q_i`$ live blocks by concatenating them, padding with copies of the first if necessary. This uses at most $`c_i`$ bits. Decode by taking the set of entries. No realized list exceeds $`B_i`$. Unused names may have empty lists.

If the third rule misses, every predicted block has at least as many extensions as the actual one. The logarithm of the number of live words drops by at least $`\log(q_i+1)\ge1`$. It never increases between intervals. Hence there are at most $K$ such misses, each of weight below $K$. Together with the second rule this proves the first inequality, including singleton support.

For the refinement consider only misses of weight $`w_i\gt t r_i`$. These must use rule 3 and cost a drop of at least $`\log t`$. If there are $m$ of them, $`m\log t\le K`$. Just before the $j$-th of these misses, the log number of live words is at least $`(m-j+1)\log t`$. But it is strictly below $`r_i`$ because $`|Z_p|\le B_i\lt 2^{r_i}`$. Disjointness now gives

```math
N\ \ge\ \tfrac12 m(m+1)\log t .
```

The remaining misses cost at most $`tN`$ in total. This proves the second bound. Use $`t=\max(2,\sqrt{K/\sqrt N})`$ for the last one. For $`u=K/\sqrt N\gt4`$, $`\log t`$ is comparable to $`\log(2+u)`$ and $`\sqrt u=O(u/\sqrt{\log(2+u)})`$. For smaller $u$ the bound is linear.

**Consequence for exact MCSP.** Every supported YES family has $`K=O(S\log S)`$ here. At every fixed $`0\lt\mu\lt1/2`$ and $`S=\lfloor N^\mu\rfloor`$, $`K^2=o(N)`$. Thus a proof using only this score cannot force superlinear total time at those thresholds. This says nothing against methods controlling more than the relaxed lists. In particular it does not apply to general simultaneous splicing.

## Matching examples for the refined bound

For integers $`m\to\infty`$ and $`\sqrt m\le d\le m`$, take

```math
R=256m\lceil\log d\rceil,\quad D=dR,\quad N=(d+m)R .
```

Here $Z$ consists exactly of an unrestricted $d$-row binary payload followed by $m$ rows, each a copy of any payload row. Use $`B_i=2^{R/8}`$, $`c_i=\lfloor D/16\rfloor`$, $`w_i=\lfloor D/128\rfloor`$ on the $m$ suffix rows. After the payload there are at most $`d^m\le2^{R/256}`$ continuations. The same union bound over $`m2^{c_i}`$ lists shows that for **any** predictor, a uniform payload except with probability $`2^{-\Omega(D)}`$ has fewer than $`d/4`$ hits on each list. Choosing independent uniform indices as in the motion proof forces score $`\Omega(mD)`$ with probability tending to one.

Here $`D\le K\le D+\lceil m\log d\rceil`$ and $`N=\Theta(m^2\log d)`$. Thus $`K/\sqrt N=\Theta(d\sqrt{\log d})`$ and the refined bound is $`O(mD)`$. This proves tightness in order on this range. It concerns the score. An upper bound on the physical runtime is a separate question.

The physical argument also applies to exact decision of this family on the indicated fixed lengths, with one answer and arbitrary preprocessing of the payload. All payloads are good. Use the actual $W$ from the motion proof in place of the displayed weight. Its record count still works since $`\log(C_M(mR+1))\le 5\log d`$ eventually, and $`\log(W(m+1))=O(\log d)`$. Thus $`\Omega_M(mD)`$ moves are necessary on the same law. This is a family of membership problems with the split supplied, with no need to infer a unique split from the length.

## If the list covers only possible next blocks

Relax the capacity hypothesis to allow $`B_i`$ as small as the maximum number of distinct next blocks over live prefixes, regardless of the number of later continuations. Rules 1 and 3 still fit. The same logarithmic drops imply

```math
C\le N+K^2,\qquad C\le tN+K^2/\log t\quad(t\ge 2),\qquad
C=O\left(N+\frac{K^2}{\log(2+K^2/N)}\right).
```

For the last bound take $`t=\max(2,K/\sqrt N)`$. With $`u=K^2/N\gt4`$, the two terms become $`N\sqrt u`$ and $`2Nu/\log u`$. The additional inequality comparing $`r_i`$ with all remaining uncertainty need no longer hold.

To see the difference, use the same copies with $`\sqrt m\le d\le m`$ and instead take

```math
R=256\left\lceil m(\log d)/d\right\rceil,\qquad D=dR,\qquad N=(d+m)R .
```

Keep the same formulas for the list cap, name length and score weight. Each node has at most $d$ immediate options and $`d\le2^{R/8}`$. The uniform payload argument for the **score** is unchanged. But now $`K=\Theta(m\log d)`$, $`N=\Theta(m^2(\log d)/d)`$ and $`K^2/N=\Theta(d\log d)`$. So the attainable $`\Omega(mD)`$ score matches this weaker ceiling and exceeds the stronger ceiling by an unbounded factor. The smaller $R$ no longer pays for all completions or crossing records. This last example makes no claim about machine time.

Finally drop even the immediate-options condition. With $`Z=\{0,1\}`$, one length-one cut and singleton lists, the sole empty prefix always misses one of the two possible bits. Taking $`w_1=c_1=3`$ violates $`N+K^2=2`$. This explains why applying the limitation to a proof with much smaller compulsory lists would be unsound.

## Scope and predecessors

[Moran, Sharon, Tsubari and Yosebashvili, COLT 2023, Theorem 4 and Figure 4](https://proceedings.mlr.press/v195/moran23a/moran23a.pdf#page=9) characterize ordinary realizable list prediction by a list version of Littlestone dimension. Their learner may issue an arbitrary list of the prescribed size. Here the list must be selected from a fixed collection by a bounded name. With unconstrained list selection this instance would admit perfect prediction. The decrease of the number of compatible words is the classical halving idea. The extra constraints here concern the name length, the price of an error and the length of the disjoint interval.

[Thistlethwaite's note on online learning](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md) already distinguishes mistakes from computation. The [program baseline](../../../../../../BASELINE.md) bounds the sum of log widths by $`O(NK)`$. The squared-log obstruction here needs the stated list-capacity hypothesis and unrestricted predictions from the past. A physical restriction coupling successive views or a smaller list forced by the actual transitions could escape the argument. No priority or independent verification claim.

## Verification scope

[Charge.lean](Charge.lean) proves the disjoint score accounting and adaptive hit bound used here and in the motion proof. Its inputs are a list of rounds, a width, a total move count and the per-round crossing lists. `scorePaid` assumes the disjoint sum bound, one crossing count per radius, the bound by total motion on the sum at each cut, and the implication from a short interval with one small crossing count to a list hit. It proves the score is paid without assuming disjointness of later crossings between different cuts. `sampleCount`, `moment` and `halfTail` count all uniform choices, bound the scaled exponential moment and give the integer tail inequality. If $h$ histories have at least half hits among $k$ choices with $d$ indices each, this inequality reads

```math
2^k 3^{\lceil k/2\rceil} h\le (3d)^k.
```

This assumes at most a quarter of indices can hit given each previous history. One can set the hit function to false beyond the experiment. The translation from the physical machine and the size of the exceptional payload set are hand proofs. The four declarations printed only `propext` and `Quot.sound` on Lean 4.19.0. The ceiling and matching constructions above are hand arguments.

[Finite replay](predict.py) tests the minimum caps in both models on 14,025 support and schedule pairs for three-bit strings. It checks the naming budget, list capacities, drops and length bounds, exercises three consecutive misses with two predictions at a time, and tests the singleton obstruction. On a separate example with three ternary choices encoded in two bits each and four name bits per cut, the rule above misses up to three times with the immediate cap and once with the full cap. The literature graph returned both the preprint and citation edges for [List Online Classification](https://arxiv.org/abs/2303.15383). The primary comparison above uses the proceedings version. See [coverage gaps and earlier checks](checks.md).

```sh
ticket=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update
(cd lean && lean "../$ticket/Charge.lean")
python3 -B "$ticket/predict.py"
node graph/github_math.cjs "$ticket/ceiling.md"
```
