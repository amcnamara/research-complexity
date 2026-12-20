# The number of sampling generations needed for conditional overlaps

RANK · `i20-rank-generations` · 20 December 2026 · start `6192b2ea7` · [compiler](i20-rank-learnquantum.md) at `cc3c9c51a` · [original-path obstruction](i20-rank-pathquantum.md) at `bfae5e133` · [one-generation review](i20-check-pathquantum.md) at `c32d07a99`

## Threshold

Generation zero consists of independent full words. A query at generation $j$ returns a fresh conditional suffix at a prefix of a word actually observed in a generation strictly below $j$. Count the prefix concatenated with the reply as an observed word. Prefixes can be reused, and the learner can adapt to all prior replies in choosing among legal addresses. Count every word and every repeat as one call. All draws are classical.

At fixed desired word TV tolerance and fixed confidence, with alphabet sizes at most $`q\ge2`$ and polynomial call budget in $`N,q`$, the worst-case number of generations after generation zero needed to supply the prescribed overlaps to [the compiler](i20-rank-learnquantum.md#overlap-estimation-without-null-queries) is of order

```math
\frac{N\log q}{\log(Nq)}.
\qquad (1)
```

The rank promise is independent full-cut nonnegative fits of rank at most $`O(\log N)`$ with vanishing aggregate TV error. For fixed alphabet (1) is $`\Theta(N/\log N)`$. The lower bound even permits unlimited computation and rank-one fits, with a constant depending on the polynomial budget. The upper bound uses polynomial bit work and delivers the same paid quantum guarantee as the compiler.

This measures the cost of its **overlap step**. In the lower-bound family a product law already approximates the target. Under exact logarithmic nonnegative rank the [backward posterior method](i20-rank-exactpath.md) at `6192b2ea7`, with the [clipping correction](i20-rank-exactpath.md#the-gradient-solver) at `6c1011ea1`, needs only generation one.

## Upper bound by block likelihoods

First choose any block length $`1\le l\le N`$. Write $`d=\lceil N/l\rceil`$ and $`m=q^l`$. Given the sampled prefix addresses on original paths, the compiler needs affinities of two laws on strings of the same length. Each law is a suffix at an address, possibly with a single prescribed letter **prepended**. This covers the rectangular tables linking consecutive cuts. For the empty address we can sample unconditional words. Use a deterministic empty string for the empty suffix.

For each trial draw a word $w$ from the equal mixture of these laws by choosing a side and sampling at the corresponding address in generation one. Split its positions into blocks of at most $l$ letters. Independently estimate its probability on each side as follows.

1. For block $j$ use $K$ fresh calls in generation $j$ at the current address, initially the supplied prefix. Count the fraction whose next block matches the requested one. Include any deterministic prepended letter in the first block **only in the comparison**. A completely deterministic block can be handled exactly. The first block's calls can be made in parallel with the mixture draw since their addresses are already supplied.
2. If the fraction is zero, output probability zero on that side and stop its traversal. Otherwise multiply by the fraction and extend the address by the matched actual letters, omitting the artificial prepended letter. The matching reply witnesses this extended address for the next generation. With no actual letters used, keep the old address.
3. Return the product after the final block.

There is no requirement to find the target prefix on the other side by unconditional sampling. In particular the two sides need not choose compatible witnesses. No zero-probability address is requested.

This is exactly the empirical-row calculation for at most $d$ sites with at most $m$ outcomes per site. For fixed $w$, each product has the same law as its entry in a conceptual empirical block tree with independent rows on positive nodes. On a multinomial row, the expected absolute sum error is at most $`\sqrt{m/K}`$ by Cauchy–Schwarz and the variances. Summing row errors weighted by true earlier prefixes gives mean absolute sum error at most $`d\sqrt{m/K}`$ for each tree. Apply [the affinity estimate](i20-rank-learnquantum.md#overlap-estimation-without-null-queries) with these parameters. In particular, for raw accuracy $`0\lt\xi\le1`$, use

```math
K=\lceil d^2 m(16/\xi)^4\rceil .
```

For estimates $x,y$ take $`2\sqrt{xy}/(x+y)`$ with zero at a zero denominator. Its bias is at most $`2\sqrt{\delta}+\delta\lt\xi/4`$ for $`\delta=d\sqrt{m/K}`$, including rare missed paths. Use dyadic downward rounding within $`\xi/4`$ by comparisons of squares and average $`\lceil2\xi^{-2}\log(4H/\beta)\rceil`$ independent trials per entry for $H$ entries. This spends failure at most $`\beta/2`$ by Hoeffding and a union bound. One trial costs at most $`1+2dK`$ calls and the products have $`O(d\log(2K))`$ bits. Schedules of the separate trials can all use the same generations.

Choose $`l=\min(N,\lfloor\log_q(Nq)\rfloor)`$. Then $`m\le Nq`$ and $d$ has order (1). The original addresses need only generation zero, and the subsequent [frame selection and rational instruments](i20-rank-learnquantum.md#selecting-the-implicit-frames) require no further samples. With rank bound $r$, cut errors $`\alpha_t`$ and $`0\lt\varepsilon,\beta\lt1`$, the whole-word TV bound is therefore

```math
2\sqrt{2\sum_t\alpha_t}+\varepsilon
```

with probability at least $`1-\beta`$. The sample count, bit cost and paid memory dimension are polynomial in $`N,q,2^r,1/\varepsilon,\log(1/\beta)`$ and input lengths by the [independent compiler check](i20-check-learnquantum.md). There is no stored path or shared seed at deployment. The generation bound for this choice of $l$ does not depend on the requested accuracy.

## Lower bound under adaptive ancestry

Take the [gated family](i20-rank-pathquantum.md#two-laws-with-different-affinities) with $`n=N-3`$ and $`\rho=n^{-2}`$. The first three variables are independent. They are a fair bit $X$, a Bernoulli gate $G$ of mean $`\rho`$, and a uniform word $`W\in\{1,\ldots,q\}^n`$. The final bit $Y$ is fair at gate zero. At gate one it is $`h(W)\oplus sX`$ with independent flip probability $`1/10`$, for a fixed Boolean table $h$ and bit $s$. Making the last bit always fair gives a product fit with aggregate error $`2(n+2)\rho/5`$. The first-bit address pair has affinity $`1-2s\rho/5`$ and the active pair after the gate has affinity $`1-2s/5`$, independent of $q$.

At rank parameter one and constant tolerance the compiler's cutoff $`\tau`$ is of order $`N^{-3}`$ and both spectral and raw tolerances are smaller, including for growing $q$. Thus a guarantee for all its raw entries distinguishes $s$ with probability at least $`2/3`$ for large $N$ at training failure allowance $`1/10`$. Indeed the first cut's sampled list contains both first bits with probability tending to one. Even deciding whether its prescribed spectral step keeps one or two directions would suffice by [the same two-group calculation](i20-rank-pathquantum.md#the-spectral-calculation-also-fails).

Let $B$ be the number of calls available and $g$ the last allowed generation. Under independent uniform priors on $h$ in the two cases, the transcript TV is bounded by

```math
q^{-n}
\left(\sum_{k=1}^{\min(g+1,n,B)}
    \binom Bk \binom{n-1}{k-1}
\right)^2.
\qquad (2)
```

To see this, index all calls in chronological order. Reserve an independent uniform $n$-letter tape for each of the $B$ possible calls. Whenever a call must generate new digits of $W$, use the corresponding positions of its tape. Any inherited initial digits are copied from the witnessing earlier word. A call conditioning only on $X$ or on $`X,G`$ uses the whole fresh tape for $W$. Conditioning through all of $W$ uses no new digits. Draw the other unrevealed initial variables with their true independent coins. Terminal labels are treated separately below.

Each observed $W$ comes from a concatenation of at most $`g+1`$ nonempty consecutive intervals of these tapes in **strictly increasing call index**. Each interval uses the same coordinate positions in its tape as in the final word. Indeed an original or unconditional call uses one tape. Inheriting a prefix truncates the parent's interval list and appends at most one new interval, and each parent has strictly smaller generation. All contributing tape indices were used on calls having the same $X$ as the observed word. A nonempty conditioning prefix always contains $X$, and an empty one inherits no tape digits.

If two words have opposite $X$, their lists of contributing indices are disjoint. For any two **fixed** such disjoint lists, including the cuts between intervals, the two assembled words are independent uniform words. They agree with probability $`q^{-n}`$. There are $`\binom Bk\binom{n-1}{k-1}`$ possible assemblies with $k$ intervals. A union bound over disjoint pairs gives (2) for the probability that any two potential assemblies with disjoint indices agree. This union is over fixed choices on the independent tapes. It avoids treating the lists selected by the learner as independent of the observations.

For the transcript bound couple until an active index is observed with opposite $X$ values. At a new active $w$ choose a fresh fair table bit for the first case, and flip that bit by the current $X$ for the second case. Each table separately is uniform by deferred sampling. Use shared terminal noise, so the observed labels agree on all subsequent visits at the original value of $X$. Use common learner coins. Until an opposite visit the learner follows the same adaptive schedule. Such a visit requires an agreement counted above. This proves (2) for arbitrary adaptive decisions and even random stopping within the budget.

A test of success at least $`2/3`$ for each fixed table in both cases needs transcript TV at least $`1/3`$ for these priors. Bounding the sum in (2) by $`(2Bn)^{g+1}`$ gives

```math
B\ge \frac{q^{n/(2(g+1))}}{2n\,3^{1/(2(g+1))}}.
\qquad (3)
```

When $`B\le (Nq)^C`$ for fixed $C$, this implies the lower bound of order (1), since $`N\log q/\log(Nq)`$ tends to infinity for $`q\ge2`$.

## Check on the generation dependence

On the gated family itself, the exponent in (3) is attainable up to polynomial factors. Separate the index into $`j=\min(g+1,n)`$ successive pieces, each of length at most $`\lceil n/j\rceil`$. Use list length

```math
T=\left\lceil16j\sqrt{q^{\lceil n/j\rceil}}\right\rceil .
```

At generation zero draw $`8T/\rho`$ originals and keep $T$ active ones of each first bit. By variance the probability of too few is at most $`8/(9T)`$. Choose two across the lists that match on the first piece. At each further generation sample $T$ suffixes from each of the last two matching addresses through the pieces already matched, and find a pair agreeing on the next piece. All these addresses were observed in the preceding generation. Choose pairs ignoring terminal labels and later pieces.

For two fresh uniform lists in a universe of size $m$, the number of matches has mean $`T^2/m`$ and variance at most the mean by pairwise independence of the matching indicators. Thus failure in any stage costs at most $`1/(256j^2)`$ conditionally. For the final matched pair the exclusive or of the two labels has error $`9/50`$. Total failure is less than $`1/3`$. The sample count is at most $`(8/\rho+2j)T`$. This generalizes the [two stages on original trajectories](i20-rank-pathquantum.md#two-stages-suffice-for-this-test). At one generation the [independent review](i20-check-pathquantum.md#matching-split) gives a sharper polynomial factor by unequal lengths.

This last test is specific to the two hypotheses. For general laws the upper bound for estimating overlaps uses observed block counts and (1), with no claim of optimal sample count at a fixed small number of generations.

## Checks

The sampling and coupling arguments are handwritten. [Lean](i20-rank-generations.lean) checks monotonicity of the tape index, the cardinality bound when adding one new index, and preservation of the first symbol as `Generations.ordered`, `bounded` and `row`. These use at most `propext` and `Quot.sound`.

[Python](i20-rank-generations.py) compares 3,794 interval lists across 144 settings with direct prefix inheritance. A three-generation adjacent overlap experiment on eight bits with forbidden words used 537,775 calls and gave about 0.680 against 0.703. The script checks each address against a strictly earlier recorded generation. The experiment uses a small fixed count per block and tests address handling, without instantiating worst-case precision.

```sh
python3.13 -B metrics/information-dec20/i20-rank-generations.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-generations.lean)
```
