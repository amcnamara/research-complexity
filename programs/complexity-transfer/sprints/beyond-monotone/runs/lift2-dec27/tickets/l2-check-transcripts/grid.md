# A second count for moving transcript values

The first test for this CHECK allowed all the possible transcripts to change between consecutive scores. A small number of values per observation would not by itself provide a common threshold. Here is an independent count for the weak test in [the parent, equation (4)](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#a-monotone-test-with-a-gap-for-any-two-laws). I use the parent's stages and quantile levels. My argument samples just one progression of scores in reverse and counts increases of running maxima. It allows a different set of possible transcripts at every score.

## What is assumed here

Fix the span predicate $f$ and a weight band $`[u,h]`$ with $`h-u+1\le d`$. Let $X,Y$ be the true and false inputs in this band. If either is empty, use a constant. Write $`M=2^k`$, $`1\le m\le M`$, $R=2m$. Assume an increasing projection by wires and constants of $R$ blocks, $R-1$ bypasses and $`L_p\ge6Md`$ padding bits into promised host words. Its answer is

```math
f(x_{R-1})\land\bigwedge_{i=0}^{R-2}(z_i\lor f(x_i)).
```

Each score, the number of enabled data, bypass and padding bits together, determines a common observation. At each fixed score at most $m$ integers occur as the word of actual NOT inputs, with the first bit most significant. The word is nondecreasing on increasing inputs by examining the first different producer with its predecessors fixed. Later bits may decrease. No order is assumed between incomparable projected words.

At any threshold $a$ use the monotone comparison accepting when the transcript exceeds $a$, or equals it and the answer is one. To see its cost directly, substitute complements of the bits of $a$ for all NOT outputs and keep the original binary gates. Starting at the cut output, combine each cut producer in reverse order by OR when its target bit is zero and AND when one. At the first disagreement its cut value is correct and forces the direction of comparison regardless of the suffix. The preceding positions pass the answer through. On equality the full substitution is correct. This costs at most $`s-k+k=s`$ binary gates with shared subgraphs kept intact. At $k=0$ take the answer itself.

## Fix the laws, then the score progression

Choose arbitrary probability laws on $X$ and $Y$. In stage $i$, with $`0\le i\lt R`$, sample the first $i$ blocks independently from $Y$ and the remaining blocks independently from $X$. Enable the first $i$ bypasses. The answer is one. Pad with a prefix of ones to make the score exactly $w$. This is possible for every sample whenever

```math
Rh+R-1\le w\le Ru+L_p .
```

Write $W=R+2M$ and use scores $`w_t=Ru+L_p-td`$ for integers $`0\le t\le W`$. The available distance is at least $`L_p+1-Rd\ge Wd`$ because $`R\le2M`$. At a given stage use the same sample for all scores. The actual transcript $`p_i(t)`$ is then nonincreasing in $t$.

For integral weights let $D$ be any positive common denominator of the stage laws. If the normalized input laws have total integer masses $U,V$, then $`D=(UV)^R`$ suffices. Set

```math
F_i(t,a)=RD\Pr[p_i(t)\ge a],\qquad
b_i(t)=\max\{0\le a\lt M:F_i(t,a)\ge(R-i)D\}.
```

The threshold mass is positive, the tail at zero is $RD$, and the tail at $M$ is zero. The tail drops strictly after $`b_i(t)`$, so that quantile actually occurs. Each row of $b$ is nonincreasing. In each column the union of possible transcripts has size at most $m$, so the $R$ quantiles in that column take at most $m$ values. This includes columns whose stages have different distributions of all their data bits.

## Why a strict increase must fail

Suppose that for every adjacent pair of stages and every step,

```math
b_{i+1}(t)\gt b_i(t+1).
```

For each row maintain the running maximum $`E_i(t)=\max_{0\le u'\le t}(b_i(u')+u')`$. It increases by at most one per step since $`b_i`$ cannot rise. For $`R\le t\lt W`$ consider two rows $i\lt j$ equal in column $t+1$. Iterating the supposed inequality $j-i$ times gives

```math
b_j(t+1-(j-i))+t+1-(j-i)\ge b_i(t+1)+t+1=b_j(t+1)+t+1 .
```

The left side was already seen by time $t$. Hence row $j$ cannot increase its running maximum on this step. **Only the first occurrence of each value in the column can pay for an increase.** Across all rows the increase in one step is at most $m$. Across the last $2M$ steps it is at most $`2Mm=RM`$.

But $`E_i(R)\lt M+R`$ and $`E_i(W)\ge W=R+2M`$. The total increase is strictly greater than $RM$, a contradiction. This count handles repeated values within a column and arbitrary changes of those values across columns without any disjointness assumption about the rows.

Consequently some $`i+1\lt R`$ and $`t\lt W`$ satisfy $`b_{i+1}(t)\le b_i(t+1)=a`$. The two tail tests defining the quantiles give

```math
F_i(t+1,a)-F_{i+1}(t,a+1)\gt D .
```

For general real-valued probabilities the same proof uses $D=1$ and real tails. Integral laws alone suffice for the subsequent amplification.

## Replace sample-dependent padding by one genuine circuit

Let $`w=w_{t+1}`$, so the next stage uses $w+d$. Draw the other blocks with their common law at the two stages and hold them fixed. Let $S$ be their weight plus $i$ for the current bypasses. The test uses exactly $`w-S-u`$ ones of padding, independent of the variable block. Its length is between zero and $`L_p`$ by the common score interval, even if weight $u$ is absent from both laws.

On $x\in X$ this fixed prefix contains the padding used at stage $i$, of length $`w-S-|x|`$. If the stage transcript reaches $a$, monotonicity and the true answer make the fixed test accept. On $y\in Y$ the current answer is zero since the active bypass is off. Thus acceptance forces a transcript of at least $a+1$. Enabling that bypass reaches score $`w+|y|-u+1\le w+d`$. Extending the prefix to the next stage gives its prescribed padding and cannot decrease the transcript. The last copy needs no bypass because $`i+1\lt R`$.

Averaging over the fixed contexts, the difference of the two acceptance probabilities is therefore greater than $1/R$. Some **single** fixed context achieves at least that difference. It uses only the one comparison of size at most $s$. The argument includes $m=1$, a singleton band, atoms at the largest transcript and zero mass on some words.

## Formal scope

[Grid.lean](Grid.lean) proves `TranscriptGrid.stalled` for the integer array, then `TranscriptGrid.Tails.gap` from scaled tails. The latter includes existence, attainment and monotonicity of the quantiles, the column count and the strict tail difference. It assumes the two endpoint masses, monotonicity under score change, membership of each positive atom in the column's common support and its cardinality bound. The projection, sampling interpretation, fixed test and circuitry are hand arguments. Each declaration reports only `propext`, `Classical.choice` and `Quot.sound`. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, replay from the root as follows.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-transcripts
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean")
```
