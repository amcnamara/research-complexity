# Short returns that preserve the density of a single cycle

CLOCK · structural cut lemma for [the four-letter return](cuts.md)

Consider **any** permutation $F$ of the $`M=4^n`$ words of length $n$ whose move drops one letter and appends one letter. Include the all-zero word. There is one explicit set $B$ of $`\Theta(M/n)`$ words, independent of the permutation, with both properties below.

* Every word of $B$ returns to $B$ within $n$ moves.
* For every cycle $A$, the fraction $`q=|A\cap B|/|B|`$ and physical density $`p=|A|/M`$ satisfy $`c q^2\le p\le C q`$ for absolute positive constants $c,C$.

The same estimates hold for any union of cycles. We use them for just one. They imply equivalence of positive upper limits for arbitrary choices of a cycle at each width. They also show that at the scale of the selected states one can ignore elapsed times in a density test. The assignments of $F$ at different widths need have no relationship.

## Selection

For $n\lt8$ select everything. Otherwise put $`r=\lfloor n/8\rfloor`$ and number positions from zero. The score at $i$ is $-1$ if the digit there differs from two. At a two, count the immediately following zeros up to a maximum of $r$. Use digit coordinates as in the [cut calculation](cuts.md). This fixed score works regardless of the trigger in $F$.

A position is marked if its score is at least every one of the next $`3r`$ scores **or** at least every one of the preceding $`3r`$ scores. Keep all ties. A word belongs to $B$ exactly when position $`3r`$ is marked. This only uses positions zero through $`7r`$.

On the periodic stream of any cycle every interval of $`6r+1`$ positions has a mark. A maximum there has at least $`3r`$ positions on one side within the interval. Moving the queue by one shifts the score comparison by one. Thus every cycle meets $B$ and every positive first return takes at most $`6r+1\le7r\le n`$ moves. In particular

```math
|B|\ge M/(7r),\qquad |A|\le7r\,|A\cap B|.
\qquad (1)
```

Repeating a short cycle several times causes no difficulty.

## A second moment on all words

Let $Z$ count marks with centers from $`3r`$ to $`4r-1`$ inclusive. The tests fit in one word, as the last letter they may use is at $`8r-1`$. We prove

```math
\mathbb E Z^2\le K
\qquad (2)
```

under uniform independent letters, for a constant $K$ independent of $n$. This expectation makes no randomness assumption on the cycle.

Translate the $r$ candidate centers to $`I=[0,r-1]`$. For marks dominating to the right use the common comparison interval $`J=[2r,3r-1]`$. For marks dominating to the left use $`J=[-2r,-r-1]`$. In either case all its scores occur in every required comparison. Its score data are independent of the score data on $I$ since each score uses at most $r$ further letters.

Let $Y$ be the maximum in $J$ and $`p_k`$ the probability a single score is at least $k$. Thus $`p_{-1}=1`$ and $`p_k=4^{-k-1}`$ for $`0\le k\le r`$. Conditional on $Y$, the number of qualifying marks in this direction is bounded by the number of scores in $I$ at least $Y$. For a fixed threshold $`k\ge0`$ two occurrences of $`20^k`$ at different starts either cannot overlap or use disjoint letters. Their joint probability is at most $`p_k^2`$. The bound holds also for $k=-1$. Consequently the conditional second moment is at most

```math
r p_Y+(r p_Y)^2.
```

Here is an explicit tail estimate. Assume $`r\ge16`$ since smaller $r$ are bounded. For $`k\ge-1`$ with $`k+1\le r/8`$, split $J$ into four disjoint intervals of length $`\lfloor r/4\rfloor`$, ignoring any remainder. Each contains at least $r/16$ possible starts of the full block $`20^{k+1}`$ lying wholly inside that interval. The count has mean at least $`r p_k/64`$ and variance at most its mean by the same overlap argument. By the second moment bound on deviation from the mean, the probability of no such block is at most $`64/(r p_k)`$. The four tests are independent. Therefore

```math
\Pr(Y\le k)\le \min\{1,(64/(r p_k))^4\}.
```

For $`k+1\gt r/8`$ we have $`r p_k\le 1`$ for $`r\ge16`$ (at the endpoint use the integer value of $k+1$). To bound $`\mathbb E (r p_Y)^2`$ sum the last probability estimate times $`(r p_k)^2`$ for $`r p_k\gt 1`$. These terms are at most $`64^4/(r p_k)^2`$ and form a bounded geometric sum as $`r p_k`$ changes by a factor of four at each level. The remaining contribution is at most one. This bounds the first moment too. Add the two directions using $`(a+b)^2\le2a^2+2b^2`$ to get (2).

## Transfer

Averaging over all words gives $`r|B|=\sum_w Z(w)\le M\sqrt K`$. Around a cycle each mark is counted exactly $r$ times in the sum of $Z$, with multiplicity. Cauchy–Schwarz gives

```math
r^2|A\cap B|^2
=\left(\sum_{w\in A} Z(w)\right)^2
\le |A| K M .
```

Together with (1) this proves $`q^2/(49K)\le p\le7\sqrt K q`$. The fixed small widths are immediate on taking $`K\ge1`$. A return permutation on $B$ is obtained by direct simulation of at most $n$ moves from each selected word. Every physical cycle yields one cycle there. This statement does not use any independent resets.

## Why the mean and the coverage bound alone fail

Let $`d=n-\lceil\log_4 n\rceil`$ for large $n$. Form a periodic sequence in which every $d$-letter block appears once per period. To see existence, use all $d$-letter words as directed edges between their prefix and suffix of length $d-1$. Appending prescribed letters connects any two vertices. Equal in-degree and out-degree allow a closed tour of all edges by splicing tours of unused edges into the first one until exhausted.

Its $n$-letter windows are distinct since their $d$-letter prefixes already are. They form one cycle $A$ of length $`4^d=\Theta(M/n)`$. Extend this partial shift to a permutation by matching unused inputs and outputs at each fixed overlap of length $n-1$. Their counts agree because every used input with that suffix has one used output with that prefix and conversely.

Replace $B$ by $`B\cup A`$. Coverage still holds and the total count is still $`\Theta(M/n)`$, yet a constant fraction of all marks now belongs to one cycle of vanishing physical density. The second moment grows at least as $`r^2|A|/M`$ if one counts selected starts over $r$ successive moves. Thus even a single cycle needs control of clusters for this implication. The counterexample concerns general shift permutations, without any assertion that the extension is realizable by a single two-head control for all widths.

## Verification scope

[Marks.lean](Marks.lean) proves the finite list inequality and the transfer from the exact count sum and a bound on the sum of squares to the cycle inequality. From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` on the relative file path. Lean 4.19.0 printed `propext` and `Quot.sound`. Coverage, the score moment, the cyclic count identity, the counterexample and the limiting statements are hand arguments.
